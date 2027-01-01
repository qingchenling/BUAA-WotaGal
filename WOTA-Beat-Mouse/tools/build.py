"""Rebuild the two short editions using the supplied local audio. No downloads."""
import argparse
import io
import json
import os
import sys
from pathlib import Path

import av
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from wota.audio import decode
from wota.chart import Chart, Note, Package, Song

RATE = 44100
DIRECTIONS = {'↑': 'up', '↓': 'down', '←': 'left', '→': 'right'}
KEYS = {'F': 'left', 'M': 'right', 'B': 'both'}
FONTS = Path(os.environ.get('WINDIR', 'C:/Windows')) / 'Fonts'


def scoring(spec, rows, name, level, offset):
    beat = 60000 / spec['bpm']
    notes = []
    for row, line in enumerate(rows):
        if len(line.split()) != 8:
            raise ValueError(f'{name}, row {row+1} needs eight beats')
        for col, word in enumerate(line.split()):
            tokens = word.split('/')
            if len(tokens) > 2:
                raise ValueError(word)
            for half, key in enumerate(tokens):
                if key == '.':
                    continue
                t = row * 8 + col + half / 2
                start = round(offset + beat*t)
                if key in DIRECTIONS:
                    notes.append(Note(start, 'flick', direction=DIRECTIONS[key]))
                else:
                    length = float(key[1:] or 0)
                    end = round(offset + (t+length)*beat)
                    notes.append(Note(start, KEYS[key[0]], end-start))
    notes.append(Note(round(offset+len(rows)*8*beat), 'both'))
    chart = Chart(name, level, notes)
    chart.validate()
    return chart


def trim(path, start, end):
    x = decode(path.read_bytes(), RATE)
    a, b = [round(ms * RATE / 1000) for ms in (start, end)]
    if not 0 <= a < b <= len(x):
        raise ValueError('Clip outside the provided file')
    x = x[a:b].copy()
    x *= min(0.954 / max(0.01, float(abs(x).max())), 0.195 / max(0.01, float(np.sqrt(np.mean(x*x)))))
    for view, seconds in ((x, .32), (x[::-1], .92)):
        n = round(seconds * RATE)
        view[:n] *= np.sin(np.linspace(0, np.pi / 2, n))[:, None] ** 2
    pcm = np.rint(x * 32767).astype('<i2')
    buf = io.BytesIO()
    with av.open(buf, 'w', format='flac') as output:
        st = output.add_stream('flac', rate=RATE)
        st.codec_context.layout = 'stereo'
        st.codec_context.format = 's16'
        for i in range(0, len(pcm), 4608):
            frame = av.AudioFrame.from_ndarray(pcm[i:i+4608].reshape(1, -1), format='s16', layout='stereo')
            frame.sample_rate = RATE
            frame.pts = i
            for packet in st.encode(frame):
                output.mux(packet)
        for packet in st.encode(None):
            output.mux(packet)
    result = buf.getvalue()
    back = decode(result, RATE)
    if len(back) != len(x) or np.max(np.abs(back - x)) > .0001:
        raise ValueError('FLAC round trip failed')
    return result, round(len(back) * 1000 / RATE)


def album(path, info):
    from PIL import Image, ImageDraw, ImageFont
    with av.open(str(path)) as media:
        if media.metadata.get('title', info['title']) != info['title']:
            raise ValueError(f"Wrong source audio for {info['title']}")
        art = next(s for s in media.streams.video if s.disposition & 1024)
        cover = next(media.decode(art)).to_image().convert('RGB')
    n = 1000
    first = info['track'] == '05'
    box = (.01, .09, .71, .79) if first else (.34, .275, 1, .935)
    color = (105, 245, 244) if first else (255, 172, 203)
    image = cover.crop(tuple(round(v * cover.width) for v in box)).resize((n,n), Image.Resampling.LANCZOS)
    layer = Image.new('RGBA', (n,n))
    draw = ImageDraw.Draw(layer)
    for i in range(n):
        a = int(248 * np.clip((i - 500) / 378, 0, 1) ** 1.3)
        draw.line((0,i,n,i), fill=(7,13,31,a))
    image = Image.alpha_composite(image.convert('RGBA'), layer).convert('RGB')
    draw = ImageDraw.Draw(image)
    def label(x,y,txt,size,fill='white',face='BarlowCondensed-BoldItalic.ttf',anchor='ls'):
        file = (FONTS / face) if face.endswith('.ttc') else (ROOT/'assets'/face)
        font = ImageFont.truetype(str(file),size)
        draw.text((x,y),txt,fill,font=font,anchor=anchor)
    draw.polygon([(0,0),(310,0),(270,99),(0,99)],fill=(8,13,30))
    label(37,70,'WOTA',64)
    label(166,70,'/'+info['track'],64,color)
    draw.line((56,716,169,716),fill=color,width=10)
    label(50,863,info['title'],136,'white','msyhbd.ttc')
    label(59,947,info['artist'],44,color,'msyhbd.ttc')
    label(941,950,str(info['bpm'])+' BPM',47,color,anchor='rs')
    buf = io.BytesIO()
    image.save(buf, format='JPEG',quality=94,subsampling=0,optimize=True)
    return buf.getvalue()


