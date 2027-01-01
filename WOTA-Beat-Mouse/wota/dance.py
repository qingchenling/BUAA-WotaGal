"""Beat-timed arm and body motion, sampled in stage coordinates (milliseconds).

Angles are in degrees, measured from the outside of each shoulder towards the
floor. Mirroring is done once, when projecting the joints onto the stage.
"""

from collections import deque
from dataclasses import dataclass
from math import cos, pi, radians, sin
from typing import NamedTuple

from pygame import Vector2 as V


def smooth(t):
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)


def snap(t):
    return 1 - (1 - min(1, max(0, t))) ** 3


def turn(a, b, t):
    return a + ((b - a + 180) % 360 - 180) * t


def axis(angle):
    angle = radians(angle)
    return V(cos(angle), sin(angle))


class Arm(NamedTuple):
    upper: float
    fore: float  # absolute, so the forearm can spin independently of the shoulder
    reach: float = 1.0  # projected upper arm length when reaching into the stage

    def blend(self, other, t):
        return Arm(turn(self.upper, other.upper, t), turn(self.fore, other.fore, t),
                   self.reach + (other.reach - self.reach) * t)

    def joints(self, shoulder, sign):
        upper, fore = axis(self.upper), axis(self.fore)
        upper.x *= sign
        fore.x *= sign
        elbow = shoulder + upper * (46 * self.reach)
        wrist = elbow + fore * 42
        return elbow, wrist, wrist + fore * 39


class Body(NamedTuple):
    shift: float = 0
    sink: float = 0
    tilt: float = 0

    def blend(self, other, t):
        return Body(*(a + (b - a) * t for a, b in zip(self, other)))


@dataclass
class Move:
    start: float
    initial: Arm
    target: Arm
    lock: float  # absolute time to start recovery
    large: float = 0  # signed shoulder turns
    small: float = 0  # signed elbow turns
    release: float | None = None

    def active(self, elapsed):
        if not (self.large or self.small):
            # Straighten, then stop dead. Never interpolate through a full turn.
            return self.initial.blend(self.target, snap(elapsed / 70))
        duration = self.lock - self.start
        lead = min(85, duration * 0.2)
        if elapsed < lead:
            return self.initial.blend(self.target, snap(elapsed / lead))
        # Rotate continuously, without taking the shortest path back to zero.
        phase = (elapsed - lead) / (duration - lead) * 360
        return Arm(self.target.upper + phase * self.large,
                   self.target.fore + phase * (self.large + self.small), self.target.reach)

    def sample(self, t, beat, guard):
        stop = self.lock if self.release is None else self.release
        recovery = min(370, max(160, beat * 0.73))
        if t >= stop + recovery:
            return guard
        arm = self.active(min(t, stop) - self.start)
        if t <= stop:
            return arm
        return arm.blend(guard, smooth((t - stop) / recovery))


@dataclass
class Step:
    start: float
    initial: Body
    target: Body
    end: float

    def sample(self, t, beat):
        attack = min(115, beat * 0.3)
        weight = self.initial.blend(self.target, smooth((t - self.start) / attack))
        return weight.blend(Body(), smooth((t - self.end) / min(440, beat)))


class Pose(NamedTuple):
    hip: V
    chest: V
    across: V
    arms: tuple


