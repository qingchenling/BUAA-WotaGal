from __future__ import annotations

import hashlib
import json
import math
import os
import tempfile
from pathlib import Path

import numpy as np
import pygame as pg

from .chart import CHARTS, PACKAGE_ERRORS, ROOT, Note, Package
from .media import MEDIA_ERRORS, poster
from .stage import GRADES, note_head
from .ui import (
    DARK,
    GOLD,
    LILAC,
    LINE,
    MINT,
    MUTED,
    PINK,
    SURFACE,
    TEXT,
    WHITE,
    brand,
    clock,
    icon,
    key,
    line,
    modal,
    panel,
    text,
)

PROFILE = ROOT / "profile.json"
SETTINGS = [
    ("volume", "音乐音量", 68, 0, 100, 5, "%"),
    ("effects", "击打音量", 58, 0, 100, 5, "%"),
    ("delay", "判定偏移", 0, -250, 250, 5, " ms"),
    ("travel", "音符通过时间", 1700, 900, 2700, 100, " ms"),
    ("swing", "挥棒所需距离", 34, 12, 100, 4, " px"),
]


def read_profile():
    try:
        data = json.loads(PROFILE.read_text(encoding="utf8"))
        if not isinstance(data, dict):
            data = {}
    except (ValueError, OSError):
        data = {}
    options = {}
    for key_, _, default, low, high, _, _ in SETTINGS:
        value = data.get(key_)
        options[key_] = max(low, min(high, value)) if type(value) is int else default
    records = data.get("records", {})
    options["records"] = (
        {k: v for k, v in records.items() if type(v) is int} if isinstance(records, dict) else {}
    )
    return options


