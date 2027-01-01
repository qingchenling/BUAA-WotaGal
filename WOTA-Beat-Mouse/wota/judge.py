"""Timing rules, chord pairing, holds and directional strokes."""

from bisect import bisect_left, bisect_right
from collections import deque
from dataclasses import dataclass

from .chart import Note

WINDOW = 145
PAIR = 88
RELEASE = 90
WEIGHTS = {"PERFECT": 100, "GREAT": 82, "GOOD": 53, "MISS": 0}


@dataclass(frozen=True)
class Hit:
    note: Note
    grade: str
    time: float
    delta: float


class Judge:
    def __init__(self, notes):
        self.notes = notes
        self.times = [n.time for n in notes]
        self.done = set()
        self.holds = {}
        self.pending = {}
        self.hits = []
        self.counts = dict.fromkeys(WEIGHTS, 0)
        self.points = self.combo = self.best = self.expired = 0

    @property
    def accuracy(self):
        return self.points / len(self.done) if self.done else 100.0

    @property
    def score(self):
        return round(self.points * 10000 / max(1, len(self.notes)))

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
        self.points += WEIGHTS[grade]
        self.counts[grade] += 1
        self.done.add(note)
        self.pending.pop(note, None)
        self.hits.append(Hit(note, grade, now, delta))

    def advance(self, now):
        for lane, (note, delta) in list(self.holds.items()):
            if now >= note.end:
                del self.holds[lane]
                self._finish(note, now, delta)
        while self.expired < len(self.notes) and self.times[self.expired] < now - WINDOW:
            note = self.notes[self.expired]
            active = self.holds.get(note.lanes[0])
            if note not in self.done and not (active and active[0] == note):
                self._finish(note, now, WINDOW, miss=True)
            self.expired += 1

    def release(self, lane, now):
        if lane in self.holds:
            note, delta = self.holds.pop(lane)
            self._finish(note, now, delta, now < note.end - RELEASE)

    def press(self, lane, now, direction=""):
        self.advance(now)
        if lane in self.holds:
            return None
        candidates = []
        lo = bisect_left(self.times, now - WINDOW)
        hi = bisect_right(self.times, now + WINDOW)
        for note in self.notes[lo:hi]:
            if note in self.done or lane not in note.lanes or note.direction != direction:
                continue
            if note in self.pending:
                first, stamp = self.pending[note]
                if lane != first and abs(now - stamp) <= PAIR:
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


class Stroke:
    def __init__(self):
        self.path = deque()
        self.last = -1000

    def move(self, now, dx, dy, threshold):
        if now < self.last + 70:
            return ""
        self.path.append((now, dx, dy))
        while self.path and self.path[0][0] < now - 100:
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
