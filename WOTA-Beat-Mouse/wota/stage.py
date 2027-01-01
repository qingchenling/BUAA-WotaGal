"""Two-hand choreography and the horizontal beat lanes."""

import math
from bisect import bisect_right
from functools import lru_cache

import pygame as pg
from pygame import Vector2 as V

from .dance import Dance
from .ui import (
    COLORS,
    DARK,
    DIM,
    GOLD,
    LILAC,
    LINE,
    MINT,
    MUTED,
    PINK,
    SURFACE,
    TEXT,
    WHITE,
    arrow,
    clock,
    icon,
    line,
    panel,
    text,
)

TARGET = 252
TRACKS = (492, 570)
LIMIT = 1198
GRADES = {"PERFECT": MINT, "GREAT": LILAC, "GOOD": GOLD, "MISS": PINK}


@lru_cache(36)
def light(color, radius):
    image = pg.Surface((radius * 2, radius * 2))
    for r in range(radius, 0, -1):
        c = [round(k * (1 - r / radius) ** 2 * 0.58) for k in color]
        pg.draw.circle(image, c, (radius, radius), r)
    return image


def glow(s, pos, color, radius):
    image = light(color, radius)
    s.blit(image, image.get_rect(center=pos), special_flags=pg.BLEND_RGB_ADD)


def penlight(s, start, end, color, width=7):
    for w, c in ((width + 2, color), (width - 3, WHITE)):
        line(s, start, end, c, w)
        for point in (start, end):
            pg.draw.circle(s, c, point, w * 0.5)
    glow(s, end, color, 36)


