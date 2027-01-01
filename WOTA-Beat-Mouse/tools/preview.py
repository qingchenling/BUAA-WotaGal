"""Capture in-engine play with scripted inputs and the local short chart audio."""
from fractions import Fraction
from pathlib import Path
import sys
import av
import numpy as np
from check import new_app, schedule, at, pg, ROOT
from wota.ui import text, panel, MINT, PINK, GOLD, TEXT, WHITE, LINE, DARK

FPS = 60
RATE = 48000
STEP = RATE // FPS
DEST = ROOT / 'preview'


def record():
    DEST.mkdir(exist_ok=True)
    app = new_app()
    target = DEST / 'Mouse-Play.mp4'
    total = 0
    try:
        with av.open(str(target), 'w', options={'movflags': '+faststart'}) as out:
            v = out.add_stream('libx264', rate=FPS)
            v.width, v.height, v.pix_fmt = 1280, 720, 'yuv420p'
            v.options = {'preset':'veryfast', 'crf':'17', 'threads':'4'}
            a = out.add_stream('aac', rate=RATE)
            a.codec_context.layout = 'stereo'
            a.bit_rate = 192000
            type(app.player).status = property(lambda self: '自动演示   /   模拟输入')
            for index, (filename, level, section) in enumerate([('01-青嵐.zip',1,32),('02-五月病気.zip',2,64)]):
                idx = next(i for i,p in enumerate(app.lib.entries) if p.path.name == filename)
                app.select(idx,level)
                pkg = app.lib.package
                song, chart = pkg.song, app.lib.chart
                events = schedule(chart)
                lead = 1.55
                center = (song.offset + section*song.beat)/1000
                start = round((center - lead - 1.02)*RATE)
                finish = min(len(app.player.music),round((center + 32*song.beat/1000 + (0.4 if index==0 else 1.03))*RATE))
                count = (finish-start)//STEP
                sound = app.player.music[start:start+count*STEP].copy()*.74
                for n in chart.notes:
                    i = round(n.time*RATE/1000)-start
                    if i < round(lead*RATE) or i >= len(sound):
                        continue
                    click = app.player.sounds[n.kind]
                    l = min(len(click),len(sound)-i)
                    sound[i:i+l] += click[:l]*.46
                for src, dur in [(sound,.27),(sound[::-1],.39)]:
                    m = int(dur*RATE)
                    src[:m] *= np.sin(np.linspace(0,np.pi/2,m))[:,None]**2
                np.clip(sound,-.98,.98,out=sound)
                j = 0
                playing = False
                shot = False
                target_ms = song.offset + (section + (31 if index == 0 else 27))*song.beat + 234
                for i in range(count):
                    ms = (start+i*STEP)*1000/RATE
                    if not playing and i>=round(lead*FPS):
                        app.begin(pkg,level)
                        playing = True
                    if playing:
                        while j<len(events) and events[j][0] <= ms:
                            when,event = events[j]
                            at(app,when)
                            app.event(event)
                            j += 1
                    at(app,ms)
                    app.draw()
                    screen=app.screen
                    if playing:
                        assert not app.judge.counts['MISS'], app.judge.counts
                        panel(screen,(927,268,239,120),(16,22,38),14,LINE)
                        text(screen,'自动演示',1046,291,16,TEXT,'bold','center')
                        for lane,label,x,c in [(0,'F',978,MINT),(1,'左键',1046,PINK)]:
                            live=app.pressed[lane] or any(n.time<=ms<n.time+123 and lane in n.lanes and not n.direction for n in chart.notes)
                            panel(screen,(x-29,315,58,50),c if live else DARK,8,c if live else LINE)
                            text(screen,label,x,339,20,DARK if live else c,'bold','center')
                        sw=next((n.direction for n in reversed(chart.notes) if n.direction and n.time<=ms<n.time+250),'')
                        panel(screen,(1085,315,58,50),GOLD if sw else DARK,8,GOLD if sw else LINE)
                        text(screen,{'up':'↑','down':'↓','left':'←','right':'→','':'甩动'}[sw],1114,338,26 if sw else 18,DARK if sw else GOLD,'bold','center')
                        if not shot and ms>=target_ms:
                            pg.image.save(screen,DEST / ('play-%d.png'%(index+1)))
                            shot=True
                    elif i==round(FPS*.83):
                        pg.image.save(screen,DEST / ('songs-%d.png'%(index+1)))
                    rgb = np.ascontiguousarray(pg.surfarray.array3d(screen).transpose(1,0,2))
                    vf=av.VideoFrame.from_ndarray(rgb,format='rgb24')
                    vf.pts=total
                    vf.time_base=Fraction(1,FPS)
                    for pkt in v.encode(vf):out.mux(pkt)
                    audio = np.ascontiguousarray(sound[i*STEP:(i+1)*STEP].T)
                    af=av.AudioFrame.from_ndarray(audio,format='fltp',layout='stereo')
                    af.sample_rate=RATE
                    af.time_base=Fraction(1,RATE)
                    af.pts=total*STEP
                    for pkt in a.encode(af):out.mux(pkt)
                    total+=1
                print(song.title, chart.name, count, app.judge.counts)
                app.back()
            for stream in (v,a):
                for pkt in stream.encode(None):out.mux(pkt)
    finally:
        app.close()
        pg.quit()
    with av.open(str(target)) as check:
        assert sum(1 for frame in check.decode(video=0))==total
    with av.open(str(target)) as check:
        audio=np.concatenate([frame.to_ndarray() for frame in check.decode(audio=0)],axis=1)
        assert abs(audio.shape[1]-total*STEP)<=1024
        assert np.isfinite(audio).all()
        print('A/V',total/FPS,audio.shape[1]/RATE,float(np.max(abs(audio))),target.stat().st_size)
        assert min(float(np.mean(chunk**2)) for chunk in np.array_split(audio,10,axis=1)) > .0001


if __name__=='__main__':
    record()
