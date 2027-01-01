## WOTA BEAT · 鼠标挥棒学技小游戏界面（原生 Ren'Py 8.5.3，1920x1080）
## 替代旧版 screen/_mg.rpy，支持 F 键左手 / 鼠标左键右手 / F+左键双手大圈 / 长按小圈 / 鼠标定向快划。

init python:
    import math
    import time
    from bisect import bisect_right
    import pygame_sdl2 as pg

    WB_SCALE = 1.5
    WB_TARGET = 252.0
    WB_TRACKS = (492.0, 570.0)
    WB_LIMIT = 1198.0

    WB_WHITE = (242, 246, 255)
    WB_TEXT = (193, 203, 221)
    WB_MUTED = (143, 155, 183)
    WB_DIM = (82, 95, 124)
    WB_LINE = (42, 51, 71)
    WB_SURFACE = (21, 28, 43)
    WB_DARK = (9, 13, 23)
    WB_MINT = (66, 244, 205)
    WB_PINK = (255, 102, 155)
    WB_GOLD = (255, 202, 100)
    WB_LILAC = (180, 153, 255)
    WB_COLORS = (WB_MINT, WB_PINK)
    WB_GRADES = {
        "PERFECT": WB_MINT,
        "GREAT": WB_LILAC,
        "GOOD": WB_GOLD,
        "MISS": WB_PINK,
    }

    WB_FONTS = {
        "hero": "assets/fonts/BarlowCondensed-ExtraBoldItalic.ttf",
        "italic": "assets/fonts/BarlowCondensed-BoldItalic.ttf",
        "num": "assets/fonts/BarlowCondensed-SemiBold.ttf",
        "cn": "assets/fonts/GlowSansSC-Normal-Book.otf",
        "bold": "assets/fonts/GlowSansSC-Normal-Book.otf",
    }

    def _wb_hex(rgb):
        return "#%02x%02x%02x" % (rgb[0], rgb[1], rgb[2])

    def _wb_p(x, y):
        return (int(round(x * WB_SCALE)), int(round(y * WB_SCALE)))

    def _wb_r(x, y, w, h):
        return (
            int(round(x * WB_SCALE)),
            int(round(y * WB_SCALE)),
            max(1, int(round(w * WB_SCALE))),
            max(1, int(round(h * WB_SCALE))),
        )

    def _wb_s(v):
        return max(1, int(round(v * WB_SCALE)))

    def _wb_rgba(rgb, alpha=255):
        return (rgb[0], rgb[1], rgb[2], max(0, min(255, int(alpha))))

    class WotaBeatDisplayable(renpy.Displayable):
        def __init__(self, song, chart, skill_name="", on_finish=None):
            super(WotaBeatDisplayable, self).__init__()
            self.song = song
            self.chart = chart
            self.skill_name = skill_name
            self.on_finish = on_finish

            self.delay = int(persistent.wota_beat_delay or 0)
            self.travel = int(persistent.wota_beat_travel or 1700)
            self.swing = int(persistent.wota_beat_swing or 34)

            self.judge = WotaJudge(chart.notes)
            self.stroke = WotaStroke()
            self.dance = WotaDance(chart.notes, song.offset)

            first_t = chart.notes[0].time if chart.notes else 0
            self.lead = float(min(0, first_t - max(1500, self.travel)))
            self.pos_ms = self.lead
            self.anchor_wall = time.perf_counter()
            self.anchor_song = self.lead
            self.bgm_started = False

            self.pressed = [False, False]
            self.paused = False
            self.pause_ms = self.lead
            self.resume_at = 0.0
            self.finished = False
            self.result = None
            self.last_mouse = None
            self._text_cache = {}

            renpy.music.stop(channel="wota_beat_bgm", fadeout=0.05)

        def _now_ms(self):
            if self.paused:
                return self.pause_ms
            if self.resume_at:
                now_wall = time.perf_counter()
                if now_wall < self.resume_at:
                    return self.pause_ms
                self.resume_at = 0.0
                self.anchor_wall = now_wall
                self.anchor_song = self.pause_ms
                if self.bgm_started:
                    renpy.music.set_pause(False, channel="wota_beat_bgm")
            now_wall = time.perf_counter()
            est = self.anchor_song + (now_wall - self.anchor_wall) * 1000.0
            if not self.bgm_started and est >= 0.0:
                self.bgm_started = True
                renpy.music.play(self.song.audio, channel="wota_beat_bgm", loop=False)
                self.anchor_wall = now_wall
                self.anchor_song = 0.0
                est = 0.0
            elif self.bgm_started:
                mpos = renpy.music.get_pos("wota_beat_bgm")
                if mpos is not None and mpos > 0.02:
                    audio_ms = mpos * 1000.0
                    err = audio_ms - est
                    if abs(err) > 120.0:
                        self.anchor_song = audio_ms
                        self.anchor_wall = now_wall
                        est = audio_ms
                    else:
                        self.anchor_song += err * 0.12
                        est = self.anchor_song + (now_wall - self.anchor_wall) * 1000.0
            self.pos_ms = est
            return est

        def pause_game(self):
            if self.paused or self.finished:
                return
            self.pause_ms = self._now_ms()
            self.paused = True
            self.resume_at = 0.0
            self.pressed = [False, False]
            if self.bgm_started:
                renpy.music.set_pause(True, channel="wota_beat_bgm")
            renpy.restart_interaction()

        def resume_game(self):
            if not self.paused or self.finished:
                return
            self.paused = False
            self.resume_at = time.perf_counter() + 1.2
            self.stroke = WotaStroke()
            self.last_mouse = None
            renpy.restart_interaction()

        def retry_game(self):
            renpy.music.stop(channel="wota_beat_bgm", fadeout=0.05)
            self.judge = WotaJudge(self.chart.notes)
            self.stroke = WotaStroke()
            self.dance = WotaDance(self.chart.notes, self.song.offset)
            first_t = self.chart.notes[0].time if self.chart.notes else 0
            self.lead = float(min(0, first_t - max(1500, self.travel)))
            self.pos_ms = self.lead
            self.anchor_wall = time.perf_counter()
            self.anchor_song = self.lead
            self.bgm_started = False
            self.pressed = [False, False]
            self.paused = False
            self.resume_at = 0.0
            self.finished = False
            self.result = None
            self.last_mouse = None
            renpy.restart_interaction()

        def _finish_game(self):
            if self.finished:
                return
            self.finished = True
            renpy.music.stop(channel="wota_beat_bgm", fadeout=0.2)
            records = dict(persistent.wota_beat_records or {})
            rkey = wota_beat_record_key(self.song, self.chart)
            new_rec = self.judge.score > records.get(rkey, -1)
            if new_rec:
                records[rkey] = self.judge.score
                persistent.wota_beat_records = records
            res = self.judge.lowercase_counts()
            res["score"] = self.judge.score
            res["accuracy"] = self.judge.accuracy
            res["rank"] = wota_beat_rank(self.judge.accuracy)
            res["best_combo"] = self.judge.best
            res["total_notes"] = len(self.chart.notes)
            res["new_record"] = new_rec
            res["song_title"] = self.song.title
            res["song_artist"] = self.song.artist
            res["chart_name"] = self.chart.name
            res["chart_level"] = self.chart.level
            self.result = res
            if self.on_finish:
                self.on_finish(res)
            renpy.restart_interaction()

        def _play_hit(self, kind):
            sfx = "audio/wota_beat/hit_%s.wav" % kind
            renpy.music.play(sfx, channel="wota_beat_sfx", loop=False)

        def _text_disp(self, content, size, color, face):
            s_text = str(content)
            if face not in ("cn", "bold") and any(ord(ch) > 255 for ch in s_text):
                face = "bold"
            key = (s_text, int(size), color, face)
            disp = self._text_cache.get(key)
            if disp is None:
                if len(self._text_cache) > 400:
                    self._text_cache.clear()
                disp = Text(
                    s_text,
                    size=int(round(size * WB_SCALE)),
                    color=_wb_hex(color),
                    font=WB_FONTS[face],
                    bold=(face == "bold"),
                    substitute=False,
                )
                self._text_cache[key] = disp
            return disp

        def _blit_text(self, rv, content, x, y, size, color, face="cn", align="midleft", st=0, at=0):
            disp = self._text_disp(content, size, color, face)
            tr = renpy.render(disp, 1920, 1080, st, at)
            tw, th = tr.get_size()
            px, py = x * WB_SCALE, y * WB_SCALE
            if align == "center":
                ox, oy = px - tw * 0.5, py - th * 0.5
            elif align == "midright":
                ox, oy = px - tw, py - th * 0.5
            else:
                ox, oy = px, py - th * 0.5
            rv.blit(tr, (int(round(ox)), int(round(oy))))

        def _draw_panel(self, c, x, y, w, h, fill, border=None):
            r = _wb_r(x, y, w, h)
            c.rect(fill, r)
            if border:
                c.rect(border, r, 2)

        def _draw_arrow(self, c, direction, x, y, size, color):
            dirs = {"up": (0.0, -1.0), "right": (1.0, 0.0), "down": (0.0, 1.0), "left": (-1.0, 0.0)}
            ux, uy = dirs[direction]
            vx, vy = -uy, ux
            pts = [
                (1.0, 0.0), (0.08, 1.0), (-0.24, 0.66), (0.15, 0.24),
                (-1.0, 0.24), (-1.0, -0.24), (0.15, -0.24), (-0.24, -0.66), (0.08, -1.0),
            ]
            poly = [_wb_p(x + (ux * a + vx * b) * size, y + (uy * a + vy * b) * size) for a, b in pts]
            c.polygon(color, poly)

        def _draw_note_head(self, c, note, lane, x, y, small=False):
            col = WB_COLORS[lane]
            r = 15.0 if small else 22.0
            cx, cy = _wb_p(x, y)
            rs = _wb_s(r)
            if note.direction:
                d = r + 4.0
                pts = [_wb_p(x - d, y), _wb_p(x, y - d), _wb_p(x + d, y), _wb_p(x, y + d)]
                c.polygon(WB_GOLD, pts)
                self._draw_arrow(c, note.direction, x, y, r * 0.66, WB_DARK)
            elif note.kind == "both":
                c.circle(WB_LILAC, (cx, cy), rs)
                c.circle(WB_DARK, (cx, cy), max(1, _wb_s(r - 4.0)))
                for sign in (-1, 1):
                    c.line(
                        WB_COLORS[1 if sign > 0 else 0],
                        _wb_p(x + sign * 0.45 * r, y - 0.45 * r),
                        _wb_p(x, y + 0.45 * r),
                        _wb_s(4),
                    )
            else:
                c.circle(col, (cx, cy), rs)
                c.circle(WB_DARK, (cx, cy), max(1, _wb_s(r - 4.0)))
                if note.duration:
                    for sign in (-1, 1):
                        c.line(col, _wb_p(x + sign * 4.0, y - r * 0.4), _wb_p(x + sign * 4.0, y + r * 0.4), _wb_s(4))
                else:
                    c.circle(col, (cx, cy), max(1, rs // 2))
                    c.circle(WB_WHITE, (cx, cy), max(1, rs // 4))

        def _draw_dancer(self, c, now, beat):
            center = WotaVec2(640.0, 291.0)
            poses = [self.dance.pose(now - i * 9.0, beat) for i in range(30)]
            for side, col in enumerate(WB_COLORS):
                path = []
                for p in poses:
                    _, _, wrist, tip = p.arms[side]
                    path.append((center + tip, tip - wrist))
                for outer, inner, strength in ((-0.10, 0.76, 0.14), (-0.04, 0.34, 0.30), (0.0, 0.12, 0.58)):
                    for i in range(len(path) - 1, 0, -1):
                        a, u = path[i]
                        b, v = path[i - 1]
                        fade = ((1.0 - i / float(len(path))) ** 1.45) * strength
                        alpha = int(255 * fade)
                        if alpha < 4:
                            continue
                        p1 = a - u * outer
                        p2 = b - v * outer
                        p3 = b - v * inner
                        p4 = a - u * inner
                        c.polygon(_wb_rgba(col, alpha), [_wb_p(p1.x, p1.y), _wb_p(p2.x, p2.y), _wb_p(p3.x, p3.y), _wb_p(p4.x, p4.y)])
                for i in range(len(path) - 1, 0, -1):
                    a, _ = path[i]
                    b, _ = path[i - 1]
                    fade = (1.0 - i / float(len(path))) ** 1.5
                    alpha = int(240 * fade)
                    if alpha >= 6:
                        c.line(_wb_rgba(col, alpha), _wb_p(a.x, a.y), _wb_p(b.x, b.y), _wb_s(2))

            pose = poses[0]
            ink = (12, 17, 31)
            fabric = (29, 39, 60)
            hip = center + pose.hip
            origin = center + pose.chest
            across = pose.across
            down = WotaVec2(-across.y, across.x)

            def pt(x, y):
                v = origin + across * x + down * y
                return _wb_p(v.x, v.y)

            def shape(points, col):
                c.polygon(col, [pt(x, y) for x, y in points])

            c.line(WB_LINE, _wb_p(center.x - 101, center.y + 129), _wb_p(center.x + 101, center.y + 129), _wb_s(2))
            for sign in (-1.0, 1.0):
                foot = center + WotaVec2(sign * 69.0, 123.0)
                knee = foot + WotaVec2(
                    pose.hip.x * 0.36 + sign * (pose.hip.y - 72.0) * 0.55,
                    -25.0 + (pose.hip.y - 67.0) * 0.3,
                )
                thigh = hip + WotaVec2(sign * 17.0, 3.0)
                for a, b, w in ((thigh, knee, 26), (knee, foot, 20)):
                    c.line(ink, _wb_p(a.x, a.y), _wb_p(b.x, b.y), _wb_s(w))
                    c.circle(ink, _wb_p(a.x, a.y), _wb_s(w * 0.49))
                    edge = WotaVec2(sign * 6.0, -2.0)
                    c.line(fabric, _wb_p(a.x + edge.x, a.y + edge.y), _wb_p(b.x + edge.x, b.y + edge.y), _wb_s(9))
                shoe = [_wb_p(foot.x + sign * x, foot.y + y) for x, y in ((-11, 5), (-8, -4), (7, -6), (20, 1), (20, 5))]
                c.polygon(ink, shoe)
                c.line((57, 68, 92), _wb_p(foot.x + sign * -10, foot.y + 4), _wb_p(foot.x + sign * 19, foot.y + 4), _wb_s(2))

            shape([(-11, -21), (-35, -10), (-35, 12), (-27, 34), (-33, 77), (30, 77), (27, 37), (35, 12), (33, -10), (12, -20)], fabric)
            shape([(-22, 10), (-13, 47), (-25, 65), (22, 69), (15, 51), (23, 17), (11, 40), (-6, 37)], (19, 27, 45))
            shape([(-34, -8), (-29, -14), (-15, -18), (-26, -10), (-27, 22), (-33, 50)], (48, 103, 109))
            shape([(32, -10), (26, -14), (13, -18), (23, -9), (24, 24), (32, 52)], (100, 48, 82))
            shape([(-15, -22), (-10, -36), (10, -36), (15, -19), (2, -13)], ink)
            shape([(-22, -22), (-17, -10), (0, -2), (18, -12), (20, -21), (0, -15)], (44, 55, 79))
            shape([(-17, -34), (-22, -44), (-18, -43), (-23, -54), (-15, -52), (-13, -62), (-9, -60), (-4, -67), (5, -64), (11, -67), (18, -58), (22, -58), (19, -48), (24, -44), (20, -43), (17, -34), (12, -24), (-9, -24)], (42, 52, 75))
            shape([(-20, -48), (-10, -55), (-13, -47), (2, -60), (1, -53), (14, -59), (20, -44), (16, -32), (9, -24), (-10, -24)], ink)
            c.line(WB_MINT, pt(-18, -40), pt(0, -42), _wb_s(3))
            c.line(WB_PINK, pt(0, -42), pt(17, -41), _wb_s(3))
            for side, col in enumerate(WB_COLORS):
                sign = 2 * side - 1
                c.line(col, pt(sign * 9, 10), pt(0, 27), _wb_s(4))

            for side, col in enumerate(WB_COLORS):
                shoulder, elbow, wrist, tip = (center + p for p in pose.arms[side])
                for a, b, w in ((shoulder, elbow, 19), (elbow, wrist, 14)):
                    unit = (b - a).normalize()
                    delta = WotaVec2(unit.y, -unit.x) * ((2 * side - 1) * w * 0.35)
                    for col2, wid in ((ink, w + 4), (fabric, w)):
                        c.line(col2, _wb_p(a.x, a.y), _wb_p(b.x, b.y), _wb_s(wid))
                        c.circle(col2, _wb_p(a.x, a.y), _wb_s(wid * 0.5))
                        c.circle(col2, _wb_p(b.x, b.y), _wb_s(wid * 0.5))
                    rim = (int(col[0] * 0.54), int(col[1] * 0.54), int(col[2] * 0.54))
                    c.line(rim, _wb_p(a.x + delta.x, a.y + delta.y), _wb_p(b.x + delta.x, b.y + delta.y), _wb_s(2))
                unit = (tip - wrist).normalize()
                grip0 = wrist - unit * 10.0
                grip1 = wrist + unit * 14.0
                c.line(WB_WHITE, _wb_p(grip0.x, grip0.y), _wb_p(grip1.x, grip1.y), _wb_s(4))
                c.circle(ink, _wb_p(wrist.x, wrist.y), _wb_s(10))
                c.circle((57, 68, 92), _wb_p(wrist.x, wrist.y), _wb_s(8))
                shaft0 = wrist + unit * 10.0
                for rad, a_val in ((32, 26), (20, 52), (11, 95)):
                    c.circle(_wb_rgba(col, a_val), _wb_p(tip.x, tip.y), _wb_s(rad))
                for wid, scol in ((9, col), (4, WB_WHITE)):
                    c.line(scol, _wb_p(shaft0.x, shaft0.y), _wb_p(tip.x, tip.y), _wb_s(wid))
                    c.circle(scol, _wb_p(shaft0.x, shaft0.y), _wb_s(wid * 0.5))
                    c.circle(scol, _wb_p(tip.x, tip.y), _wb_s(wid * 0.5))

        def _draw_lanes(self, rv, c, now, st, at):
            song = self.song
            judge = self.judge
            speed = (WB_LIMIT - WB_TARGET) / float(self.travel)

            self._draw_panel(c, 65, 449, 1150, 164, (14, 20, 33, 232), WB_LINE)
            for lane, y in enumerate(WB_TRACKS):
                col = WB_COLORS[lane]
                bg = (40, 54, 71) if self.pressed[lane] else (21, 32, 49)
                self._draw_panel(c, 77, y - 32, 130, 64, bg, col if self.pressed[lane] else WB_LINE)
                self._blit_text(rv, "左手" if lane == 0 else "右手", 154, y, 17, col, "bold", "center", st, at)
                if lane == 0:
                    self._draw_panel(c, 90, y - 13, 27, 27, WB_DARK, col)
                    self._blit_text(rv, "F", 104, y, 20, col, "num", "center", st, at)
                else:
                    self._draw_panel(c, 93, y - 12, 20, 24, WB_DARK, col)
                    c.line(col, _wb_p(94, y - 2), _wb_p(112, y - 2), _wb_s(2))
                    c.line(col, _wb_p(103, y - 11), _wb_p(103, y - 2), _wb_s(2))
                    c.rect(col, _wb_r(95, y - 10, 7, 7))
                c.line(WB_LINE, _wb_p(215, y), _wb_p(WB_LIMIT, y), _wb_s(2))
                c.line((25, 34, 51), _wb_p(WB_TARGET - 27, y + 30), _wb_p(WB_LIMIT, y + 30), 1)

            beat = song.beat
            pulse = max(0.0, 1.0 - ((now - song.offset) % beat) / 155.0)
            first_b = int(math.floor((now - song.offset) / beat))
            for b in range(first_b, first_b + int(self.travel / beat) + 2):
                bx = WB_TARGET + (song.offset + b * beat - now) * speed
                if WB_TARGET < bx < WB_LIMIT:
                    major = (b % 4 == 0)
                    c.line(
                        (50, 62, 82) if major else (29, 39, 57),
                        _wb_p(bx, 465),
                        _wb_p(bx, 597),
                        _wb_s(2 if major else 1),
                    )
                    for y in WB_TRACKS:
                        c.circle(WB_DIM if major else (51, 61, 82), _wb_p(bx, y), _wb_s(3 if major else 2))

            c.line(WB_TEXT, _wb_p(WB_TARGET, 451), _wb_p(WB_TARGET, 610), _wb_s(2))
            for lane, y in enumerate(WB_TRACKS):
                col = WB_COLORS[lane]
                if pulse > 0.05 or self.pressed[lane]:
                    rad = 44 if self.pressed[lane] else 32
                    c.circle(_wb_rgba(col, 65 if self.pressed[lane] else int(45 * pulse)), _wb_p(WB_TARGET, y), _wb_s(rad))
                c.circle(WB_DARK, _wb_p(WB_TARGET, y), _wb_s(28))
                c.circle(col if self.pressed[lane] else WB_WHITE, _wb_p(WB_TARGET, y), _wb_s(29), _wb_s(3))
                c.circle(col, _wb_p(WB_TARGET, y), _wb_s(19 + pulse * 4), _wb_s(2))

            visible = judge.notes[judge.expired : bisect_right(judge.times, now + self.travel + 80)]
            active = [note for note, _ in judge.holds.values()]
            upcoming = [n for n in visible if n not in active]
            for n in reversed(active + upcoming):
                if n in judge.done:
                    continue
                nx = WB_TARGET if n in active else max(220.0, WB_TARGET + (n.time - now) * speed)
                if nx > WB_LIMIT + 10:
                    continue
                if n.kind == "both":
                    c.line(WB_LILAC, _wb_p(nx, WB_TRACKS[0]), _wb_p(nx, WB_TRACKS[1]), _wb_s(5))
                for lane in n.lanes:
                    y = WB_TRACKS[lane]
                    col = WB_COLORS[lane]
                    if n.duration:
                        tail = min(WB_LIMIT, WB_TARGET + (n.end - now) * speed)
                        if tail > nx:
                            c.line(col, _wb_p(nx, y), _wb_p(tail, y), _wb_s(17))
                            c.line(WB_DARK, _wb_p(nx, y), _wb_p(tail, y), _wb_s(9))
                            c.circle(col, _wb_p(tail, y), _wb_s(10))
                            c.circle(WB_DARK, _wb_p(tail, y), _wb_s(5))
                    if n in judge.pending and judge.pending[n][0] == lane:
                        c.circle(_wb_rgba(WB_WHITE, 90), _wb_p(nx, y), _wb_s(34))
                    self._draw_note_head(c, n, lane, nx, y)

            for hit in reversed(judge.hits):
                age = (now - hit.time) / 330.0
                if age > 1.0:
                    break
                if age < 0.0 or hit.grade == "MISS":
                    continue
                fade = 1.0 - age
                for lane in hit.note.lanes:
                    y = WB_TRACKS[lane]
                    col = _wb_rgba(WB_COLORS[lane], int(235 * fade))
                    c.circle(col, _wb_p(WB_TARGET, y), _wb_s(33 + age * 22), _wb_s(2))
                    for i in range(9):
                        ang = math.radians(i * 40.0 + hit.note.time)
                        ux, uy = math.cos(ang), math.sin(ang)
                        r0 = 32.0 + age * 47.0
                        r1 = r0 + 9.0 * fade
                        c.line(col, _wb_p(WB_TARGET + ux * r0, y + uy * r0), _wb_p(WB_TARGET + ux * r1, y + uy * r1), _wb_s(2))

        def _draw_cue(self, rv, c, now, st, at):
            judge = self.judge
            upcoming = judge.notes[judge.expired : bisect_right(judge.times, now + min(1150, self.travel))]
            for note in upcoming:
                if note in judge.done or note.time < now:
                    continue
                if not (note.direction or note.duration or note.kind == "both"):
                    continue
                if note.direction:
                    word = {"up": "上", "down": "下", "left": "左", "right": "右"}[note.direction]
                    label = "鼠标向%s划动" % word
                    col = WB_GOLD
                elif note.duration:
                    label = "按住 F 键" if note.kind == "left" else "按住鼠标左键"
                    col = WB_COLORS[note.lanes[0]]
                else:
                    label = "F + 鼠标左键"
                    col = WB_LILAC
                self._draw_note_head(c, note, note.lanes[0], 1031, 342, True)
                self._blit_text(rv, label, 1031, 388, 18, col, "bold", "center", st, at)
                break

        def render(self, width, height, st, at):
            rv = renpy.Render(1920, 1080)
            c = rv.canvas()

            raw_pos = self._now_ms()
            now = raw_pos - self.delay

            if not self.paused and not self.resume_at and not self.finished:
                self.judge.advance(now)
                if raw_pos >= self.song.length + max(250, self.delay + 160):
                    self._finish_game()

            self._draw_dancer(c, now, self.song.beat)
            if self.chart.level <= 5:
                self._draw_cue(rv, c, now, st, at)
            self._draw_lanes(rv, c, now, st, at)

            # Top-left song & skill header
            self._blit_text(rv, self.song.title, 58, 52, 26, WB_WHITE, "bold", "midleft", st, at)
            sub = "%s   LV.%d   /   %g BPM" % (self.chart.name, self.chart.level, self.song.bpm)
            if self.skill_name:
                sub = "研习「%s」 · %s" % (self.skill_name, sub)
            self._blit_text(rv, sub, 59, 90, 19, WB_MUTED, "cn", "midleft", st, at)

            # Top-right score, accuracy & pause badge
            self._blit_text(rv, "%07d" % self.judge.score, 1135, 51, 44, WB_WHITE, "hero", "midright", st, at)
            self._blit_text(rv, "%.2f%%" % self.judge.accuracy, 1135, 92, 25, WB_MINT, "italic", "midright", st, at)
            self._draw_panel(c, 1164, 39, 47, 47, WB_SURFACE, WB_LINE)
            c.rect(WB_WHITE, _wb_r(1180, 53, 5, 19))
            c.rect(WB_WHITE, _wb_r(1190, 53, 5, 19))
            self._blit_text(rv, "ESC", 1187, 100, 16, WB_MUTED, "num", "center", st, at)

            # Center combo / ready
            if self.judge.combo:
                self._blit_text(rv, str(self.judge.combo), 640, 82, 72, WB_WHITE, "hero", "center", st, at)
                self._blit_text(rv, "C O M B O", 640, 136, 18, WB_MINT, "num", "center", st, at)
            elif self.chart.notes and now < self.chart.notes[0].time:
                self._blit_text(rv, "READY", 640, 104, 50, WB_WHITE, "hero", "center", st, at)

            # Latest judgment & hold badge
            if self.judge.hits and 0 <= now - self.judge.hits[-1].time < 640:
                hit = self.judge.hits[-1]
                self._blit_text(rv, hit.grade, WB_TARGET, 370, 42, WB_GRADES[hit.grade], "hero", "center", st, at)
                if hit.grade not in ("MISS", "PERFECT") and not self.judge.holds:
                    tag = ("FAST  %.0f ms" if hit.delta < 0 else "SLOW  %.0f ms") % abs(hit.delta)
                    self._blit_text(rv, tag, WB_TARGET, 408, 20, WB_TEXT, "num", "center", st, at)
            if self.judge.holds:
                self._blit_text(rv, "HOLD", WB_TARGET, 416, 23, WB_GOLD, "italic", "center", st, at)

            # Bottom progress bar
            self._blit_text(rv, wota_beat_clock(now), 68, 662, 21, WB_TEXT, "num", "midleft", st, at)
            self._blit_text(rv, wota_beat_clock(self.song.length), 1212, 662, 21, WB_MUTED, "num", "midright", st, at)
            self._draw_panel(c, 128, 660, 1024, 4, WB_LINE)
            prog = max(0.0, min(1.0, now / float(max(1, self.song.length))))
            if prog > 0.0:
                self._draw_panel(c, 128, 660, max(2, 1024 * prog), 4, WB_MINT)
            c.circle(WB_MINT, _wb_p(128 + 1024 * prog, 662), _wb_s(5))

            # Resume countdown overlay
            if self.resume_at:
                rem = max(0.0, self.resume_at - time.perf_counter())
                self._draw_panel(c, 436, 193, 408, 125, (9, 13, 23, 235), WB_LINE)
                self._blit_text(rv, "%.1f" % rem, 640, 240, 52, WB_MINT, "hero", "center", st, at)
                self._blit_text(rv, "准备继续演出…", 640, 288, 19, WB_TEXT, "cn", "center", st, at)

            if not self.paused and not self.finished:
                renpy.redraw(self, 0.0)
            return rv

        def event(self, ev, x, y, st):
            if self.paused or self.finished:
                return None

            if ev.type == pg.KEYDOWN:
                if ev.key == pg.K_ESCAPE:
                    self.pause_game()
                    raise renpy.IgnoreEvent()
                if ev.key == pg.K_r:
                    self.retry_game()
                    raise renpy.IgnoreEvent()

            if self.resume_at:
                if ev.type in (pg.KEYDOWN, pg.MOUSEBUTTONDOWN):
                    raise renpy.IgnoreEvent()
                return None

            pos = self._now_ms() - self.delay
            direction = ""
            lane = None
            down = False

            if ev.type in (pg.KEYDOWN, pg.KEYUP) and ev.key == pg.K_f:
                lane, down = 0, (ev.type == pg.KEYDOWN)
            elif ev.type == pg.MOUSEBUTTONDOWN and ev.button == 1:
                lx, ly = x / WB_SCALE, y / WB_SCALE
                if 1156 <= lx <= 1220 and 32 <= ly <= 108:
                    self.pause_game()
                    raise renpy.IgnoreEvent()
                lane, down = 1, True
            elif ev.type == pg.MOUSEBUTTONUP and ev.button == 1:
                lane, down = 1, False
            elif ev.type == pg.MOUSEMOTION:
                lx, ly = x / WB_SCALE, y / WB_SCALE
                if self.last_mouse is not None:
                    dx = lx - self.last_mouse[0]
                    dy = ly - self.last_mouse[1]
                    direction = self.stroke.move(pos, dx, dy, self.swing)
                self.last_mouse = (lx, ly)
                if not direction:
                    return None
                lane, down = 1, True
            else:
                return None

            if not direction:
                if down == self.pressed[lane]:
                    raise renpy.IgnoreEvent()
                self.pressed[lane] = down

            if down:
                note = self.judge.press(lane, pos, direction)
                if note and note not in self.judge.pending:
                    self.dance.move(note, pos, self.song.beat)
                    self._play_hit(note.kind)
            else:
                if lane in self.judge.holds:
                    self.dance.release(lane, pos)
                    self.judge.release(lane, pos)

            raise renpy.IgnoreEvent()

    def wota_beat_begin_play(song, chart, skill_name):
        wota_beat_stop_audio()
        def _on_done(res):
            renpy.set_screen_variable("wb_result", res, screen="wota_beat")
            renpy.set_screen_variable("wb_phase", "results", screen="wota_beat")
        disp = WotaBeatDisplayable(song, chart, skill_name=skill_name, on_finish=_on_done)
        renpy.set_screen_variable("wb_game", disp, screen="wota_beat")
        renpy.set_screen_variable("wb_phase", "play", screen="wota_beat")


screen wota_beat(skill_name="", skill_diff=1, allow_skip=True):

    modal True
    zorder 150

    default wb_songs = wota_beat_load_songs()
    default wb_song_idx = 0
    default wb_diff_idx = wota_beat_default_diff(wb_songs[0], skill_diff) if wb_songs else 0
    default wb_phase = "select"
    default wb_show_settings = False
    default wb_game = None
    default wb_result = None

    $ wb_cur_song = wb_songs[wb_song_idx] if wb_songs else None
    $ wb_cur_chart = wb_cur_song.charts[wb_diff_idx] if wb_cur_song else None

    if wb_phase == "play" and wb_game is not None:
        add Transform(wb_cur_song.bg, xysize=(1920, 1080), fit="cover")
        add Solid("#06081096")
        add wb_game

        if wb_game.paused:
            add Solid("#02050dcc")
            frame:
                style "wb_modal"
                xsize 620
                align (0.5, 0.5)
                vbox:
                    spacing 22
                    xfill True
                    text "暂停演出" style "wb_modal_title" xalign 0.5
                    textbutton "继续演出 (ESC)" style "wb_btn_primary" xfill True action Function(wb_game.resume_game)
                    textbutton "重新开始 (R)" style "wb_btn" xfill True action Function(wb_game.retry_game)
                    textbutton "返回选曲" style "wb_btn" xfill True action [
                        Function(wota_beat_stop_audio),
                        SetScreenVariable("wb_game", None),
                        SetScreenVariable("wb_phase", "select"),
                    ]
                    if allow_skip:
                        textbutton "跳过本次跟拍" style "wb_btn_quiet" xfill True action [
                            Function(wota_beat_stop_audio),
                            Return("skip"),
                        ]
            key "K_ESCAPE" action Function(wb_game.resume_game)
            key "K_RETURN" action Function(wb_game.resume_game)
            key "K_r" action Function(wb_game.retry_game)

    elif wb_phase == "results" and wb_result is not None:
        add Transform("assets/wota_beat/stage.png", xysize=(1920, 1080), fit="cover")
        add Solid("#060810cc")

        vbox:
            xpos 96
            ypos 64
            spacing 6
            hbox:
                spacing 14
                text "WOTA" style "wb_brand_w"
                text "BEAT" style "wb_brand_m"
                text "  |  演出成绩" style "wb_brand_sub"

        frame:
            background Solid("#101624e8")
            padding (56, 48)
            xsize 1680
            ysize 780
            align (0.5, 0.56)

            hbox:
                spacing 80
                xfill True
                yfill True

                vbox:
                    xsize 720
                    spacing 18
                    if skill_name:
                        text "研习招式：「[skill_name]」" style "wb_tag_mint"
                    text wb_result["song_title"] style "wb_res_title"
                    text ("%s   /   %s  LV.%d" % (wb_result["song_artist"], wb_result["chart_name"], wb_result["chart_level"])) style "wb_res_sub"

                    null height 28
                    hbox:
                        spacing 48
                        yalign 0.5
                        text wb_result["rank"] style "wb_res_rank"
                        vbox:
                            spacing 6
                            yalign 0.5
                            text "SCORE" style "wb_label_num"
                            text ("%07d" % wb_result["score"]) style "wb_res_score"
                            if wb_result["best_combo"] == wb_result["total_notes"] and wb_result["total_notes"] > 0:
                                text ("ALL PERFECT" if wb_result["accuracy"] == 100.0 else "FULL COMBO") style "wb_res_badge"
                            elif wb_result["new_record"]:
                                text "NEW RECORD" style "wb_res_badge"

                vbox:
                    xfill True
                    spacing 18
                    for _g_label, _g_key, _g_col in (
                        ("PERFECT", "perfect", "#42f4cd"),
                        ("GREAT", "great", "#b499ff"),
                        ("GOOD", "good", "#ffca64"),
                        ("MISS", "miss", "#ff669b"),
                    ):
                        hbox:
                            xfill True
                            text _g_label style "wb_grade_name" color _g_col
                            text str(wb_result[_g_key]) style "wb_grade_val" xalign 1.0
                        add Solid("#2a3347") xysize (760, 2)

                    null height 18
                    hbox:
                        spacing 90
                        vbox:
                            spacing 4
                            text "准确率" style "wb_muted"
                            text ("%.2f%%" % wb_result["accuracy"]) style "wb_res_stat"
                        vbox:
                            spacing 4
                            text "最大连击" style "wb_muted"
                            text ("%d / %d" % (wb_result["best_combo"], wb_result["total_notes"])) style "wb_res_stat"

                    null height 26
                    hbox:
                        spacing 24
                        textbutton "重新演出 (R)" style "wb_btn" xsize 280 action Function(wota_beat_begin_play, wb_cur_song, wb_cur_chart, skill_name)
                        textbutton "完成结算 (Enter)" style "wb_btn_primary" xsize 340 action Return(wb_result)

        key "K_RETURN" action Return(wb_result)
        key "K_SPACE" action Return(wb_result)
        key "K_r" action Function(wota_beat_begin_play, wb_cur_song, wb_cur_chart, skill_name)

    else:
        # 选曲与准备界面
        add Transform("assets/wota_beat/stage.png", xysize=(1920, 1080), fit="cover")
        add Solid("#060810b8")

        # 顶栏
        hbox:
            xpos 78
            ypos 48
            spacing 16
            yalign 0.5
            text "WOTA" style "wb_brand_w"
            text "BEAT" style "wb_brand_m"
            text "  |  鼠标挥棒练技" style "wb_brand_sub"
            if skill_name:
                text "  ·  正在研习「[skill_name]」" style "wb_tag_mint" yalign 0.55

        hbox:
            xpos 1842
            xanchor 1.0
            ypos 52
            spacing 16
            textbutton "演出设置" style "wb_btn_quiet" action SetScreenVariable("wb_show_settings", True)
            if allow_skip:
                textbutton "跳过本次跟拍" style "wb_btn_quiet" action [
                    Function(wota_beat_stop_audio),
                    Return("skip"),
                ]

        add Solid("#2a3347") xpos 74 ypos 132 xysize (1772, 2)

        if not wb_songs:
            vbox:
                align (0.5, 0.5)
                spacing 20
                text "未找到曲包资源（assets/wota_beat/charts/index.json）" style "wb_modal_title" xalign 0.5
                textbutton "返回" style "wb_btn_primary" xalign 0.5 action Return("skip")
        else:
            # 左侧：曲目封面 + 玩法说明
            vbox:
                xpos 92
                ypos 176
                spacing 24
                xsize 660

                frame:
                    background Solid("#151c2bcc")
                    padding (18, 18)
                    hbox:
                        spacing 24
                        add Transform(wb_cur_song.cover, xysize=(260, 260), fit="cover")
                        vbox:
                            spacing 10
                            yalign 0.5
                            text wb_cur_song.title style "wb_song_hero"
                            text wb_cur_song.artist style "wb_muted"
                            text ("%g BPM   ·   %s" % (wb_cur_song.bpm, wota_beat_clock(wb_cur_song.length))) style "wb_label_num"
                            null height 10
                            textbutton "试听 / 停止 (Space)" style "wb_btn" action Function(wota_beat_toggle_preview, wb_cur_song)

                frame:
                    background Solid("#101624dd")
                    padding (26, 22)
                    xfill True
                    vbox:
                        spacing 11
                        text "挥棒操作说明" style "wb_section_title"
                        text "• 【F 键】 左手出击　　【鼠标左键】 右手出击" style "wb_guide_line"
                        text "• 【F + 左键】 紫色连线：双手同时按下画大圈" style "wb_guide_line"
                        text "• 【长按对应键】 长条音符：持续按住转小圈至尾端" style "wb_guide_line"
                        text "• 【鼠标快划】 金色菱形箭头：沿方向快速甩动，无需按键" style "wb_guide_line"
                        text "• 演出中按 Esc 暂停，按 R 快速重试" style "wb_muted"

            # 右侧：曲目列表 + 难度选择 + 开始按钮
            vbox:
                xpos 810
                ypos 176
                spacing 24
                xsize 1020

                text "选择曲目" style "wb_section_title"

                vbox:
                    spacing 14
                    for idx, s_item in enumerate(wb_songs):
                        $ _sel = (idx == wb_song_idx)
                        button:
                            style ("wb_song_card_sel" if _sel else "wb_song_card")
                            xfill True
                            action [
                                Function(wota_beat_stop_audio),
                                SetScreenVariable("wb_song_idx", idx),
                                SetScreenVariable("wb_diff_idx", wota_beat_default_diff(s_item, skill_diff)),
                            ]
                            hbox:
                                xfill True
                                yalign 0.5
                                spacing 20
                                add Transform(s_item.cover, xysize=(78, 78), fit="cover")
                                vbox:
                                    spacing 4
                                    yalign 0.5
                                    text s_item.title style "wb_song_title"
                                    text s_item.artist style "wb_muted"
                                vbox:
                                    spacing 4
                                    xalign 1.0
                                    yalign 0.5
                                    text ("%g BPM" % s_item.bpm) style "wb_bpm_tag" xalign 1.0
                                    text wota_beat_clock(s_item.length) style "wb_muted" xalign 1.0

                hbox:
                    xfill True
                    text "选择难度" style "wb_section_title"
                    text ("%d NOTES" % len(wb_cur_chart.notes)) style "wb_label_num" xalign 1.0 yalign 0.5

                hbox:
                    spacing 18
                    xfill True
                    for d_idx, ch in enumerate(wb_cur_song.charts):
                        $ _hot = (d_idx == wb_diff_idx)
                        $ _dcol = ("#42f4cd", "#ff669b", "#b499ff")[d_idx % 3]
                        button:
                            style ("wb_diff_sel" if _hot else "wb_diff")
                            xsize 328
                            ysize 92
                            action SetScreenVariable("wb_diff_idx", d_idx)
                            hbox:
                                xfill True
                                yalign 0.5
                                text ch.name style "wb_diff_name" color _dcol
                                text ("LV.%02d" % ch.level) style "wb_diff_lv" xalign 1.0

                $ _rkey = wota_beat_record_key(wb_cur_song, wb_cur_chart)
                $ _best = (persistent.wota_beat_records or {}).get(_rkey)
                hbox:
                    xfill True
                    text "最佳成绩" style "wb_muted" yalign 0.5
                    text (("%07d" % _best) if _best is not None else "—") style "wb_best_score" xalign 1.0

                $ _start_action = Function(wota_beat_begin_play, wb_cur_song, wb_cur_chart, skill_name)

                textbutton "▶  开始演出  (Enter)" style "wb_btn_primary" xfill True ysize 88 action _start_action

            if not wb_show_settings:
                key "K_SPACE" action Function(wota_beat_toggle_preview, wb_cur_song)
                key "K_RETURN" action _start_action
                key "K_UP" action [
                    Function(wota_beat_stop_audio),
                    SetScreenVariable("wb_song_idx", (wb_song_idx - 1) % len(wb_songs)),
                    SetScreenVariable("wb_diff_idx", wota_beat_default_diff(wb_songs[(wb_song_idx - 1) % len(wb_songs)], skill_diff)),
                ]
                key "K_DOWN" action [
                    Function(wota_beat_stop_audio),
                    SetScreenVariable("wb_song_idx", (wb_song_idx + 1) % len(wb_songs)),
                    SetScreenVariable("wb_diff_idx", wota_beat_default_diff(wb_songs[(wb_song_idx + 1) % len(wb_songs)], skill_diff)),
                ]
                key "K_LEFT" action SetScreenVariable("wb_diff_idx", (wb_diff_idx - 1) % len(wb_cur_song.charts))
                key "K_RIGHT" action SetScreenVariable("wb_diff_idx", (wb_diff_idx + 1) % len(wb_cur_song.charts))

        if wb_show_settings:
            add Solid("#02050dcc")
            frame:
                style "wb_modal"
                xsize 860
                align (0.5, 0.5)
                vbox:
                    spacing 24
                    xfill True
                    hbox:
                        xfill True
                        text "演出设置" style "wb_modal_title"
                        textbutton "关闭" style "wb_btn_quiet" xalign 1.0 action SetScreenVariable("wb_show_settings", False)

                    for _s_key, _s_label, _s_def, _s_lo, _s_hi, _s_step, _s_unit in WOTA_SETTINGS:
                        $ _s_val = getattr(persistent, _s_key)
                        hbox:
                            xfill True
                            yalign 0.5
                            spacing 16
                            text _s_label style "wb_guide_line" xsize 220 yalign 0.5
                            textbutton "－" style "wb_btn" xsize 64 action SetField(persistent, _s_key, max(_s_lo, _s_val - _s_step))
                            text ("%d%s" % (_s_val, _s_unit)) style "wb_label_num" xsize 160 text_align 0.5 yalign 0.5
                            textbutton "＋" style "wb_btn" xsize 64 action SetField(persistent, _s_key, min(_s_hi, _s_val + _s_step))

                    text "经常显示 SLOW 时调大判定偏移，FAST 时调小；挥棒距离越短，鼠标越灵敏。" style "wb_muted"
                    hbox:
                        xalign 1.0
                        spacing 16
                        textbutton "恢复默认" style "wb_btn" action Function(wota_beat_reset_settings)
                        textbutton "完成" style "wb_btn_primary" action SetScreenVariable("wb_show_settings", False)
            key "K_ESCAPE" action SetScreenVariable("wb_show_settings", False)


label mg_demo:
    call screen wota_beat(skill_name="自由练习", skill_diff=2, allow_skip=True)
    return


## --------- Style ---------

style wb_brand_w is default:
    font "assets/fonts/BarlowCondensed-ExtraBoldItalic.ttf"
    size 54
    color "#f2f6ff"

style wb_brand_m is default:
    font "assets/fonts/BarlowCondensed-ExtraBoldItalic.ttf"
    size 54
    color "#42f4cd"

style wb_brand_sub is default:
    size 26
    color "#c1cbdd"
    yalign 0.55

style wb_tag_mint is default:
    size 24
    color "#42f4cd"

style wb_section_title is default:
    size 26
    color "#f2f6ff"

style wb_song_hero is default:
    size 34
    color "#f2f6ff"

style wb_song_title is default:
    size 28
    color "#f2f6ff"

style wb_muted is default:
    size 21
    color "#8f9bb7"

style wb_label_num is default:
    font "assets/fonts/BarlowCondensed-SemiBold.ttf"
    size 28
    color "#c1cbdd"

style wb_bpm_tag is default:
    font "assets/fonts/BarlowCondensed-SemiBold.ttf"
    size 28
    color "#42f4cd"

style wb_guide_line is default:
    size 21
    color "#d6e2f2"

style wb_song_card is button:
    background Solid("#151c2bdd")
    hover_background Solid("#222b40ee")
    padding (20, 14)

style wb_song_card_sel is button:
    background Solid("#122b30ee")
    hover_background Solid("#18383fee")
    padding (20, 14)

style wb_diff is button:
    background Solid("#151c2bdd")
    hover_background Solid("#222b40ee")
    padding (26, 16)

style wb_diff_sel is button:
    background Solid("#1b3440ee")
    hover_background Solid("#224250ee")
    padding (26, 16)

style wb_diff_name is default:
    font "assets/fonts/BarlowCondensed-BoldItalic.ttf"
    size 38

style wb_diff_lv is default:
    font "assets/fonts/BarlowCondensed-SemiBold.ttf"
    size 28
    color "#f2f6ff"

style wb_best_score is default:
    font "assets/fonts/BarlowCondensed-SemiBold.ttf"
    size 36
    color "#f2f6ff"

style wb_btn is button:
    background Solid("#1c263aee")
    hover_background Solid("#2b3954ff")
    padding (26, 14)

style wb_btn_text is button_text:
    size 24
    color "#e8f0ff"
    xalign 0.5
    yalign 0.5

style wb_btn_primary is button:
    background Solid("#42f4cd")
    hover_background Solid("#81ffe2")
    padding (28, 16)

style wb_btn_primary_text is button_text:
    size 28
    color "#090d17"
    xalign 0.5
    yalign 0.5

style wb_btn_quiet is button:
    background Solid("#151c2bcc")
    hover_background Solid("#253149ee")
    padding (22, 12)

style wb_btn_quiet_text is button_text:
    size 22
    color "#c1cbdd"
    hover_color "#ffffff"
    xalign 0.5
    yalign 0.5

style wb_modal is frame:
    background Solid("#101624f5")
    padding (44, 38)

style wb_modal_title is default:
    size 34
    color "#f2f6ff"

style wb_res_title is default:
    size 46
    color "#f2f6ff"

style wb_res_sub is default:
    size 24
    color "#8f9bb7"

style wb_res_rank is default:
    font "assets/fonts/BarlowCondensed-ExtraBoldItalic.ttf"
    size 240
    color "#42f4cd"

style wb_res_score is default:
    font "assets/fonts/BarlowCondensed-ExtraBoldItalic.ttf"
    size 82
    color "#f2f6ff"

style wb_res_badge is default:
    font "assets/fonts/BarlowCondensed-BoldItalic.ttf"
    size 36
    color "#ffca64"

style wb_grade_name is default:
    font "assets/fonts/BarlowCondensed-BoldItalic.ttf"
    size 38

style wb_grade_val is default:
    font "assets/fonts/BarlowCondensed-SemiBold.ttf"
    size 40
    color "#f2f6ff"

style wb_res_stat is default:
    font "assets/fonts/BarlowCondensed-BoldItalic.ttf"
    size 48
    color "#f2f6ff"