class Dancer(Dance):
    def __init__(self, notes=(), offset=0):
        super().__init__(notes, offset)
        self.layer = pg.Surface((480, 320))

    def trails(self, s, t, beat, center):
        # Sample the actual moving shoulders, elbows and sticks in world space.
        # Each ribbon spans the luminous shaft, even when the wrist turns back.
        poses = [self.pose(t - i * 7, beat) for i in range(44)]
        mid = V(self.layer.get_rect().center)
        self.layer.fill((0, 0, 0))
        for side, color in enumerate(COLORS):
            path = []
            for pose in poses:
                _, _, wrist, tip = pose.arms[side]
                path.append((mid + tip, tip - wrist))
            # A dim fan from the grip, with a narrow hot edge along the tip.
            for outer, inner, strength in ((-0.12, 0.79, 0.12), (-0.05, 0.38, 0.28),
                                            (0, 0.13, 0.60)):
                for i in range(len(path) - 1, 0, -1):
                    a, u = path[i]
                    b, v = path[i - 1]
                    fade = (1 - i / len(path)) ** 1.45 * strength
                    tint = tuple(int(k * fade) for k in color)
                    pg.draw.polygon(self.layer, tint, (a - u * outer, b - v * outer,
                                                       b - v * inner, a - u * inner))
            for i in range(len(path) - 1, 0, -1):
                a, u = path[i]
                b, v = path[i - 1]
                fade = (1 - i / len(path)) ** 1.5
                line(self.layer, a, b, tuple(int(k * fade) for k in color), 2)
                line(self.layer, a - u * 0.66, b - v * 0.66,
                     tuple(int(k * fade * 0.42) for k in color), 1)
        s.blit(self.layer, center - mid, special_flags=pg.BLEND_RGB_ADD)
        return poses[0]

    def draw(self, s, t, beat, center=(640, 291)):
        center = V(center)
        pose = self.trails(s, t, beat, center)
        ink = (12, 17, 31)
        fabric = (29, 39, 60)
        hip = center + pose.hip
        origin = center + pose.chest
        across = pose.across
        down = V(-across.y, across.x)

        def point(x, y):
            return origin + across * x + down * y

        def shape(points, color):
            pg.draw.polygon(s, color, [point(x, y) for x, y in points])

        # Planted feet. Knees open into the downbeat and take the hip's weight.
        line(s, center + V(-101, 129), center + V(101, 129), LINE, 2)
        for sign in (-1, 1):
            foot = center + V(sign * 69, 123)
            knee = foot + V(pose.hip.x * 0.36 + sign * (pose.hip.y - 72) * 0.55,
                            -25 + (pose.hip.y - 67) * 0.3)
            thigh = hip + V(sign * 17, 3)
            for a, b, w in ((thigh, knee, 26), (knee, foot, 20)):
                line(s, a, b, ink, w)
                pg.draw.circle(s, ink, a, w * 0.49)
                edge = V(sign * 6, -2)
                line(s, a + edge, b + edge, fabric, 9)
            pg.draw.polygon(s, ink, [foot + V(sign * x, y) for x, y in
                                     ((-11, 5), (-8, -4), (7, -6), (20, 1), (20, 5))])
            line(s, foot + V(sign * -10, 4), foot + V(sign * 19, 4), (57, 68, 92), 2)
        shape(
            [
                (-11, -21),
                (-35, -10),
                (-35, 12),
                (-27, 34),
                (-33, 77),
                (30, 77),
                (27, 37),
                (35, 12),
                (33, -10),
                (12, -20),
            ],
            fabric,
        )
        shape(
            [(-22, 10), (-13, 47), (-25, 65), (22, 69), (15, 51), (23, 17), (11, 40), (-6, 37)],
            (19, 27, 45),
        )
        shape([(-34, -8), (-29, -14), (-15, -18), (-26, -10), (-27, 22), (-33, 50)], (48, 103, 109))
        shape([(32, -10), (26, -14), (13, -18), (23, -9), (24, 24), (32, 52)], (100, 48, 82))
        shape([(-15, -22), (-10, -36), (10, -36), (15, -19), (2, -13)], ink)
        shape([(-22, -22), (-17, -10), (0, -2), (18, -12), (20, -21), (0, -15)], (44, 55, 79))
        shape(
            [
                (-17, -34),
                (-22, -44),
                (-18, -43),
                (-23, -54),
                (-15, -52),
                (-13, -62),
                (-9, -60),
                (-4, -67),
                (5, -64),
                (11, -67),
                (18, -58),
                (22, -58),
                (19, -48),
                (24, -44),
                (20, -43),
                (17, -34),
                (12, -24),
                (-9, -24),
            ],
            (42, 52, 75),
        )
        shape(
            [
                (-20, -48),
                (-10, -55),
                (-13, -47),
                (2, -60),
                (1, -53),
                (14, -59),
                (20, -44),
                (16, -32),
                (9, -24),
                (-10, -24),
            ],
            ink,
        )
        line(s, point(-18, -40), point(0, -42), MINT, 3)
        line(s, point(0, -42), point(17, -41), PINK, 3)
        for side, color in enumerate(COLORS):
            sign = 2 * side - 1
            line(s, point(sign * 9, 10), point(0, 27), color, 4)
        for side, color in enumerate(COLORS):
            shoulder, elbow, wrist, tip = (center + p for p in pose.arms[side])
            for a, b, w in ((shoulder, elbow, 19), (elbow, wrist, 14)):
                unit = (b - a).normalize()
                delta = V(unit.y, -unit.x) * ((2 * side - 1) * w * 0.35)
                for c, width in ((ink, w + 4), (fabric, w)):
                    line(s, a, b, c, width)
                    for end in (a, b):
                        pg.draw.circle(s, c, end, width / 2)
                line(s, a + delta, b + delta, tuple(int(k * 0.54) for k in color), 2)
            unit = (tip - wrist).normalize()
            line(s, wrist - unit * 10, wrist + unit * 14, WHITE, 4)
            pg.draw.circle(s, ink, wrist, 10)
            pg.draw.circle(s, (57, 68, 92), wrist, 8)
            penlight(s, wrist + unit * 10, tip, color)


