"""The editor uses game time and the same objects that are saved to chart.json."""

from __future__ import annotations

from bisect import bisect_right
from dataclasses import replace
from math import ceil, floor
from pathlib import Path

import numpy as np
import pygame as pg

from . import dialogs
from .audio import decode
from .chart import ASSETS, DIRECTIONS, MUSIC, Chart, Note, Package, Song
from .media import poster
from .stage import note_head
from .ui import (
    COLORS,
    DARK,
    DIM,
    GOLD,
    LILAC,
    LINE,
    MINT,
    MUTED,
    SURFACE,
    TEXT,
    WHITE,
    arrow,
    brand,
    clock,
    line,
    panel,
    text,
)

START = 154
EDGE = 1218
HEAD = 390
ROWS = (445, 530)
DIVISIONS = (1, 2, 3, 4, 6, 8)
TOOLS = ["单击 / 长按", "双棒", "向上", "向右", "向下", "向左"]


class Editor:
    def __init__(self, app):
        self.app = app
        self.player = app.player
        self.package = None
        self.pos = 0
        self.index = 0
        self.tool = 0
        self.division = 2
        self.zoom = 112
        self.history = []
        self.redos = []
        self.dirty = False
        self.drag = None
        self.scrub = False
        self.metronome = False
        self.last = 0
        self.cover = None
        self.wave = None

    @property
    def song(self):
        return self.package.song

    @property
    def chart(self):
        return self.song.charts[self.index]

    @property
    def step(self):
        return self.song.beat / self.division

    def clear_history(self):
        self.history.clear()
        self.redos.clear()
        self.drag = None

    def discard(self):
        return not self.dirty or dialogs.confirm("放弃当前谱面的未保存修改？")

    def load(self, package, samples=None, index=0, position=0):
        song = package.song
        if samples is None:
            samples = decode(package.get(song.audio), self.player.rate)
        duration = round(len(samples) * 1000 / self.player.rate)
        song.validate(duration)
        name = song.cover or song.background
        cover = poster(package.get(name), name, (72, 72))
        count = 532
        values = samples[: len(samples) // count * count, 0].reshape(count, -1)
        strengths = np.sqrt(np.mean(values * values, axis=1))
        wave = np.maximum(1, np.rint(23 * strengths / max(0.01, strengths.max())).astype("i"))
        self.player.load(samples)
        self.package = package
        self.index = min(index, len(song.charts) - 1)
        self.cover = cover
        self.wave = wave
        self.pos = min(position, duration)
        self.dirty = package.path is None
        self.clear_history()
        self.scrub = False
        self.song.length = duration
        self.zoom = 112
        self.division = 2

    def new(self, path=None):
        if not self.discard():
            return
        audio = path or dialogs.file("audio")
        if not audio:
            return
        name = "audio" + audio.suffix.lower()
        song = Song(audio.stem, "Unknown", 120, name, "stage.png", [Chart("EASY", 3)])
        package = Package(
            song, media={name: audio.read_bytes(), "stage.png": (ASSETS / "stage.png").read_bytes()}
        )
        self.load(package)
        self.properties()

    def open(self, path=None):
        if not self.discard():
            return
        path = path or dialogs.file("package")
        if path:
            self.load(Package.read(path))

    def change_media(self, key):
        path = dialogs.file(key)
        if not path:
            return
        # Decode and validate the replacement before committing it to the project.
        candidate = replace(self.package, song=replace(self.song), media=self.package.media.copy())
        candidate.replace_media(key, path)
        if key == "audio":
            self.load(candidate, index=self.index, position=self.pos)
        else:
            preview = poster(
                candidate.get(getattr(candidate.song, key)), getattr(candidate.song, key), (72, 72)
            )
            if key == "cover" or not candidate.song.cover:
                self.cover = preview
            self.package = candidate
        self.dirty = True
        self.app.notify("已替换" + {"background": "背景", "cover": "封面", "audio": "音乐"}[key])

    def save(self, copy=False):
        if not self.package:
            return
        target = self.package.path
        if copy or not target:
            title = "".join(c for c in self.song.title if c not in '<>:"/|?*' and c != chr(92))
            target = dialogs.file("package", True, title + ".zip")
        if target:
            self.package.save(target, self.player.duration)
            self.dirty = False
            self.app.notify("已保存  " + target.name)

    def properties(self):
        song = self.song

        def validate(data):
            try:
                data.update(
                    bpm=float(data["bpm"]), offset=int(data["offset"]), preview=int(data["preview"])
                )
            except ValueError:
                raise ValueError("请填写数字。起拍与试听位置使用整数毫秒。")
            candidate = replace(song, **data)
            candidate.validate(self.player.duration)
            if candidate.preview >= self.player.duration:
                raise ValueError("试听位置需在音乐时长以内")
            return candidate

        changed = dialogs.fields(
            "曲目信息",
            [
                ("title", "曲名", song.title),
                ("artist", "艺术家", song.artist),
                ("author", "谱师", song.author),
                ("bpm", "BPM", f"{song.bpm:g}"),
                ("offset", "首拍位置 (ms)", song.offset),
                ("preview", "试听起点 (ms)", song.preview),
            ],
            validate,
        )
        if changed:
            self.package.song = changed
            self.dirty = True

    def levels(self, add=False):
        name = f"LEVEL {len(self.song.charts) + 1}" if add else self.chart.name
        level = min(99, self.chart.level + 1) if add else self.chart.level

        def validate(data):
            if not data["level"].isdecimal():
                raise ValueError("等级需填写 1–99 的整数")
            item = Chart(data["name"], int(data["level"]), [] if add else self.chart.notes)
            item.validate()
            if any(
                c.name.casefold() == item.name.casefold()
                for c in self.song.charts
                if add or c is not self.chart
            ):
                raise ValueError("这个难度名已存在")
            return item

        chart = dialogs.fields(
            "新增难度" if add else "编辑难度",
            [("name", "难度名", name), ("level", "等级", level)],
            validate,
        )
        if chart:
            if add:
                self.index = len(self.song.charts)
                self.song.charts.append(chart)
            else:
                self.song.charts[self.index] = chart
            self.clear_history()
            self.dirty = True

    def change(self, new_notes):
        new_notes.sort(key=lambda n: n.time)
        if new_notes == self.chart.notes:
            return
        try:
            replace(self.chart, notes=new_notes).validate(self.player.duration)
        except ValueError as error:
            self.app.notify(str(error))
            return
        self.history.append(self.chart.notes)
        self.history = self.history[-128:]
        self.redos.clear()
        self.chart.notes = new_notes
        self.dirty = True

    def undo(self, redo=False):
        src, dst = (self.redos, self.history) if redo else (self.history, self.redos)
        if src:
            dst.append(self.chart.notes)
            self.chart.notes = src.pop()
            self.dirty = True

    def seek(self, ms):
        self.pos = max(0, min(ms, self.player.duration))
        if self.player.playing:
            self.player.play(self.pos)
        self.last = self.pos

    def stop(self):
        if self.player.playing:
            self.seek(self.player.stop())

    def update(self):
        if not self.player.playing or not self.package:
            return
        self.pos = max(0, self.player.position)
        if self.pos >= self.player.duration:
            self.player.stop()
            self.pos = self.player.duration
            return
        beat = self.song.beat
        if self.metronome and floor((self.last - self.song.offset) / beat) < floor(
            (self.pos - self.song.offset) / beat
        ):
            self.player.hit("tick")
        notes = self.chart.notes
        idx = bisect_right(notes, self.last, key=lambda n: n.time)
        for n in notes[idx : bisect_right(notes, self.pos, key=lambda n: n.time)]:
            self.player.hit(n.kind)
        self.last = self.pos

    def command(self, action, path=None):
        if action is None:
            return
        if action in (
            "new",
            "open",
            "back",
            "audio",
            "background",
            "cover",
            "save",
            "saveas",
            "meta",
            "add",
            "del",
            "diff",
            "test",
            "level",
        ):
            self.stop()
            self.drag = None
        if action == "new":
            self.new(path)
        elif action == "open":
            self.open(path)
        elif action == "back":
            if self.discard():
                self.app.leave_editor()
        elif not self.package:
            return
        elif action == "meta":
            self.properties()
        elif action in ("cover", "background", "audio"):
            self.change_media(action)
        elif action in ("save", "saveas"):
            self.save(action == "saveas")
        elif action == "test":
            if not self.chart.notes:
                self.app.notify("放置音符后即可试打")
            else:
                self.app.begin(self.package, self.index, self.pos, practice=True)
        elif action == "play":
            if self.player.playing:
                self.stop()
            else:
                if self.pos >= self.player.duration:
                    self.pos = 0
                self.last = self.pos - 0.01
                self.player.play(self.pos)
        elif action == "rewind":
            self.seek(0)
        elif action == "tick":
            self.metronome = not self.metronome
        elif action == "diff":
            self.index = (self.index + 1) % len(self.song.charts)
            self.clear_history()
        elif action in ("add", "level"):
            self.levels(action == "add")
        elif action == "del":
            if len(self.song.charts) == 1:
                self.app.notify("至少需要保留一个难度")
            elif dialogs.confirm("删除整张难度谱 " + self.chart.name + "？"):
                del self.song.charts[self.index]
                self.index = 0
                self.clear_history()
                self.dirty = True
        elif action in ("undo", "redo"):
            self.undo(action == "redo")
        elif action == "snap":
            self.division = DIVISIONS[(DIVISIONS.index(self.division) + 1) % len(DIVISIONS)]
            self.zoom = max(self.zoom, self.division * 24)
        elif action in ("in", "out"):
            self.zoom = min(320, max(56, self.division * 24, self.zoom + (24 if action == "in" else -24)))
        elif isinstance(action, tuple) and action[0] == "tool":
            self.tool = action[1]

    def snap(self, ms):
        offset = self.song.offset
        return max(0, round(offset + round((ms - offset) / self.step) * self.step))

    def x(self, ms):
        return HEAD + (ms - self.pos) * self.zoom / self.song.beat

    def ms(self, x):
        return self.pos + (x - HEAD) * self.song.beat / self.zoom

    def at(self, x, lane):
        return next(
            (
                note
                for note in self.chart.notes
                if lane in note.lanes and self.x(note.time) - 15 <= x <= self.x(note.end) + 15
            ),
            None,
        )

    def ghost(self, x, lane):
        ms = self.snap(self.ms(x))
        if self.drag:
            start, lane, old = self.drag
            if old:
                return replace(old, time=max(0, old.time + ms - start))
            if self.tool == 0:
                time = min(start, ms)
                length = abs(ms - start)
                return Note(time, ("left", "right")[lane], length if length >= 150 else 0)
        if self.tool == 1:
            return Note(ms, "both")
        if self.tool >= 2:
            return Note(ms, "flick", direction=DIRECTIONS[self.tool - 2])
        return Note(ms, ("left", "right")[lane])

    def event(self, e, ui):
        if e.type == pg.WINDOWFOCUSLOST:
            self.scrub = False
            self.drag = None
            return
        if e.type == pg.DROPFILE:
            path = Path(e.file)
            if path.suffix.lower() == ".zip":
                self.command("open", path)
            elif path.suffix.lower() in MUSIC:
                self.command("new", path)
            return
        if e.type == pg.KEYDOWN:
            ctrl = e.mod & pg.KMOD_CTRL
            if ctrl:
                action = {
                    pg.K_s: "saveas" if e.mod & pg.KMOD_SHIFT else "save",
                    pg.K_o: "open",
                    pg.K_n: "new",
                    pg.K_z: "undo",
                    pg.K_y: "redo",
                }.get(e.key)
                self.command(action)
            elif e.key in (pg.K_SPACE, pg.K_ESCAPE, pg.K_F5, pg.K_HOME):
                self.command(
                    {pg.K_SPACE: "play", pg.K_ESCAPE: "back", pg.K_F5: "test", pg.K_HOME: "rewind"}[e.key]
                )
            elif pg.K_1 <= e.key <= pg.K_6:
                self.tool = e.key - pg.K_1
            elif self.package and e.key in (pg.K_LEFT, pg.K_RIGHT):
                step = self.song.beat * 4 if e.mod & pg.KMOD_SHIFT else self.step
                self.seek(self.snap(self.pos + (-step if e.key == pg.K_LEFT else step)))
            elif self.package and e.key in (pg.K_f, pg.K_j, pg.K_b):
                stamp = self.player.position if self.player.playing else self.pos
                kind = {pg.K_f: "left", pg.K_j: "right", pg.K_b: "both"}[e.key]
                self.change(self.chart.notes + [Note(self.snap(stamp), kind)])
            return
        if e.type == pg.MOUSEWHEEL and self.package:
            if pg.key.get_mods() & pg.KMOD_CTRL:
                self.command("in" if e.y > 0 else "out")
            else:
                self.seek(self.snap(self.pos - self.step * e.y))
            return
        if e.type not in (pg.MOUSEBUTTONDOWN, pg.MOUSEBUTTONUP, pg.MOUSEMOTION):
            return
        x, y = e.pos
        lane = int(y > 487)
        if e.type == pg.MOUSEBUTTONUP and e.button == 1:
            if self.drag:
                if START <= x <= EDGE and 392 <= y <= 592:
                    note = self.ghost(x, lane)
                    self.change([n for n in self.chart.notes if n != self.drag[2]] + [note])
                self.drag = None
            self.scrub = False
        elif e.type == pg.MOUSEMOTION:
            if self.scrub:
                self.seek((x - START) / (EDGE - START) * self.player.duration)
        elif e.type == pg.MOUSEBUTTONDOWN:
            if self.package and START <= x <= EDGE and 270 <= y <= 396 and e.button == 1:
                self.scrub = y <= 338
                self.seek(
                    (x - START) / (EDGE - START) * self.player.duration
                    if self.scrub
                    else self.snap(self.ms(x))
                )
            elif self.package and START <= x <= EDGE and 397 <= y <= 575:
                old = self.at(x, lane)
                if e.button == 3 and old:
                    self.change([n for n in self.chart.notes if n != old])
                elif e.button == 1:
                    self.stop()
                    self.drag = (self.snap(self.ms(x)), lane, old)
            elif e.button == 1:
                self.command(ui.at(e.pos))

    def draw_note(self, s, n):
        x = self.x(n.time)
        if n.kind == "both":
            line(s, (x, ROWS[0]), (x, ROWS[1]), LILAC, 3)
        for lane in n.lanes:
            if n.duration:
                y = ROWS[lane]
                line(s, (x, y), (self.x(n.end), y), COLORS[lane], 10)
                line(s, (x, y), (self.x(n.end), y), DARK, 4)
                pg.draw.circle(s, COLORS[lane], (self.x(n.end), y), 6)
            note_head(s, n, lane, x, ROWS[lane], True)

    def timeline(self, s, ui):
        panel(s, (42, 256, 1196, 341), (13, 19, 32), 12, LINE)
        text(s, "全曲", 96, 304, 16, MUTED, "bold", "center")
        for i, h in enumerate(self.wave):
            x = START + i * 2
            color = (47, 144, 137) if i < 532 * self.pos / self.player.duration else (63, 77, 104)
            line(s, (x, 304 - h), (x, 304 + h), color)
        x = START + (EDGE - START) * self.pos / self.player.duration
        line(s, (x, 270), (x, 338), WHITE, 2)
        pg.draw.polygon(s, WHITE, [(x - 5, 271), (x + 6, 271), (x, 278)])
        line(s, (55, 347), (1223, 347))
        for lane, cy in enumerate(ROWS):
            panel(s, (57, cy - 36, 82, 72), SURFACE, 10)
            text(s, ("左手", "右手")[lane], 98, cy - 10, 16, COLORS[lane], "bold", "center")
            text(s, ("F", "J")[lane], 98, cy + 13, 16, MUTED, "num", "center")
            line(s, (START, cy), (EDGE, cy), LINE)
        line(s, (START, 487), (EDGE, 487))
        s.set_clip((START, 350, EDGE - START, 236))
        first = floor((self.ms(START) - self.song.offset) / self.step)
        last = ceil((self.ms(EDGE) - self.song.offset) / self.step)
        for i in range(first, last + 1):
            ms = self.song.offset + i * self.step
            x = self.x(ms)
            if ms < -0.1 or ms > self.player.duration:
                continue
            if not i % self.division:
                bar = not i % (self.division * 4)
                col = TEXT if bar else DIM
                text(
                    s,
                    f"{i // self.division // 4 + 1}.{i // self.division % 4 + 1}",
                    x + 5,
                    370,
                    18,
                    col,
                    "num",
                )
                line(s, (x, 360), (x, 575), DIM if bar else LINE, 2 if bar else 1)
            else:
                line(s, (x, 391), (x, 575), (29, 38, 57))
        for n in self.chart.notes:
            if self.x(n.time) > EDGE + 35:
                break
            if self.x(n.end) > START - 35 and not (self.drag and self.drag[2] == n):
                self.draw_note(s, n)
        line(s, (HEAD, 360), (HEAD, 583), WHITE, 2)
        pg.draw.polygon(s, WHITE, [(HEAD - 7, 356), (HEAD + 7, 356), (HEAD, 366)])
        x, y = ui.mouse
        if START <= x <= EDGE and 397 <= y <= 575:
            lane = int(y > 487)
            old = self.at(x, lane)
            n = self.ghost(x, lane) if self.drag or not old else old
            if self.drag:
                self.draw_note(s, n)
            else:
                for side in n.lanes:
                    pg.draw.circle(s, TEXT, (self.x(n.time), ROWS[side]), 20, 1)
            stamp = clock(n.time, True)
            if n.duration:
                stamp += f"  +{n.duration} ms"
            label_x = min(EDGE - 95, max(START + 95, self.x(n.time)))
            panel(s, (label_x - 91, 353, 182, 34), SURFACE, 5, LINE)
            text(s, stamp, label_x, 369, 19, WHITE, "num", "center")
        s.set_clip(None)

    def draw(self, s, ui):
        brand(s, "制谱器" + ("  *" if self.dirty else ""))
        ui.button(s, "new", (529, 27, 91, 43), "新建", "plus", quiet=True)
        ui.button(s, "open", (631, 27, 91, 43), "打开", "folder", quiet=True)
        if self.package:
            ui.button(s, "save", (749, 27, 92, 43), "保存")
            ui.button(s, "saveas", (851, 27, 94, 43), "另存为")
            ui.button(s, "test", (957, 27, 125, 43), "试打", "play", True)
        ui.button(s, "back", (1101, 27, 132, 43), "返回选曲", "prev", quiet=True)
        line(s, (43, 91), (1237, 91))
        if not self.package:
            text(s, "创建谱面", 640, 293, 34, WHITE, "bold", "center")
            text(s, "选择一段音乐开始编排，或拖入已有的 ZIP 谱包。", 640, 353, 18, TEXT, "cn", "center")
            ui.button(s, "new", (422, 406, 210, 55), "从音乐新建", "plus", True)
            ui.button(s, "open", (650, 406, 210, 55), "打开谱包", "folder")
            return
        s.blit(self.cover, (45, 110))
        text(s, self.song.title, 139, 128, 23, WHITE, "bold", maximum=294)
        text(
            s,
            f"{self.song.artist}   /   {self.song.bpm:g} BPM   /   {self.song.offset:+d} ms",
            140,
            164,
            18,
            MUTED,
            "num",
            maximum=298,
        )
        ui.button(s, "meta", (448, 125, 122, 42), "曲目信息", "edit")
        for i, (name, label) in enumerate((("audio", "音乐"), ("background", "背景"), ("cover", "封面"))):
            ui.button(s, name, (582 + 73 * i, 125, 64, 42), label)
        line(s, (814, 116), (814, 175))
        ui.button(
            s,
            "diff",
            (838, 125, 226, 42),
            self.chart.name + f"   LV.{self.chart.level}  ({self.index + 1}/{len(self.song.charts)})",
            "next",
            color=MINT,
        )
        for i, (name, symbol) in enumerate((("level", "edit"), ("add", "plus"), ("del", "minus"))):
            ui.button(s, name, (1079 + 54 * i, 125, 45, 42), symbol=symbol)
        ui.button(s, "rewind", (46, 201, 46, 40), symbol="prev")
        ui.button(
            s, "play", (99, 201, 46, 40), symbol="pause" if self.player.playing else "play", primary=True
        )
        text(s, clock(self.pos, True), 165, 220, 28, WHITE, "num")
        text(s, "/   " + clock(self.player.duration), 292, 221, 21, MUTED, "num")
        ui.button(s, "tick", (418, 201, 105, 40), "节拍器", "bpm", color=MINT if self.metronome else MUTED)
        ui.button(s, "undo", (544, 201, 75, 40), "撤销", color=TEXT if self.history else DIM)
        ui.button(s, "redo", (629, 201, 75, 40), "重做", color=TEXT if self.redos else DIM)
        ui.button(s, "snap", (744, 201, 126, 40), f"网格  1/{self.division} 拍")
        ui.button(s, "out", (905, 201, 40, 40), symbol="minus")
        text(s, "缩放", 980, 221, 16, TEXT, "cn", "center")
        ui.button(s, "in", (1016, 201, 40, 40), symbol="plus")
        text(s, f"{len(self.chart.notes)} NOTES", 1220, 220, 22, MUTED, "num", "midright")
        self.timeline(s, ui)
        for i, label in enumerate(TOOLS):
            x = 44 + 161 * i + (40 if i else 0)
            rect = (x, 616, 192 if not i else 151, 44)
            color = [MINT, LILAC, GOLD, GOLD, GOLD, GOLD][i]
            hot = ui.area(("tool", i), rect)
            panel(
                s,
                rect,
                (30, 43, 60) if hot or self.tool == i else SURFACE,
                8,
                color if self.tool == i else LINE,
            )
            text(s, i + 1, x + 15, 638, 19, MUTED, "num")
            if i >= 2:
                arrow(s, DIRECTIONS[i - 2], x + 53, 638, 11, GOLD)
            else:
                note_head(s, Note(0, "both" if i else "left"), 0, x + 54, 638, True)
            text(s, label, x + 81, 638, 16, WHITE if self.tool == i else TEXT, "bold")
        text(s, "F / J / B   实时录入", 1221, 638, 16, TEXT, "cn", "midright")
        text(s, "左键放置  ·  横拖长按  ·  拖动已有音符移位  ·  右键删除", 45, 691, 15, MUTED)
        text(
            s,
            "滚轮移拍     Ctrl + 滚轮缩放     空格播放     F5 试打     Ctrl + S 保存",
            1230,
            691,
            15,
            MUTED,
            "cn",
            "midright",
        )
