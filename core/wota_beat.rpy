## WOTA BEAT · 鼠标挥棒节奏小游戏核心逻辑（纯 Python，无外部依赖）
## 移植自 WOTA-Beat-Mouse：保留原版判定窗口、长按/双押/挥棒规则与双臂编舞插值。

default persistent.wota_beat_delay = 0
default persistent.wota_beat_travel = 1700
default persistent.wota_beat_swing = 34
default persistent.wota_beat_records = {}

init -1 python:
    import json
    import math
    from bisect import bisect_left, bisect_right
    from collections import deque

    renpy.music.register_channel(
        "wota_beat_bgm", mixer="music", loop=False, stop_on_mute=False, tight=True
    )
    renpy.music.register_channel(
        "wota_beat_sfx", mixer="sfx", loop=False, stop_on_mute=True
    )

    WOTA_WINDOW = 145
    WOTA_PAIR = 88
    WOTA_RELEASE = 90
    WOTA_WEIGHTS = {"PERFECT": 100, "GREAT": 82, "GOOD": 53, "MISS": 0}
    WOTA_DIRECTIONS = ("up", "right", "down", "left")

    WOTA_SETTINGS = [
        ("wota_beat_delay", "判定偏移", 0, -250, 250, 5, " ms"),
        ("wota_beat_travel", "音符通过时间", 1700, 900, 2700, 100, " ms"),
        ("wota_beat_swing", "挥棒所需距离", 34, 12, 100, 4, " px"),
    ]

    _WOTA_SONGS_CACHE = None

    class WotaVec2(python_object):
        __slots__ = ("x", "y")

        def __init__(self, x=0.0, y=0.0):
            self.x = float(x)
            self.y = float(y)

        def __add__(self, other):
            return WotaVec2(self.x + other.x, self.y + other.y)

        def __sub__(self, other):
            return WotaVec2(self.x - other.x, self.y - other.y)

        def __mul__(self, scalar):
            return WotaVec2(self.x * scalar, self.y * scalar)

        def __rmul__(self, scalar):
            return WotaVec2(self.x * scalar, self.y * scalar)

        def length(self):
            return math.hypot(self.x, self.y)

        def normalize(self):
            d = math.hypot(self.x, self.y)
            if d <= 1e-6:
                return WotaVec2(1.0, 0.0)
            return WotaVec2(self.x / d, self.y / d)

        def rotate(self, degrees):
            rad = math.radians(degrees)
            c, s = math.cos(rad), math.sin(rad)
            return WotaVec2(self.x * c - self.y * s, self.x * s + self.y * c)

        def tup(self):
            return (self.x, self.y)

    class WotaNote(python_object):
        __slots__ = ("time", "kind", "duration", "direction")

        def __init__(self, time, kind, duration=0, direction=""):
            self.time = int(time)
            self.kind = str(kind)
            self.duration = int(duration or 0)
            self.direction = str(direction or "")

        @property
        def end(self):
            return self.time + self.duration

        @property
        def lanes(self):
            if self.kind == "both":
                return (0, 1)
            return (0,) if self.kind == "left" else (1,)

    class WotaChart(object):
        def __init__(self, name, level, notes):
            self.name = str(name)
            self.level = int(level)
            self.notes = list(notes)

    class WotaSong(object):
        def __init__(self, meta, charts):
            self.id = meta["id"]
            self.title = meta["title"]
            self.artist = meta["artist"]
            self.bpm = float(meta["bpm"])
            self.offset = int(meta.get("offset", 0))
            self.preview = int(meta.get("preview", 0))
            self.length = int(meta.get("length", 0))
            self.audio = meta["audio"]
            self.bg = meta.get("bg", "assets/wota_beat/stage.png")
            self.cover = meta.get("cover", "assets/wota_beat/stage.png")
            self.charts = charts

        @property
        def beat(self):
            return 60000.0 / self.bpm

    class WotaHit(python_object):
        __slots__ = ("note", "grade", "time", "delta")

        def __init__(self, note, grade, time, delta):
            self.note = note
            self.grade = grade
            self.time = float(time)
            self.delta = float(delta)

    class WotaJudge(python_object):
        def __init__(self, notes):
            self.notes = list(notes)
            self.times = [n.time for n in self.notes]
            self.done = set()
            self.holds = {}
            self.pending = {}
            self.hits = []
            self.counts = dict.fromkeys(WOTA_WEIGHTS, 0)
            self.points = 0
            self.combo = 0
            self.best = 0
            self.expired = 0

        @property
        def accuracy(self):
            return self.points / float(len(self.done)) if self.done else 100.0

        @property
        def score(self):
            return int(round(self.points * 10000.0 / max(1, len(self.notes))))

        def lowercase_counts(self):
            return {
                "perfect": self.counts["PERFECT"],
                "great": self.counts["GREAT"],
                "good": self.counts["GOOD"],
                "miss": self.counts["MISS"],
            }

        def _finish(self, note, now, delta, miss=False):
            if miss:
                grade = "MISS"
            elif abs(delta) <= 50:
                grade = "PERFECT"
            elif abs(delta) <= 98:
                grade = "GREAT"
            else:
                grade = "GOOD"
            self.combo = self.combo + 1 if not miss else 0
            self.best = max(self.combo, self.best)
            self.points += WOTA_WEIGHTS[grade]
            self.counts[grade] += 1
            self.done.add(note)
            self.pending.pop(note, None)
            self.hits.append(WotaHit(note, grade, now, delta))

        def advance(self, now):
            for lane, (note, delta) in list(self.holds.items()):
                if now >= note.end:
                    del self.holds[lane]
                    self._finish(note, now, delta)
            while self.expired < len(self.notes) and self.times[self.expired] < now - WOTA_WINDOW:
                note = self.notes[self.expired]
                active = self.holds.get(note.lanes[0])
                if note not in self.done and not (active and active[0] is note):
                    self._finish(note, now, WOTA_WINDOW, miss=True)
                self.expired += 1

        def release(self, lane, now):
            if lane in self.holds:
                note, delta = self.holds.pop(lane)
                self._finish(note, now, delta, now < note.end - WOTA_RELEASE)

        def press(self, lane, now, direction=""):
            self.advance(now)
            if lane in self.holds:
                return None
            candidates = []
            lo = bisect_left(self.times, now - WOTA_WINDOW)
            hi = bisect_right(self.times, now + WOTA_WINDOW)
            for note in self.notes[lo:hi]:
                if note in self.done or lane not in note.lanes or note.direction != direction:
                    continue
                if note in self.pending:
                    first, stamp = self.pending[note]
                    if lane != first and abs(now - stamp) <= WOTA_PAIR:
                        delta = max(now - note.time, stamp - note.time, key=abs)
                        self._finish(note, now, delta)
                        return note
                candidates.append(note)
            if not candidates:
                return None
            note = min(candidates, key=lambda n: abs(now - n.time))
            if note.kind == "both":
                self.pending[note] = (lane, now)
            elif note.duration:
                self.holds[lane] = (note, now - note.time)
            else:
                self._finish(note, now, now - note.time)
            return note

    class WotaStroke(python_object):
        def __init__(self):
            self.path = deque()
            self.last = -1000.0

        def move(self, now, dx, dy, threshold):
            if now < self.last + 70.0:
                return ""
            self.path.append((now, dx, dy))
            while self.path and self.path[0][0] < now - 100.0:
                self.path.popleft()
            x = sum(p[1] for p in self.path)
            y = sum(p[2] for p in self.path)
            if max(abs(x), abs(y)) < threshold:
                return ""
            self.last = now
            self.path.clear()
            if abs(x) > abs(y):
                return "right" if x > 0 else "left"
            return "down" if y > 0 else "up"

    def _wota_smooth(t):
        t = min(1.0, max(0.0, t))
        return t * t * (3.0 - 2.0 * t)

    def _wota_snap(t):
        return 1.0 - (1.0 - min(1.0, max(0.0, t))) ** 3

    def _wota_turn(a, b, t):
        return a + ((b - a + 180.0) % 360.0 - 180.0) * t

    def _wota_axis(angle):
        rad = math.radians(angle)
        return WotaVec2(math.cos(rad), math.sin(rad))

    class WotaArm(python_object):
        __slots__ = ("upper", "fore", "reach")

        def __init__(self, upper, fore, reach=1.0):
            self.upper = float(upper)
            self.fore = float(fore)
            self.reach = float(reach)

        def blend(self, other, t):
            return WotaArm(
                _wota_turn(self.upper, other.upper, t),
                _wota_turn(self.fore, other.fore, t),
                self.reach + (other.reach - self.reach) * t,
            )

        def joints(self, shoulder, sign):
            u = _wota_axis(self.upper)
            f = _wota_axis(self.fore)
            u = WotaVec2(u.x * sign, u.y)
            f = WotaVec2(f.x * sign, f.y)
            elbow = shoulder + u * (46.0 * self.reach)
            wrist = elbow + f * 42.0
            tip = wrist + f * 39.0
            return elbow, wrist, tip

    class WotaBody(python_object):
        __slots__ = ("shift", "sink", "tilt")

        def __init__(self, shift=0.0, sink=0.0, tilt=0.0):
            self.shift = float(shift)
            self.sink = float(sink)
            self.tilt = float(tilt)

        def blend(self, other, t):
            return WotaBody(
                self.shift + (other.shift - self.shift) * t,
                self.sink + (other.sink - self.sink) * t,
                self.tilt + (other.tilt - self.tilt) * t,
            )

    class WotaMove(python_object):
        __slots__ = ("start", "initial", "target", "lock", "large", "small", "release")

        def __init__(self, start, initial, target, lock, large=0.0, small=0.0):
            self.start = float(start)
            self.initial = initial
            self.target = target
            self.lock = float(lock)
            self.large = float(large)
            self.small = float(small)
            self.release = None

        def active(self, elapsed):
            if not (self.large or self.small):
                return self.initial.blend(self.target, _wota_snap(elapsed / 70.0))
            duration = max(1.0, self.lock - self.start)
            lead = min(85.0, duration * 0.2)
            if elapsed < lead:
                return self.initial.blend(self.target, _wota_snap(elapsed / max(1.0, lead)))
            phase = (elapsed - lead) / max(1.0, duration - lead) * 360.0
            return WotaArm(
                self.target.upper + phase * self.large,
                self.target.fore + phase * (self.large + self.small),
                self.target.reach,
            )

        def sample(self, t, beat, guard):
            stop = self.lock if self.release is None else self.release
            recovery = min(370.0, max(160.0, beat * 0.73))
            if t >= stop + recovery:
                return guard
            arm = self.active(min(t, stop) - self.start)
            if t <= stop:
                return arm
            return arm.blend(guard, _wota_smooth((t - stop) / recovery))

    class WotaStep(python_object):
        __slots__ = ("start", "initial", "target", "end")

        def __init__(self, start, initial, target, end):
            self.start = float(start)
            self.initial = initial
            self.target = target
            self.end = float(end)

        def sample(self, t, beat):
            attack = max(1.0, min(115.0, beat * 0.3))
            weight = self.initial.blend(self.target, _wota_smooth((t - self.start) / attack))
            return weight.blend(WotaBody(), _wota_smooth((t - self.end) / max(1.0, min(440.0, beat))))

    class WotaPose(python_object):
        __slots__ = ("hip", "chest", "across", "arms")

        def __init__(self, hip, chest, across, arms):
            self.hip = hip
            self.chest = chest
            self.across = across
            self.arms = arms

    class WotaDance(python_object):
        def __init__(self, notes=(), offset=0):
            self.offset = float(offset)
            self.moves = [deque(maxlen=12), deque(maxlen=12)]
            self.steps = deque(maxlen=12)
            self.gaps = {}
            for n, after in zip(notes, notes[1:]):
                if n.kind == "both":
                    self.gaps[n] = after.time - n.time

        def _arm(self, side, t, beat, phase):
            move = next((m for m in reversed(self.moves[side]) if m.start <= t), None)
            wave = math.sin(phase + side * math.pi)
            guard = WotaArm(57.0 + 8.0 * wave, -56.0 + 10.0 * wave, 0.93)
            return move.sample(t, beat, guard) if move else guard

        def _weight(self, t, beat):
            step = next((s for s in reversed(self.steps) if s.start <= t), None)
            return step.sample(t, beat) if step else WotaBody()

        def pose(self, t, beat):
            phase = (t - self.offset) / beat * math.pi
            w = self._weight(t, beat)
            sway = 5.0 * math.sin(phase * 0.5)
            bounce = 3.0 * math.cos(phase * 2.0 - 0.55)
            hip = WotaVec2(sway + w.shift * 0.57, 67.0 + w.sink + bounce)
            across = _wota_axis(w.tilt + sway * 0.45)
            chest = hip + WotaVec2(across.y, -across.x) * 67.0
            arms = []
            for side, sign in enumerate((-1.0, 1.0)):
                shoulder = chest + across * (sign * 29.0)
                arm = self._arm(side, t, beat, phase)
                elbow, wrist, tip = arm.joints(shoulder, sign)
                arms.append((shoulder, elbow, wrist, tip))
            return WotaPose(hip, chest, across, tuple(arms))

        def release(self, lane, t):
            moves = self.moves[lane]
            if moves and moves[-1].small and moves[-1].start <= t < moves[-1].lock:
                moves[-1].release = t

        def move(self, note, at, beat):
            count = round((note.time - self.offset) / beat * 2.0) / 2.0
            phrase = int(count // 8)
            phase = (at - self.offset) / beat * math.pi
            sides = note.lanes
            if note.direction:
                left = self.moves[0][-1] if self.moves[0] else None
                if not left or (
                    at - left.start > 90.0
                    and not (left.small and left.release is None and at < left.lock)
                ):
                    sides = (0, 1)
            weight = WotaBody()
            for side in sides:
                sign = 2 * side - 1
                initial = self._arm(side, at, beat, phase)
                lock = at + max(115.0, min(310.0, beat * 0.52))
                large = 0.0
                small = 0.0
                if note.direction:
                    lock = at + max(145.0, min(400.0, beat * 0.77))
                    if note.direction == "up":
                        target, weight = WotaArm(-63, -76), WotaBody(0, -4)
                    elif note.direction == "down":
                        target, weight = WotaArm(52, 68), WotaBody(0, 13)
                    else:
                        aim = 1 if note.direction == "right" else -1
                        target = WotaArm(-26, -9) if sign == aim else WotaArm(144, 188, 0.74)
                        weight = WotaBody(aim * 23, 7, aim * 11)
                elif note.duration:
                    lock = note.end
                    small = max(1, round(note.duration / beat)) * (-1 if phrase % 2 else 1)
                    large = small / 2.0 if note.duration >= 1.8 * beat else 0.0
                    target = WotaArm(-23, -53, 0.72)
                    weight = WotaBody(sign * 12, 4, sign * 5)
                elif note.kind == "both":
                    gap = self.gaps.get(note, 2.0 * beat)
                    lock = at + max(290.0, min(950.0, 1.9 * beat, gap * 0.96))
                    large = 1.0 if phrase % 4 < 2 else -1.0
                    target = WotaArm(-40, -57)
                    if phrase % 2 == 0 and side == 0:
                        large *= -1.0
                        target = WotaArm(-140, -123)
                    weight = WotaBody(0, 7)
                else:
                    high = (count % 4 < 2) != bool(phrase % 2)
                    if self.moves[side] and at - self.moves[side][-1].start < 1.35 * beat:
                        high = math.sin(math.radians(self.moves[side][-1].target.fore)) > 0
                    target = WotaArm(-31, -50) if high else WotaArm(42, 22)
                    weight = WotaBody(sign * 20, -2 if high else 10, sign * (-6 if high else 10))
                self.moves[side].append(WotaMove(at, initial, target, lock, large, small))
            self.steps.append(WotaStep(at, self._weight(at, beat), weight, at + min(beat * 0.46, 230.0)))

    def wota_beat_rank(accuracy):
        for threshold, grade in ((97.0, "S"), (90.0, "A"), (80.0, "B"), (70.0, "C")):
            if accuracy >= threshold:
                return grade
        return "D"

    def wota_beat_clock(ms):
        value = max(0, int(round(ms)))
        seconds = value // 1000
        return "%02d:%02d" % (seconds // 60, seconds % 60)

    def wota_beat_record_key(song, chart):
        return "%s:%s" % (song.id, chart.name)

    def wota_beat_load_songs():
        global _WOTA_SONGS_CACHE
        if _WOTA_SONGS_CACHE is not None:
            return _WOTA_SONGS_CACHE
        songs = []
        try:
            with renpy.open_file("assets/wota_beat/charts/index.json", encoding="utf-8") as f:
                entries = json.load(f)
        except Exception:
            entries = []
        for meta in entries:
            try:
                with renpy.open_file(meta["chart"], encoding="utf-8") as cf:
                    raw = json.load(cf)
                charts = []
                for row in raw.get("charts", []):
                    notes = [
                        WotaNote(
                            item["time"],
                            item["kind"],
                            item.get("duration", 0),
                            item.get("direction", ""),
                        )
                        for item in row.get("notes", [])
                    ]
                    notes.sort(key=lambda n: n.time)
                    charts.append(WotaChart(row["name"], row["level"], notes))
                if charts:
                    songs.append(WotaSong(meta, charts))
            except Exception:
                continue
        _WOTA_SONGS_CACHE = songs
        return songs

    def wota_beat_default_diff(song, skill_diff):
        idx = max(0, int(skill_diff or 1) - 1)
        return min(idx, max(0, len(song.charts) - 1))

    def wota_beat_stop_audio():
        renpy.music.stop(channel="wota_beat_bgm", fadeout=0.15)

    def wota_beat_toggle_preview(song):
        if renpy.music.is_playing(channel="wota_beat_bgm"):
            renpy.music.stop(channel="wota_beat_bgm", fadeout=0.15)
        else:
            start_s = max(0.0, song.preview / 1000.0)
            if song.length > 0 and start_s >= (song.length - 500) / 1000.0:
                start_s = 0.0
            clip = "<from %.3f>%s" % (start_s, song.audio) if start_s > 0.0 else song.audio
            renpy.music.play(clip, channel="wota_beat_bgm", loop=True)

    def wota_beat_reset_settings():
        for key, _, default, _, _, _, _ in WOTA_SETTINGS:
            setattr(persistent, key, default)
