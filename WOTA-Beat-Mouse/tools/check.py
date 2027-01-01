"""Run all playable charts without opening a window or using a real user profile."""
import os
import sys
from collections import Counter
from pathlib import Path


os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
os.environ['SDL_VIDEODRIVER'] = 'dummy'
import pygame as pg
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from wota import app as game
from wota.audio import decode
from wota.chart import CHARTS
from wota.library import SETTINGS


def new_app():
    pg.display.init(); pg.font.init()
    pg.mouse.set_relative_mode = lambda _: None
    pg.mouse.set_cursor = lambda *args: None
    game.Player._open = lambda self: None
    game.read_profile = lambda: {**{k:default for k,_,default,*_ in SETTINGS}, 'records':{}}
    game.save_profile = lambda _: None
    app = game.App(pg.display.set_mode((1280,720)))
    app.init_library()
    return app


def at(app,ms):
    app.player.anchor = 0
    app.player.cursor = round(ms*app.player.rate/1000)
    app.update()


def key(k,down=True):
    return pg.event.Event(pg.KEYDOWN if down else pg.KEYUP, key=k)


def button(lane,down):
    if lane == 0:
        return key(pg.K_f,down)
    return pg.event.Event(pg.MOUSEBUTTONDOWN if down else pg.MOUSEBUTTONUP, button=1, pos=(0,0))


def schedule(chart):
    events = []
    for n in chart.notes:
        if n.direction:
            x,y = {'up':(0,-60),'down':(0,60),'left':(-60,0),'right':(60,0)}[n.direction]
            events.append((n.time,pg.event.Event(pg.MOUSEMOTION,pos=(0,0),rel=(x,y),buttons=(0,0,0))))
        else:
            for k in n.lanes:
                events.append((n.time,button(k,True)))
                events.append((n.end if n.duration else n.time+58,button(k,False)))
    return sorted(events,key=lambda pair:pair[0])


def test():
    app = new_app()
    assert app.lib.entries and len(app.lib.entries) == len(list(CHARTS.glob('*.zip')))
    total = 0
    try:
        for idx,pkg in enumerate(app.lib.entries):
            s = pkg.song
            app.select(idx); app.draw()
            assert app.loaded is pkg
            for rate in (44100,48000):
                samples=decode(pkg.get(s.audio),rate)
                duration=round(len(samples)*1000/rate)
                assert abs(duration-s.length)<=1 and np.isfinite(samples).all()
                assert np.max(np.abs(samples))>0.01
                s.validate(duration)
            if os.environ.get('WOTA_CHECK_DIR'):
                pg.image.save(app.screen,Path(os.environ['WOTA_CHECK_DIR']) / f'library{idx}.png')
            for level,c in enumerate(s.charts):
                app.lib.change_level(level)
                app.event(key(pg.K_RETURN)); assert app.mode=='play'
                shots=set()
                for t,e in schedule(c):
                    at(app,t); app.event(e)
                    if len(shots)<12 and int(t//3000) not in shots:
                        shots.add(int(t//3000)); app.draw()
                at(app,duration+310); app.draw()
                assert app.mode=='results' and app.judge.score==1000000 and app.judge.best==len(c.notes), (s.title,c.name,app.judge.counts)
                total+=len(c.notes)
                print(s.title,c.name,c.level,len(c.notes),dict(Counter('hold' if n.duration else n.kind for n in c.notes)),app.judge.score)
                app.event(key(pg.K_r)); assert app.mode=='play' and app.judge.score==0
                at(app,c.notes[0].time+165); assert app.judge.counts['MISS']==1
                app.event(key(pg.K_ESCAPE)); app.event(key(pg.K_q));assert app.mode=='library'
            app.open_editor(); app.draw(); assert app.mode=='editor'
            app.editor.seek(s.preview); app.editor.command('test');assert app.practice and app.mode=='play'
            app.draw(); app.back();assert app.mode=='editor';app.leave_editor()
        print(len(app.lib.entries),'songs,',total,'notes. All checks passed.')
    finally:
        app.close(); pg.quit()


if __name__ == '__main__':
    test()