def stage(info):
    from PIL import Image, ImageDraw
    # Original low-contrast side lights keep the playfield clear.
    w,h = 1280,720
    y,x = np.mgrid[0:h,0:w]; nx = (x-w/2)/(w/2)
    first = info['track']=='05'
    base = np.zeros((h,w,3),dtype=float) + (10,16,31)
    horizon = np.exp(-((y-392)/118)**2)
    base += ((.28+.68*nx**2)*horizon)[:,:,None] * np.array((22,61,86) if first else (68,35,82))
    for side in (-1,1):
        c = np.array((26,167,181) if first else (168,63,141))
        if side>0:
            c = np.array((58,101,197) if first else (235,111,72))
        for k in range(3):
            beam = nx*side - (.15+.20*k+(.40+.07*k)*y/h)
            base += (np.exp(-(beam/(.042+.035*k))**2)*.22*np.exp(-((y-140)/260)**2))[:,:,None] * c
        for k in range(4):
            dist = y-(370-180*(nx*side-.55)**2 - 26*k - 100*(nx*side-.2)**3)
            base += (np.exp(-(dist/2.5)**2)*np.clip(nx*side-.30,0,.7)*.25)[:,:,None]*c
    img = Image.fromarray(np.uint8(np.clip(base,0,255)))
    rng = np.random.default_rng(int(info['track']))
    draw = ImageDraw.Draw(img, 'RGBA')
    for _ in range(150):
        u = int(rng.integers(0,1280)); v = int(rng.integers(0,400))
        if 395 < u < 885:
            continue
        draw.ellipse((u,v,u+2,v+2), fill=(192,230,255,int(rng.integers(35,150))))
    data = io.BytesIO(); img.save(data,format='PNG'); return data.getvalue()


def build(spec, path, folder):
    step = 60000 / spec['bpm']
    offset = round(4 * step)
    count = len(spec['patterns'][0])*8
    assert all(len(rows)*8 == count for rows in spec['patterns'])
    start = spec['first']-offset
    end = spec['first']+round((count+2.6)*step)
    charts = [scoring(spec,rows,diff,lv,offset) for diff,lv,rows in zip(('EASY','NORMAL','HARD'),spec['levels'],spec['patterns'],strict=True)]
    for c in charts:
        events = {0:[],1:[]}
        for note in c.notes:
            for lane in note.lanes:
                events[lane].append(note)
        gaps = [b.time-a.end for group in events.values() for a,b in zip(group,group[1:])]
        print(spec['title'], c.name, len(c.notes),'notes, min lane gap',min(gaps),'ms, flicks',sum(n.kind=='flick' for n in c.notes))
    audio, length = trim(path, start, end)
    song = Song(spec['title'],spec['artist'],spec['bpm'],'music.flac','stage.png',charts,offset,round(offset+step*spec['preview']),'WOTA BEAT', 'cover.jpg',length)
    pkg = Package(song,media={song.audio:audio,song.cover:album(path,spec),song.background:stage(spec)})
    target = folder / (spec['name']+'.zip')
    pkg.save(target,length)
    print('source',start,end,'length',length,'zip bytes',target.stat().st_size)


def main():
    parser = argparse.ArgumentParser(description='从两首友社原音频构建新的谱包副本')
    parser.add_argument('song05',type=Path)
    parser.add_argument('song06',type=Path)
    parser.add_argument('--out',type=Path,default=ROOT/'build')
    args = parser.parse_args()
    for no,path in [('05',args.song05),('06',args.song06)]:
        spec = json.loads((ROOT/'scores'/(no+'.json')).read_text('utf8'))
        build(spec,path,args.out)


if __name__ == '__main__':
    main()
