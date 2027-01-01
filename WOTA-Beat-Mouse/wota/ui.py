import os
from functools import lru_cache
from math import cos, pi, sin
from pathlib import Path

import pygame as pg
from pygame import Rect, Vector2

from .chart import ASSETS

WHITE = (242, 246, 255)
TEXT = (193, 203, 221)
MUTED = (143, 155, 183)
DIM = (82, 95, 124)
LINE = (42, 51, 71)
SURFACE = (21, 28, 43)
HOVER = (34, 43, 64)
DARK = (9, 13, 23)
MINT = (66, 244, 205)
PINK = (255, 102, 155)
GOLD = (255, 202, 100)
LILAC = (180, 153, 255)
COLORS = (MINT, PINK)


@lru_cache(128)
def font(size, face):
    if face in ("cn", "bold"):
        folder = Path(os.environ["WINDIR"]) / "Fonts"
        candidates = (
            ("msyhbd.ttc", "msyh.ttc", "simhei.ttf")
            if face == "bold"
            else ("msyh.ttc", "msyhbd.ttc", "simhei.ttf")
        )
        path = next((folder / f for f in candidates if (folder / f).exists()), None)
        return pg.font.Font(path, size)
    styles = {"num": "SemiBold", "hero": "ExtraBoldItalic", "italic": "BoldItalic"}
    return pg.font.Font(ASSETS / f"BarlowCondensed-{styles[face]}.ttf", size)


@lru_cache(650)
def render(content, size, color, face, maximum):
    if face not in ("cn", "bold") and any(ord(char) > 255 for char in content):
        face = "bold"
    f = font(size, face)
    if maximum and f.size(content)[0] > maximum:
        while content and f.size(content + "…")[0] > maximum:
            content = content[:-1]
        content += "…"
    return f.render(content, True, color)


def text(screen, content, x, y, size=18, color=WHITE, face="cn", align="midleft", maximum=None):
    image = render(str(content), size, color, face, maximum)
    rect = image.get_rect(**{align: (round(x), round(y))})
    screen.blit(image, rect)
    return rect


def clock(ms, precise=False):
    value = max(0, round(ms))
    seconds = value // 1000
    stamp = f"{seconds // 60:02}:{seconds % 60:02}"
    return stamp + f".{value % 1000:03}" if precise else stamp


def panel(screen, rect, color=SURFACE, radius=10, border=None):
    rect = Rect(rect)
    pg.draw.rect(screen, color, rect, border_radius=radius)
    if border:
        pg.draw.rect(screen, border, rect, width=1, border_radius=radius)
    return rect


def line(screen, a, b, color=LINE, width=1):
    pg.draw.line(screen, color, a, b, width)


def logo(screen, x, y, size=1):
    for i, color in enumerate(COLORS):
        dx = (-1 if i == 0 else 1) * size
        start = (x + 3 * dx, y + 9 * size)
        end = (x + 14 * dx, y - 13 * size)
        line(screen, start, end, color, round(6 * size))
        for pos in (start, end):
            pg.draw.circle(screen, color, pos, 3 * size)
        line(screen, (x + dx, y + 13 * size), (x - 2 * dx, y + 19 * size), WHITE, max(2, round(4 * size)))
    for a in (-0.6, 0, 0.6):
        line(
            screen,
            (x + sin(a) * 15 * size, y - cos(a) * 15 * size),
            (x + sin(a) * 20 * size, y - cos(a) * 20 * size),
            WHITE,
            2,
        )


def brand(s, title=None):
    logo(s, 61, 49)
    pos = text(s, "WOTA", 91, 47, 38, WHITE, "hero")
    pos = text(s, "BEAT", pos.right + 6, 47, 38, MINT, "hero")
    if title:
        line(s, (pos.right + 25, 36), (pos.right + 25, 62))
        text(s, title, pos.right + 49, 49, 18, TEXT, "bold")


def arrow(s, direction, x, y, size, color):
    u = Vector2({"up": (0, -1), "right": (1, 0), "down": (0, 1), "left": (-1, 0)}[direction])
    v = Vector2(-u.y, u.x)
    points = [
        (1, 0),
        (0.08, 1),
        (-0.24, 0.66),
        (0.15, 0.24),
        (-1, 0.24),
        (-1, -0.24),
        (0.15, -0.24),
        (-0.24, -0.66),
        (0.08, -1),
    ]
    pg.draw.polygon(s, color, [Vector2(x, y) + (u * a + v * b) * size for a, b in points])