def note_head(s, note, lane, x, y, small=False):
    c = COLORS[lane]
    x, y = round(x), round(y)
    r = 15 if small else 22
    if note.direction:
        points = [(x - r - 4, y), (x, y - r - 4), (x + r + 4, y), (x, y + r + 4)]
        pg.draw.polygon(s, GOLD, points)
        arrow(s, note.direction, x, y, r * 0.66, DARK)
    elif note.kind == "both":
        pg.draw.circle(s, LILAC, (x, y), r)
        pg.draw.circle(s, DARK, (x, y), r - 4)
        for sign in (-1, 1):
            line(
                s,
                (x + sign * int(0.45 * r), y - int(0.45 * r)),
                (x, y + int(0.45 * r)),
                COLORS[int(sign > 0)],
                4,
            )
    else:
        pg.draw.circle(s, c, (x, y), r)
        pg.draw.circle(s, DARK, (x, y), r - 4)
        if note.duration:
            for sign in (-1, 1):
                line(s, (x + sign * 4, y - r * 0.4), (x + sign * 4, y + r * 0.4), c, 4)
        else:
            pg.draw.circle(s, c, (x, y), r // 2)
            pg.draw.circle(s, WHITE, (x, y), r // 4)


def lanes(s, song, judge, now, travel, pressed):
    speed = (LIMIT - TARGET) / travel
    panel(s, (65, 449, 1150, 164), (14, 20, 33), 17, LINE)
    for lane, y in enumerate(TRACKS):
        color = COLORS[lane]
        panel(s, (77, y - 32, 130, 64), (21, 32, 49) if not pressed[lane] else (40, 54, 71), 10)
        text(s, ("左手", "右手")[lane], 149, y, 16, color, "bold", "center")
        if lane:
            icon(s, "mouse", 103, y, color)
        else:
            panel(s, (90, y - 13, 27, 27), DARK, 5, color)
            text(s, "F", 104, y - 1, 22, color, "num", "center")
        line(s, (215, y), (LIMIT, y), LINE, 2)
        line(s, (TARGET - 27, y + 30), (LIMIT, y + 30), (25, 34, 51))
    pulse = max(0, 1 - ((now - song.offset) % song.beat) / 155)
    first = math.floor((now - song.offset) / song.beat)
    for b in range(first, first + int(travel / song.beat) + 2):
        x = TARGET + (song.offset + b * song.beat - now) * speed
        if TARGET < x < LIMIT:
            line(
                s, (x, 465), (x, 597), (50, 62, 82) if b % 4 == 0 else (29, 39, 57), 2 if b % 4 == 0 else 1
            )
            for y in TRACKS:
                pg.draw.circle(s, DIM if b % 4 == 0 else (51, 61, 82), (x, y), 3 if b % 4 == 0 else 2)
    line(s, (TARGET, 451), (TARGET, 610), TEXT, 2)
    for lane, y in enumerate(TRACKS):
        c = COLORS[lane]
        if pulse or pressed[lane]:
            glow(s, (TARGET, y), c, 46 if pressed[lane] else 32)
        pg.draw.circle(s, DARK, (TARGET, y), 28)
        pg.draw.circle(s, c if pressed[lane] else WHITE, (TARGET, y), 29, 3)
        pg.draw.circle(s, c, (TARGET, y), int(19 + pulse * 4), 2)
    s.set_clip((209, 440, 997, 180))
    visible = judge.notes[judge.expired : bisect_right(judge.times, now + travel + 80)]
    active = [note for note, delta in judge.holds.values()]
    upcoming = [n for n in visible if n not in active]
    for n in reversed(active + upcoming):
        if n in judge.done:
            continue
        x = max(220, TARGET + (n.time - now) * speed)
        if n in active:
            x = TARGET
        if n.kind == "both":
            line(s, (x, TRACKS[0]), (x, TRACKS[1]), LILAC, 5)
        for lane in n.lanes:
            y = TRACKS[lane]
            c = COLORS[lane]
            if n.duration:
                tail = TARGET + (n.end - now) * speed
                if tail > x:
                    line(s, (x, y), (tail, y), c, 17)
                    line(s, (x, y), (tail, y), DARK, 9)
                    pg.draw.circle(s, c, (tail, y), 10)
                    pg.draw.circle(s, DARK, (tail, y), 5)
            if n in judge.pending and judge.pending[n][0] == lane:
                glow(s, (x, y), WHITE, 36)
            note_head(s, n, lane, x, y)
    s.set_clip(None)
    for hit in reversed(judge.hits):
        age = (now - hit.time) / 330
        if age > 1:
            break
        if age < 0 or hit.grade == "MISS":
            continue
        for lane in hit.note.lanes:
            y = TRACKS[lane]
            color = tuple(int(c * (1 - age)) for c in COLORS[lane])
            pg.draw.circle(s, color, (TARGET, y), 33 + age * 22, 2)
            for i in range(9):
                unit = V(1, 0).rotate(i * 40 + hit.note.time)
                v = V(TARGET, y) + unit * (32 + age * 47)
                line(s, v, v + unit * (9 * (1 - age)), color, 2)


def cue(s, judge, now, travel):
    # Explain the approaching special note without covering the player's target.
    upcoming = judge.notes[judge.expired : bisect_right(judge.times, now + min(1150, travel))]
    for note in upcoming:
        if (
            note in judge.done
            or note.time < now
            or not (note.direction or note.duration or note.kind == "both")
        ):
            continue
        if note.direction:
            word = {"up": "上", "down": "下", "left": "左", "right": "右"}[note.direction]
            label = f"鼠标向{word}划动"
            color = GOLD
        elif note.duration:
            label = "按住 F 键" if note.kind == "left" else "按住鼠标左键"
            color = COLORS[note.lanes[0]]
        else:
            label = "F + 鼠标左键"
            color = LILAC
        note_head(s, note, note.lanes[0], 1031, 342, True)
        text(s, label, 1031, 388, 18, color, "bold", "center")
        break


def draw_play(s, player, song, chart, judge, dancer, now, travel, pressed, practice):
    text(s, song.title, 58, 55, 25, WHITE, "bold", maximum=355)
    text(
        s,
        f"{chart.name}   LV.{chart.level}    /    {song.bpm:g} BPM",
        59,
        90,
        21,
        MUTED,
        "num",
        maximum=362,
    )
    text(s, f"{judge.score:07d}", 1135, 51, 45, WHITE, "hero", "midright")
    text(s, f"{judge.accuracy:.2f}%", 1135, 92, 25, MINT, "italic", "midright")
    panel(s, (1164, 39, 47, 47), SURFACE, 10, LINE)
    icon(s, "pause", 1187, 62)
    text(s, "ESC", 1187, 100, 16, MUTED, "num", "center")
    if judge.combo:
        text(s, judge.combo, 640, 85, 74, WHITE, "hero", "center")
        text(s, "C O M B O", 640, 139, 18, MINT, "num", "center")
    elif now < chart.notes[0].time:
        text(s, "READY", 640, 106, 51, WHITE, "hero", "center")
    dancer.draw(s, now, song.beat)
    if chart.level <= 3 or practice:
        cue(s, judge, now, travel)
    if judge.hits and 0 <= now - judge.hits[-1].time < 640:
        hit = judge.hits[-1]
        text(s, hit.grade, TARGET, 370, 42, GRADES[hit.grade], "hero", "center")
        if hit.grade not in ("MISS", "PERFECT") and not judge.holds:
            text(
                s,
                ("FAST" if hit.delta < 0 else "SLOW") + f"  {abs(hit.delta):.0f} ms",
                TARGET,
                408,
                20,
                TEXT,
                "num",
                "center",
            )
    if judge.holds:
        text(s, "HOLD", TARGET, 416, 23, GOLD, "italic", "center")
    lanes(s, song, judge, now, travel, pressed)
    text(s, clock(now), 68, 662, 21, TEXT, "num")
    text(s, clock(player.duration), 1212, 662, 21, MUTED, "num", "midright")
    panel(s, (128, 660, 1024, 4), LINE, 2)
    progress = max(0, min(1, now / max(1, player.duration)))
    panel(s, (128, 660, round(1024 * progress), 4), MINT, 2)
    pg.draw.circle(s, MINT, (128 + 1024 * progress, 662), 5)
    if practice:
        text(s, "试打模式", 60, 132, 16, GOLD, "bold")
