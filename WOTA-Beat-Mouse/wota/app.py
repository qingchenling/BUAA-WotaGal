from __future__ import annotations

import time
from pathlib import Path

import pygame as pg

from . import dialogs
from .audio import Player, decode
from .chart import PACKAGE_ERRORS, Chart
from .editor import Editor
from .judge import Judge, Stroke
from .library import SETTINGS, Library, guide, pause, read_profile, results, save_profile, settings
from .media import MEDIA_ERRORS, SIZE, Backdrop
from .stage import Dancer, draw_play
from .ui import DARK, LINE, MINT, TEXT, WHITE, Controls, font, logo, panel, render, text


class App:
    def __init__(self, screen):
        self.screen = screen
        self.running = True
        self.player = Player()
        self.ui = Controls()
        self.bg = Backdrop()
        self.lib = Library()
        self.editor = Editor(self)
        self.options = read_profile()
        self.apply_volume()
        self.mode = "library"
        self.practice = False
        self.package = None
        self.message = ""
        self.until = 0
        self.pressed = [False, False]
        self.loaded = None
        self.slider = None
        self.resume_at = 0
        self.has_cursor = False

    def apply_volume(self):
        self.player.volume = self.options["volume"] / 100
        self.player.effects = self.options["effects"] / 100

    def set_mode(self, mode):
        self.mode = mode
        pg.mouse.set_relative_mode(mode == "play")
        pg.mouse.set_visible(mode != "play")
        self.ui.reset((-1, -1))
        self.slider = None

    def notify(self, message):
        self.message = str(message).replace(chr(10), " ")
        self.until = time.perf_counter() + 3.6

    def init_library(self, path=None, level=0, editor=False):
        if editor and path is None:
            self.set_mode("editor")
            return
        try:
            warning = self.lib.scan(path)
        except PACKAGE_ERRORS as error:
            warning = "谱包读取失败 · " + str(error)
            self.lib.scan()
        self.set_mode("library")
        if self.lib.entries:
            self.select(self.lib.index, level, preview=not editor)
        if warning:
            self.notify(warning)
        if editor:
            self.open_editor()

    def load_audio(self, package):
        if self.loaded is package:
            return
        samples = decode(package.get(package.song.audio), self.player.rate)
        duration = round(len(samples) * 1000 / self.player.rate)
        package.song.validate(duration)
        self.player.load(samples)
        self.loaded = package
        package.song.length = duration

    def select(self, index, level=0, preview=True):
        self.player.stop()
        self.lib.choose(index)
        self.lib.change_level(level)
        package = self.lib.package
        try:
            self.load_audio(package)
            self.lib.waveform(self.player.music)
            if preview:
                self.preview()
        except MEDIA_ERRORS as err:
            self.player.load(None)
            self.loaded = None
            self.notify("音乐读取失败 · " + str(err))

    def preview(self, ms=None):
        if self.loaded is not self.lib.package or not self.loaded:
            return
        start = self.lib.package.song.preview if ms is None else ms
        if start >= self.player.duration - 150:
            start = 0
        self.player.play(start, preview=True)

    def open_editor(self):
        self.player.stop()
        self.editor = Editor(self)
        if self.lib.package and self.loaded:
            try:
                self.editor.load(self.lib.package, self.player.music, self.lib.difficulty)
            except MEDIA_ERRORS as err:
                self.notify("当前谱包无法编辑 · " + str(err))
        self.loaded = None
        self.set_mode("editor")

    def leave_editor(self):
        current = self.editor.package
        path = current.path if current else None
        index = self.editor.index
        self.player.load(None)
        self.editor = Editor(self)
        self.init_library(path, index)

    def begin(self, package, index, start=0, practice=False):
        song = package.song
        chart = song.charts[index]
        if not chart.notes:
            self.notify("这个难度还没有音符，请在制谱器中添加")
            return
        if not practice:
            self.load_audio(package)
        self.player.stop()
        self.practice = practice
        self.package = package
        self.level = index
        self.start = start
        if practice:
            notes = [n for n in chart.notes if n.time >= round(start)]
            if not notes:
                notes = chart.notes
                start = 0
            chart = Chart(chart.name, chart.level, notes)
        self.chart = chart
        self.judge = Judge(chart.notes)
        self.stroke = Stroke()
        self.dancer = Dancer(chart.notes, song.offset)
        self.pressed = [False, False]
        self.new_record = False
        self.background_error = False
        self.resume_at = 0
        self.until = 0
        lead = min(start, chart.notes[0].time - max(1500, self.options["travel"]))
        if practice:
            lead = start - 1500
        try:
            self.bg.load(package, lead)
        except MEDIA_ERRORS as error:
            self.notify("背景读取失败，使用默认背景 · " + str(error))
        self.set_mode("play")
        self.player.play(lead)

    def back(self):
        self.player.stop()
        self.bg.clear()
        if self.practice:
            self.set_mode("editor")
            self.practice = False
        else:
            self.set_mode("library")
            self.preview()
        self.package = None

    def finish(self):
        self.player.stop()
        self.bg.clear()
        self.set_mode("results")
        if not self.practice:
            records = self.options["records"]
            key = self.lib.cache_key
            self.new_record = self.judge.score > records.get(key, -1)
            if self.new_record:
                records[key] = self.judge.score
                self.save_options()

    def save_options(self):
        try:
            save_profile(self.options)
        except OSError as err:
            self.notify("本次设置或成绩写入失败 · " + str(err))

    def pause(self):
        self.pause_ms = self.player.stop()
        self.pressed = [False, False]
        self.set_mode("pause")

    def resume(self):
        self.resume_at = time.perf_counter() + 1.25
        self.stroke = Stroke()
        self.set_mode("play")

    def perform(self, e):
        if e.type == pg.WINDOWFOCUSLOST or (e.type == pg.KEYDOWN and e.key == pg.K_ESCAPE):
            self.pause()
            return
        if e.type == pg.KEYDOWN and e.key == pg.K_r:
            self.begin(self.package, self.level, self.start, self.practice)
            return
        if self.resume_at:
            return
        pos = self.player.position - self.options["delay"]
        direction = ""
        if e.type in (pg.KEYDOWN, pg.KEYUP) and e.key == pg.K_f:
            lane, down = 0, e.type == pg.KEYDOWN
        elif e.type in (pg.MOUSEBUTTONDOWN, pg.MOUSEBUTTONUP) and e.button == 1:
            lane, down = 1, e.type == pg.MOUSEBUTTONDOWN
        elif e.type == pg.MOUSEMOTION:
            direction = self.stroke.move(pos, *e.rel, self.options["swing"])
            if not direction:
                return
            lane, down = 1, True
        else:
            return
        if not direction:
            if down == self.pressed[lane]:
                return
            self.pressed[lane] = down
        if down:
            note = self.judge.press(lane, pos, direction)
            if note and note not in self.judge.pending:
                self.dancer.move(note, pos, self.package.song.beat)
                self.player.hit(note.kind)
        else:
            self.release(lane, pos)

    def release(self, lane, pos):
        if lane in self.judge.holds:
            self.dancer.release(lane, pos)
            self.judge.release(lane, pos)

    def dispatch(self, action, pos=(0, 0)):
        lib = self.lib
        if not action:
            return
        if action == "close":
            if self.mode == "settings":
                self.save_options()
            self.set_mode("library")
        elif action == "exit":
            self.running = False
        elif action in ("guide", "settings"):
            self.set_mode(action)
        elif action == "editor":
            self.open_editor()
        elif action == "import":
            path = dialogs.file("package")
            if path:
                self.init_library(path)
        elif action == "reset":
            for key, _, default, *_ in SETTINGS:
                self.options[key] = default
            self.apply_volume()
        elif action == "back":
            self.back()
        elif action == "resume":
            self.resume()
        elif action == "retry":
            self.begin(self.package, self.level, self.start, self.practice)
        elif isinstance(action, tuple) and action[0] in ("option", "slider"):
            key, _, _, lo, hi, step, _ = SETTINGS[action[1]]
            if action[0] == "option":
                value = self.options[key] + action[2] * step
            else:
                self.slider = action
                value = round(lo + (hi - lo) * (pos[0] - 505) / 205)
            self.options[key] = max(lo, min(hi, value))
            self.apply_volume()
        elif lib.entries:
            if action == "start":
                self.begin(lib.package, lib.difficulty)
            elif action == "preview":
                if self.player.playing:
                    self.player.stop()
                else:
                    self.preview(self.player.position)
            elif action == "seek":
                self.preview(max(0, self.player.duration * (pos[0] - 142) / 390))
            elif action in ("up", "down"):
                self.select(lib.index + (1 if action == "down" else -1))
            elif action in ("previous_diff", "next_diff"):
                lib.change_level(lib.difficulty + (1 if action == "next_diff" else -1))
            elif isinstance(action, tuple):
                if action[0] == "level":
                    lib.change_level(action[1])
                elif action[0] == "song" and action[1] != lib.index:
                    self.select(action[1])

    def event(self, e):
        if e.type == pg.QUIT:
            if self.mode == "editor" or self.practice:
                if self.mode == "play":
                    self.pause()
                elif self.mode == "editor":
                    self.editor.stop()
                if not self.editor.discard():
                    return
            if self.mode == "settings":
                self.save_options()
            self.running = False
        elif e.type == pg.KEYDOWN and e.key == pg.K_F11:
            pg.display.toggle_fullscreen()
        elif self.mode == "editor":
            self.editor.event(e, self.ui)
        elif self.mode == "play":
            self.perform(e)
        elif e.type == pg.MOUSEBUTTONDOWN and e.button == 1:
            self.dispatch(self.ui.at(e.pos), e.pos)
        elif e.type == pg.MOUSEBUTTONUP and e.button == 1:
            self.slider = None
        elif self.slider and e.type == pg.MOUSEMOTION:
            self.dispatch(self.slider, e.pos)
        elif e.type == pg.MOUSEWHEEL and self.mode == "library":
            self.dispatch("up" if e.y > 0 else "down")
        elif e.type == pg.DROPFILE and self.mode == "library":
            self.init_library(Path(e.file))
        elif e.type == pg.KEYDOWN:
            keys = {
                "library": {
                    pg.K_UP: "up",
                    pg.K_DOWN: "down",
                    pg.K_LEFT: "previous_diff",
                    pg.K_RIGHT: "next_diff",
                    pg.K_SPACE: "preview",
                    pg.K_RETURN: "start",
                    pg.K_ESCAPE: "exit",
                    pg.K_e: "editor",
                    pg.K_F1: "guide",
                },
                "pause": {pg.K_ESCAPE: "resume", pg.K_RETURN: "resume", pg.K_q: "back", pg.K_r: "retry"},
                "results": {pg.K_ESCAPE: "back", pg.K_RETURN: "retry", pg.K_r: "retry"},
                "guide": {pg.K_ESCAPE: "close", pg.K_RETURN: "close", pg.K_F1: "close"},
                "settings": {pg.K_ESCAPE: "close", pg.K_RETURN: "close"},
            }
            self.dispatch(keys[self.mode].get(e.key))

    def update(self):
        if self.mode == "editor":
            self.editor.update()
        if self.mode != "play":
            return
        if self.resume_at:
            if time.perf_counter() < self.resume_at:
                return
            self.resume_at = 0
            self.player.play(self.pause_ms)
            self.pressed = [bool(pg.key.get_pressed()[pg.K_f]), bool(pg.mouse.get_pressed()[0])]
            for lane in list(self.judge.holds):
                if not self.pressed[lane]:
                    self.release(lane, self.pause_ms - self.options["delay"])
        position = self.player.position
        self.judge.advance(position - self.options["delay"])
        if position >= self.player.duration + max(250, self.options["delay"] + 155):
            self.finish()

    def draw(self):
        s, ui = self.screen, self.ui
        seconds = time.perf_counter()
        pos = self.player.position
        ui.reset(pg.mouse.get_pos())
        self.bg.draw(s, seconds, pos)
        if self.bg.movie and self.bg.movie.error and not self.background_error:
            self.notify("视频解码失败 · " + self.bg.movie.error)
            self.background_error = True
        if self.mode in ("library", "guide", "settings"):
            self.lib.draw(s, ui, self.player, self.options, seconds)
            if self.mode != "library":
                ui.regions.clear()
                if self.mode == "guide":
                    guide(s, ui)
                else:
                    settings(s, ui, self.options, self.player)
        elif self.mode in ("play", "pause"):
            draw_play(
                s,
                self.player,
                self.package.song,
                self.chart,
                self.judge,
                self.dancer,
                pos - self.options["delay"],
                self.options["travel"],
                self.pressed,
                self.practice,
            )
            if self.mode == "pause":
                pause(s, ui, self.practice)
            elif self.resume_at:
                panel(s, (436, 193, 408, 125), DARK, 12, LINE)
                text(s, f"{max(0, self.resume_at - seconds):.1f}", 640, 238, 52, MINT, "hero", "center")
                text(
                    s,
                    "按住之前的长按键" if self.judge.holds else "准备继续",
                    640,
                    286,
                    18,
                    TEXT,
                    "cn",
                    "center",
                )
        elif self.mode == "results":
            results(s, ui, self)
        elif self.mode == "editor":
            self.editor.draw(s, ui)
        if self.until > seconds:
            panel(s, (225, 11, 830, 56), (30, 40, 58), 10, (66, 87, 105))
            text(s, self.message, 640, 39, 17, WHITE, "cn", "center", 790)
        hand = bool(ui.at(ui.mouse))
        if hand != self.has_cursor:
            pg.mouse.set_cursor(pg.SYSTEM_CURSOR_HAND if hand else pg.SYSTEM_CURSOR_ARROW)
            self.has_cursor = hand

    def run(self, path, editor):
        self.init_library(path, editor=editor)
        timer = pg.time.Clock()
        while self.running:
            for e in pg.event.get():
                try:
                    self.event(e)
                except MEDIA_ERRORS as err:
                    if self.mode == "play":
                        self.pause()
                    self.notify(str(err))
                if not self.running:
                    return
            self.update()
            self.draw()
            pg.display.flip()
            timer.tick(144 if self.mode == "play" else 75)

    def close(self):
        self.player.close()
        self.bg.clear()


def main(path=None, editor=False):
    pg.display.init()
    pg.font.init()
    pg.display.set_caption("WOTA BEAT  /  荧光应援")
    badge = pg.Surface((64, 64), pg.SRCALPHA)
    pg.draw.rect(badge, DARK, badge.get_rect(), border_radius=12)
    logo(badge, 32, 33, 1.35)
    pg.display.set_icon(badge)
    screen = pg.display.set_mode(SIZE, pg.SCALED | pg.RESIZABLE, vsync=0)
    app = App(screen)
    try:
        app.run(path, editor)
    finally:
        app.close()
        render.cache_clear()
        font.cache_clear()
        pg.quit()