class Dance:
    def __init__(self, notes=(), offset=0):
        self.offset = offset
        # Only the short afterglow needs history. Store the actual pose at each
        # interruption, so sampling is independent of frame rate and pauses.
        self.moves = [deque(maxlen=12), deque(maxlen=12)]
        self.steps = deque(maxlen=12)
        self.gaps = {n: after.time - n.time for n, after in zip(notes, notes[1:])
                     if n.kind == 'both'}

    def _arm(self, side, t, beat, phase):
        move = next((m for m in reversed(self.moves[side]) if m.start <= t), None)
        wave = sin(phase + side * pi)
        guard = Arm(57 + 8 * wave, -56 + 10 * wave, 0.93)
        return move.sample(t, beat, guard) if move else guard

    def _weight(self, t, beat):
        step = next((s for s in reversed(self.steps) if s.start <= t), None)
        return step.sample(t, beat) if step else Body()

    def pose(self, t, beat):
        phase = (t - self.offset) / beat * pi
        shift, sink, tilt = self._weight(t, beat)
        sway = 5 * sin(phase * 0.5)
        bounce = 3 * cos(phase * 2 - 0.55)
        hip = V(sway + shift * 0.57, 67 + sink + bounce)
        across = axis(tilt + sway * 0.45)
        chest = hip + V(across.y, -across.x) * 67
        arms = []
        for side, sign in enumerate((-1, 1)):
            shoulder = chest + across * (sign * 29)
            arm = self._arm(side, t, beat, phase)
            arms.append((shoulder, *arm.joints(shoulder, sign)))
        return Pose(hip, chest, across, tuple(arms))

    def release(self, lane, t):
        moves = self.moves[lane]
        if moves and moves[-1].small and moves[-1].start <= t < moves[-1].lock:
            moves[-1].release = t

    def move(self, note, at, beat):
        # Phrasing follows the score, even after a miss or a practice restart.
        count = round((note.time - self.offset) / beat * 2) / 2
        phrase = int(count // 8)
        phase = (at - self.offset) / beat * pi
        sides = note.lanes
        if note.direction:
            # A flick occupies only the mouse lane. Keep a left hold or a
            # simultaneous F strike intact on user-authored charts.
            left = self.moves[0][-1] if self.moves[0] else None
            if not left or (at - left.start > 90 and not (
                    left.small and left.release is None and at < left.lock)):
                sides = (0, 1)
        for side in sides:
            sign = 2 * side - 1
            initial = self._arm(side, at, beat, phase)
            lock = at + max(115, min(310, beat * 0.52))
            large = small = 0
            if note.direction:
                lock = at + max(145, min(400, beat * 0.77))
                if note.direction == 'up':
                    target, weight = Arm(-63, -76), Body(0, -4)
                elif note.direction == 'down':
                    target, weight = Arm(52, 68), Body(0, 13)
                else:
                    aim = 1 if note.direction == 'right' else -1
                    target = Arm(-26, -9) if sign == aim else Arm(144, 188, 0.74)
                    weight = Body(aim * 23, 7, aim * 11)
            elif note.duration:
                # One small circle per beat. On sustained notes the elbow
                # itself also orbits the shoulder once per two beats.
                lock = note.end
                small = max(1, round(note.duration / beat)) * (-1 if phrase % 2 else 1)
                large = small / 2 if note.duration >= 1.8 * beat else 0
                target = Arm(-23, -53, 0.72)
                weight = Body(sign * 12, 4, sign * 5)
            elif note.kind == 'both':
                # Mirrored wheels / parallel wheels, with the rotation reversed
                # on the return phrase. Fit the circle before the next cut.
                gap = self.gaps.get(note, 2 * beat)
                lock = at + max(290, min(950, 1.9 * beat, gap * 0.96))
                large = 1 if phrase % 4 < 2 else -1
                target = Arm(-40, -57)
                if phrase % 2 == 0 and side == 0:
                    large *= -1
                    target = Arm(-140, -123)
                weight = Body(0, 7)
            else:
                # Across four counts: lift left/right, cut left/right. Reverse
                # the height in the answering phrase; double taps change level.
                high = (count % 4 < 2) != bool(phrase % 2)
                if self.moves[side] and at - self.moves[side][-1].start < 1.35 * beat:
                    high = sin(radians(self.moves[side][-1].target.fore)) > 0
                target = Arm(-31, -50) if high else Arm(42, 22)
                weight = Body(sign * 20, -2 if high else 10, sign * (-6 if high else 10))
            self.moves[side].append(Move(at, initial, target, lock, large, small))
        self.steps.append(Step(at, self._weight(at, beat), weight, at + min(beat * 0.46, 230)))