def save_profile(data):
    with tempfile.NamedTemporaryFile(dir=ROOT, delete=False, mode="w", encoding="utf8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        temp = Path(f.name)
    try:
        os.replace(temp, PROFILE)
    finally:
        temp.unlink(missing_ok=True)


def record_key(package, chart):
    filename = package.song.audio
    signature = (package.song.title, package.song.artist, filename, chart.name, chart.notes)
    return hashlib.sha256(repr(signature).encode("utf8")).hexdigest()[:32]


def rank(accuracy):
    for threshold, grade in [(97, "S"), (90, "A"), (80, "B"), (70, "C")]:
        if accuracy >= threshold:
            return grade
    return "D"


def sleeve(image, size, radius):
    scaled = pg.transform.smoothscale(image, (size, size)).convert_alpha()
    mask = pg.Surface(scaled.size, pg.SRCALPHA)
    pg.draw.rect(mask, WHITE, mask.get_rect(), border_radius=radius)
    scaled.blit(mask, (0, 0), special_flags=pg.BLEND_RGBA_MULT)
    return scaled


def vinyl():
    image = pg.Surface((400, 400), pg.SRCALPHA)
    y, x = np.mgrid[-200:200, -200:200]
    r = np.hypot(x, y)
    a = np.arctan2(y, x)
    shine = (0.5 + 0.5 * np.cos(a * 4 + 1.96)) ** 5
    brightness = 10 + shine * 23 + (3 + shine * 7) * np.sin(r * 2.6) + 2 * np.cos(r * 0.14)
    rgb = pg.surfarray.pixels3d(image)
    for i, k in enumerate((4, 8, 16)):
        rgb[:, :, i] = (brightness + k).T.astype("u1")
    del rgb
    pg.surfarray.pixels_alpha(image)[:] = np.uint8(r.T < 199) * 255
    for radius in [199, 195, 187, 150, 116, 85]:
        pg.draw.circle(image, (43, 56, 76), (200, 200), radius, 1)
    pg.draw.circle(image, MINT, (200, 200), 72)
    return image


class Library:
    def __init__(self):
        self.entries = []
        self.index = self.difficulty = self.top = 0
        self.art = {}
        self.disc = vinyl()
        self.cache_key = ""
        self.wave = []
        self.package = None
        self.scroll_diff = 0

    def scan(self, selected=None):
        CHARTS.mkdir(exist_ok=True)
        self.entries.clear()
        self.art.clear()
        self.package = None
        self.index = self.top = 0
        issue = ""
        for path in sorted(CHARTS.glob("*.zip")):
            try:
                package = Package.read(path)
                if path == selected:
                    self.index = len(self.entries)
                self.entries.append(package)
            except PACKAGE_ERRORS as err:
                issue = f"已跳过 {path.name} · {err}"
        if selected and all(item.path != selected for item in self.entries):
            self.entries.append(Package.read(selected))
            self.index = len(self.entries) - 1
        return issue

    @property
    def chart(self):
        return self.package.song.charts[self.difficulty]

    def choose(self, index):
        self.index = index % len(self.entries)
        self.top = max(0, min(self.index, max(self.index - 1, self.top)))
        self.package = self.entries[self.index]
        self.difficulty = self.scroll_diff = 0
        self.wave = []
        self.change_level(0)

    def change_level(self, index):
        charts = self.package.song.charts
        self.difficulty = index % len(charts)
        self.scroll_diff = max(0, min(self.difficulty, max(self.difficulty - 2, self.scroll_diff)))
        self.cache_key = record_key(self.package, self.chart)

    def artwork(self, index):
        if index not in self.art:
            package = self.entries[index]
            name = package.song.cover or package.song.background
            try:
                image = poster(package.get(name), name, (400, 400))
            except MEDIA_ERRORS:
                image = pg.Surface((400, 400))
                image.fill(SURFACE)
                icon(image, "music", 200, 200, MINT)
            self.art[index] = sleeve(image, 396, 12), sleeve(image, 62, 7)
        return self.art[index]

    def waveform(self, samples):
        blocks = 78
        v = samples[: len(samples) // blocks * blocks, 0].reshape(blocks, -1)
        rms = np.sqrt(np.mean(v * v, axis=1))
        self.wave = np.maximum(3, np.int32(32 * rms / max(0.01, rms.max())))

    def draw(self, s, ui, player, options, seconds):
        brand(s, "选曲")
        ui.button(s, "editor", (839, 28, 109, 42), "制谱器", "edit", quiet=True)
        ui.button(s, "guide", (959, 28, 114, 42), "玩法说明", "help", quiet=True)
        ui.button(s, "settings", (1087, 28, 96, 42), "设置", "settings", quiet=True)
        ui.button(s, "exit", (1195, 28, 42, 42), symbol="close", quiet=True)
        line(s, (49, 94), (1231, 94))
        if not self.entries:
            text(s, "曲库里还没有谱面", 640, 294, 30, WHITE, "bold", "center")
            text(s, "打开 ZIP 谱包，或在制谱器里创建第一首歌", 640, 351, 18, TEXT, "cn", "center")
            ui.button(s, "import", (526, 399, 228, 54), "打开谱包", "folder", True)
            return
        cover, _ = self.artwork(self.index)
        s.blit(self.disc, (202, 147))
        angle = (player.position / 4700 if player.playing else 0) * math.tau
        for phase in (angle, angle + math.pi):
            pg.draw.arc(s, (121, 146, 179), (211, 156, 382, 382), phase, phase + 0.17, 2)
        s.blit(cover, (79, 149))
        pg.draw.rect(s, (95, 117, 146), (79, 149, 396, 396), 1, 12)
        ui.button(s, "preview", (81, 579, 42, 42), symbol="pause" if player.playing else "play")
        pos = max(player.position, 0)
        progress = pos / max(1, player.duration)
        ui.area("seek", (142, 579, 390, 42))
        for i, h in enumerate(self.wave):
            panel(s, (144 + i * 5, 600 - h // 2, 3, int(h)), MINT if i < progress * 78 else (62, 78, 99), 2)
        text(s, clock(pos), 597, 598, 23, TEXT, "num", "midright")
        x = 662
        text(s, "曲目列表", x, 139, 22, WHITE, "bold")
        text(s, f"{self.index + 1:02}   /   {len(self.entries):02}", x + 113, 138, 19, MUTED, "num")
        if len(self.entries) > 2:
            for j, symbol in enumerate(("up", "down")):
                ui.button(s, symbol, (880 + 41 * j, 120, 36, 38), symbol=symbol)
        ui.button(s, "import", (1074, 118, 127, 40), "打开谱包", "folder", quiet=True)
        for j, package in enumerate(self.entries[self.top : self.top + 2]):
            index = self.top + j
            song = package.song
            y = 178 + j * 97
            r = (x, y, 545, 86)
            selected = index == self.index
            hover = ui.area(("song", index), r)
            base = (18, 43, 48) if selected else (29, 36, 54) if hover else SURFACE
            panel(s, r, base, 11, MINT if selected else LINE)
            s.blit(self.artwork(index)[1], (x + 13, y + 12))
            text(s, song.title, x + 94, y + 29, 21, WHITE, "bold", maximum=255)
            text(s, song.artist, x + 95, y + 59, 19, TEXT if selected else MUTED, "num", maximum=250)
            text(s, f"{song.bpm:g} BPM", x + 495, y + 29, 20, MINT if selected else TEXT, "num", "midright")
            length = player.duration if selected else song.length
            text(s, clock(length) if length else "--:--", x + 495, y + 58, 18, MUTED, "num", "midright")
            if selected:
                for k in range(3):
                    h = 5 + int((5 + 5 * math.sin(seconds * 10 - 2 * k)) if player.playing else 4)
                    panel(s, (x + 509 + 6 * k, y + 43 - h, 3, h * 2), MINT, 2)
        text(s, "选择难度", x, 405, 19, WHITE, "bold")
        text(s, f"{len(self.chart.notes)} NOTES", x + 545, 404, 21, TEXT, "num", "midright")
        charts = self.package.song.charts
        width = (545 - 12 * (min(3, len(charts)) - 1)) // min(3, len(charts))
        if len(charts) > 3:
            ui.button(s, "previous_diff", (x + 126, 388, 35, 35), symbol="prev")
            ui.button(s, "next_diff", (x + 169, 388, 35, 35), symbol="next")
        for i, chart in enumerate(charts[self.scroll_diff : self.scroll_diff + 3]):
            index = self.scroll_diff + i
            hot = self.difficulty == index
            left = x + i * (width + 12)
            rect = (left, 437, width, 60)
            hover = ui.area(("level", index), rect)
            color = (MINT, PINK, LILAC)[index % 3]
            base = tuple(12 + round(c * 0.14) for c in color) if hot else (34, 42, 61) if hover else SURFACE
            panel(s, rect, base, 9, color if hot else LINE)
            text(s, chart.name, left + 20, 466, 27, color, "italic", maximum=width - 89)
            text(
                s,
                f"LV. {chart.level:02}",
                left + width - 19,
                467,
                20,
                WHITE if hot else MUTED,
                "num",
                "midright",
            )
        icon(s, "trophy", x + 13, 532, GOLD)
        text(s, "最佳成绩", x + 38, 531, 16, MUTED)
        record = options["records"].get(self.cache_key)
        text(s, f"{record:07d}" if record is not None else "—", x + 545, 531, 24, WHITE, "num", "midright")
        hot = ui.area("start", (x, 568, 545, 65))
        panel(s, (x, 568, 545, 65), (129, 255, 226) if hot else MINT, 11)
        icon(s, "play", x + 204, 600, DARK, 12)
        text(s, "开始演出", x + 235, 600, 23, DARK, "bold")
        text(s, "ENTER", x + 511, 600, 18, (21, 92, 86), "num", "midright")
        line(s, (49, 661), (1231, 661))
        key(s, "up", 51, 690, 26)
        key(s, "down", 82, 690, 26)
        text(s, "切换曲目", 121, 689, 15, MUTED)
        key(s, "prev", 219, 690, 26)
        key(s, "next", 250, 690, 26)
        text(s, "切换难度", 289, 689, 15, MUTED)
        key(s, "SPACE", 389, 690, 57)
        text(s, "试听", 459, 689, 15, MUTED)
        key(s, "F11", 540, 690, 38)
        text(s, "全屏", 590, 689, 15, MUTED)
        text(s, player.status, 1220, 689, 18, MUTED, "num", "midright")


def guide(s, ui):
    r = modal(s, 742, 571)
    x, y = r.x + 43, r.y + 50
    text(s, "玩法说明", x, y, 26, WHITE, "bold")
    ui.button(s, "close", (r.right - 70, r.top + 27, 42, 42), symbol="close", quiet=True)
    text(s, "音符从右向左移动。在音符与白圈重合时，跟随节奏挥棒。", x, y + 52, 18, TEXT)
    examples = [
        ("left", "左手出击", "按 F 键，左手打到定点。"),
        ("right", "右手出击", "点击鼠标左键，右手打到定点。"),
        ("both", "双手大圈", "同时按 F 和鼠标左键，双臂绕肩画大圈。"),
        ("hold", "单手小圈", "按住对应键转小圈，直到长条尾端通过白圈。"),
        ("flick", "定向急停", "沿箭头快速移动鼠标，挥到该方向停住，无需按键。"),
    ]
    for i, (kind, name, desc) in enumerate(examples):
        cy = y + 113 + i * 57
        lane = int(kind == "right")
        if kind == "hold":
            line(s, (x + 10, cy), (x + 54, cy), MINT, 9)
        note_head(
            s,
            Note(
                0,
                "left" if kind == "hold" else kind,
                240 if kind == "hold" else 0,
                "up" if kind == "flick" else "",
            ),
            lane,
            x + 23,
            cy,
            True,
        )
        text(s, name, x + 74, cy, 18, WHITE, "bold")
        text(s, desc, x + 197, cy, 17, TEXT)
    line(s, (x, y + 376), (r.right - 43, y + 376))
    text(s, "PERFECT   ±50 ms", x, y + 408, 22, MINT, "num")
    text(s, "GREAT   ±98 ms", x + 241, y + 408, 22, LILAC, "num")
    text(s, "GOOD   ±145 ms", x + 464, y + 408, 22, GOLD, "num")
    text(s, "演出时鼠标会锁定在窗口内，按 Esc 暂停并释放鼠标。", x, y + 469, 16, MUTED)


def settings(s, ui, values, player):
    r = modal(s, 692, 569)
    x, y = r.x + 44, r.y + 49
    text(s, "演出设置", x, y, 26, WHITE, "bold")
    ui.button(s, "close", (r.right - 71, r.top + 26, 42, 42), symbol="close", quiet=True)
    for i, (key_, label, _, lo, hi, step, unit) in enumerate(SETTINGS):
        cy = y + 74 + i * 59
        value = values[key_]
        text(s, label, x, cy, 18, TEXT, "bold")
        panel(s, (x + 167, cy - 2, 205, 5), LINE, 3)
        width = round(205 * (value - lo) / (hi - lo))
        panel(s, (x + 167, cy - 2, width, 5), MINT, 3)
        pg.draw.circle(s, MINT, (x + 167 + width, cy), 7)
        ui.area(("slider", i), (x + 156, cy - 17, 227, 34))
        ui.button(s, ("option", i, -1), (x + 405, cy - 18, 36, 36), symbol="minus")
        text(s, str(value) + unit, x + 503, cy, 22, WHITE, "num", "center")
        ui.button(s, ("option", i, 1), (x + 568, cy - 18, 36, 36), symbol="plus")
    line(s, (x, y + 352), (r.right - 44, y + 352))
    text(s, "经常显示 SLOW 时调大判定偏移，FAST 时调小。", x, y + 386, 16, TEXT)
    text(s, "通过时间越长，音符速度越慢。挥棒距离越短，鼠标越灵敏。", x, y + 418, 16, MUTED)
    text(s, player.status, x, y + 476, 20, MINT, "num")
    ui.button(s, "reset", (r.right - 164, y + 454, 120, 44), "恢复默认")


def pause(s, ui, practice):
    r = modal(s, 408, 390)
    text(s, "暂停演出", 640, r.y + 58, 29, WHITE, "bold", "center")
    for i, (action, label) in enumerate(
        [("resume", "继续演出"), ("retry", "重新开始"), ("back", "返回制谱器" if practice else "返回选曲")]
    ):
        ui.button(s, action, (493, r.y + 112 + i * 76, 294, 54), label, primary=i == 0)
    text(s, "ESC   继续     /     R   重试     /     Q   返回", 640, r.y + 349, 15, MUTED, "cn", "center")


def results(s, ui, game):
    judge = game.judge
    song = game.package.song
    brand(s, "演出成绩")
    line(s, (50, 94), (1230, 94))
    text(s, song.title, 90, 173, 34, WHITE, "bold", maximum=430)
    text(
        s,
        f"{song.artist}    /    {game.chart.name}  LV.{game.chart.level}",
        91,
        221,
        23,
        MUTED,
        "num",
        maximum=435,
    )
    text(s, rank(judge.accuracy), 200, 378, 261, MINT, "hero", "center")
    text(s, "SCORE", 321, 320, 24, MUTED, "num")
    text(s, f"{judge.score:07d}", 316, 379, 67, WHITE, "hero")
    if judge.best == len(game.chart.notes):
        text(s, "ALL PERFECT" if judge.accuracy == 100 else "FULL COMBO", 326, 446, 31, GOLD, "italic")
    elif game.new_record:
        text(s, "NEW RECORD", 326, 446, 31, GOLD, "italic")
    for i, (grade, count) in enumerate(judge.counts.items()):
        y = 176 + i * 69
        text(s, grade, 678, y, 31, GRADES[grade], "italic")
        text(s, count, 1180, y, 33, WHITE, "num", "midright")
        line(s, (678, y + 32), (1180, y + 32))
    for x, title, value in [
        (678, "准确率", f"{judge.accuracy:.2f}%"),
        (965, "最大连击", f"{judge.best} / {len(game.chart.notes)}"),
    ]:
        text(s, title, x, 461, 17, MUTED)
        text(s, value, x, 504, 39, WHITE, "italic")
    ui.button(s, "back", (681, 585, 228, 58), "返回制谱器" if game.practice else "返回选曲", "prev")
    ui.button(s, "retry", (944, 585, 236, 58), "重新演出", "play", True)
    text(s, "ESC   返回      /      ENTER   重试", 89, 614, 16, MUTED)