def icon(s, name, x, y, c=WHITE, r=10):
    x, y = int(x), int(y)
    if name in ("next", "prev", "up", "down"):
        a = Vector2({"next": (1, 0), "prev": (-1, 0), "up": (0, -1), "down": (0, 1)}[name]) * (0.65 * r)
        b = Vector2(-a.y, a.x)
        p = Vector2(x, y)
        pg.draw.lines(s, c, False, [p - a * 0.48 + b, p + a * 0.55, p - a * 0.48 - b], 3)
    elif name == "play":
        pg.draw.polygon(s, c, [(x - r * 0.6, y - r), (x + r, y), (x - r * 0.6, y + r)])
    elif name == "pause":
        for step in (-1, 1):
            line(
                s,
                (x + step * r * 0.42, y - r * 0.8),
                (x + step * r * 0.42, y + r * 0.8),
                c,
                round(r * 0.42),
            )
    elif name in ("close", "plus", "minus"):
        if name == "close":
            line(s, (x - r * 0.7, y - r * 0.7), (x + r * 0.7, y + r * 0.7), c, 2)
            line(s, (x - r * 0.7, y + r * 0.7), (x + r * 0.7, y - r * 0.7), c, 2)
        else:
            line(s, (x - r * 0.6, y), (x + r * 0.6, y), c, 2)
            if name == "plus":
                line(s, (x, y - r * 0.6), (x, y + r * 0.6), c, 2)
    elif name == "edit":
        pg.draw.lines(
            s, c, True, [(x - 9, y + 9), (x - 7, y + 3), (x + 5, y - 9), (x + 9, y - 5), (x - 3, y + 7)], 2
        )
        line(s, (x + 2, y - 6), (x + 6, y - 2), c, 2)
        line(s, (x + 1, y + 9), (x + 10, y + 9), c, 2)
    elif name == "help":
        pg.draw.circle(s, c, (x, y), 11, 2)
        text(s, "?", x, y - 1, 19, c, "num", "center")
    elif name == "settings":
        for i, dx in enumerate((4, -4, 2)):
            cy = y - 7 + 7 * i
            line(s, (x - 10, cy), (x + 10, cy), c, 2)
            pg.draw.circle(s, c, (x + dx, cy), 3.5)
            pg.draw.circle(s, DARK, (x + dx, cy), 1.5)
    elif name == "clock":
        pg.draw.circle(s, c, (x, y), r, 2)
        pg.draw.lines(s, c, False, [(x, y - r * 0.6), (x, y), (x + r * 0.5, y + 2)], 2)
    elif name == "music":
        pg.draw.circle(s, c, (x - 6, y + 6), 4)
        pg.draw.circle(s, c, (x + 6, y + 3), 4)
        pg.draw.lines(s, c, False, [(x - 3, y + 6), (x - 3, y - 6), (x + 9, y - 9), (x + 9, y + 3)], 2)
    elif name == "bpm":
        pg.draw.lines(
            s,
            c,
            False,
            [(x - 11, y), (x - 6, y), (x - 3, y - 8), (x + 2, y + 8), (x + 6, y), (x + 11, y)],
            2,
        )
    elif name == "mouse":
        pg.draw.rect(s, c, (x - 8, y - 12, 17, 25), 2, 8)
        line(s, (x - 7, y - 2), (x + 7, y - 2), c, 2)
        line(s, (x, y - 11), (x, y - 2), c, 2)
        pg.draw.rect(s, c, (x - 6, y - 9, 6, 7), border_top_left_radius=5)
    elif name == "folder":
        pg.draw.lines(
            s,
            c,
            True,
            [
                (x - 10, y + 7),
                (x - 10, y - 8),
                (x - 3, y - 8),
                (x, y - 5),
                (x + 10, y - 5),
                (x + 10, y + 7),
            ],
            2,
        )
        line(s, (x - 9, y - 1), (x + 9, y - 1), c, 2)
    elif name == "trophy":
        pg.draw.arc(s, c, (x - 7, y - 14, 15, 18), pi, 2 * pi, 2)
        line(s, (x - 6, y - 9), (x + 6, y - 9), c, 2)
        for k in (-1, 1):
            line(s, (x + 6 * k, y - 9), (x + 6 * k, y - 3), c, 2)
            pg.draw.lines(
                s,
                c,
                False,
                [(x + 6 * k, y - 7), (x + 10 * k, y - 7), (x + 10 * k, y - 3), (x + 5 * k, y)],
                2,
            )
        line(s, (x, y + 4), (x, y + 9), c, 2)
        line(s, (x - 5, y + 9), (x + 5, y + 9), c, 2)


def key(s, label, x, y, width=32, color=TEXT):
    panel(s, (x, y - 13, width, 26), (23, 30, 45), 6, (52, 63, 84))
    if label in ("prev", "next", "up", "down"):
        icon(s, label, x + width // 2, y, color, 7)
    else:
        text(s, label, x + width / 2, y - 1, 16, color, "num", "center")


class Controls:
    def __init__(self):
        self.regions = []
        self.mouse = (-1, -1)

    def reset(self, pos):
        self.regions.clear()
        self.mouse = pos

    def area(self, name, rect):
        rect = Rect(rect)
        self.regions.append((rect, name))
        return rect.collidepoint(self.mouse)

    def at(self, pos):
        return next((name for rect, name in reversed(self.regions) if rect.collidepoint(pos)), None)

    def button(self, s, name, rect, label="", symbol="", primary=False, quiet=False, color=None):
        r = Rect(rect)
        hot = self.area(name, r)
        fg = DARK if primary else color or (WHITE if hot else TEXT)
        if primary:
            panel(s, r, (124, 255, 224) if hot else MINT, 9)
        elif hot or not quiet:
            panel(s, r, HOVER if hot else SURFACE, 8, None if quiet else LINE)
        if label:
            if symbol:
                icon(s, symbol, r.x + 21, r.centery, fg, 9)
            text(
                s,
                label,
                r.centerx + (13 if symbol else 0),
                r.centery,
                16,
                fg,
                "bold",
                "center",
                r.width - (36 if symbol else 8),
            )
        elif symbol:
            icon(s, symbol, *r.center, fg)
        return hot


def modal(s, width, height):
    overlay = pg.Surface(s.size, pg.SRCALPHA)
    overlay.fill((2, 5, 13, 204))
    s.blit(overlay, (0, 0))
    rect = Rect(0, 0, width, height)
    rect.center = (640, 360)
    panel(s, rect, (16, 22, 36), 18, (52, 65, 88))
    return rect
