"""Background media stays inside the chart archive. Video decoding runs off the render thread."""

import io
import threading
from collections import deque
from math import cos, sin
from pathlib import Path

import av
import numpy as np
import pygame as pg

from .chart import ASSETS, PACKAGE_ERRORS, VIDEOS

SIZE = (1280, 720)
MEDIA_ERRORS = (*PACKAGE_ERRORS, av.error.FFmpegError, pg.error, IndexError, StopIteration)


def fill(image, size):
    w, h = size
    scale = max(w / image.width, h / image.height)
    scaled = pg.transform.smoothscale(image, (round(image.width * scale), round(image.height * scale)))
    return scaled.subsurface(
        pg.Rect((0, 0), size).move((scaled.width - w) // 2, (scaled.height - h) // 2)
    ).copy()


def video_frame(frame, size):
    w, h = size
    scale = max(w / frame.width, h / frame.height)
    rgb = frame.reformat(round(frame.width * scale), round(frame.height * scale), "rgb24").to_ndarray()
    y, x = (rgb.shape[0] - h) // 2, (rgb.shape[1] - w) // 2
    return pg.image.frombytes(rgb[y : y + h, x : x + w].tobytes(), size, "RGB")


def poster(data, filename, size):
    if Path(filename).suffix.lower() in VIDEOS:
        with av.open(io.BytesIO(data)) as source:
            return video_frame(next(source.decode(video=0)), size)
    return fill(pg.image.load(io.BytesIO(data), filename), size).convert()


class Movie:
    def __init__(self, data, start):
        self.frames = deque()
        self.stopped = threading.Event()
        self.error = ""
        self.now = max(0, start)
        self.thread = threading.Thread(target=self.decode, args=(data,), daemon=True)
        self.thread.start()

    def decode(self, data):
        try:
            with av.open(io.BytesIO(data)) as media:
                stream = media.streams.video[0]
                stream.thread_type = "AUTO"
                origin = float((stream.start_time or 0) * stream.time_base)
                if self.now > 1000:
                    media.seek(int((origin + self.now / 1000) / stream.time_base), stream=stream)
                for frame in media.decode(stream):
                    if self.stopped.is_set():
                        break
                    ms = ((frame.time or 0) - origin) * 1000
                    if ms < self.now - 80:
                        continue
                    while len(self.frames) >= 4:
                        if self.stopped.wait(0.009):
                            return
                    self.frames.append((ms, video_frame(frame, SIZE)))
        except MEDIA_ERRORS as error:
            self.error = str(error)

    def get(self, ms):
        self.now = max(0, ms)
        image = None
        while self.frames and self.frames[0][0] <= self.now + 6:
            image = self.frames.popleft()[1]
        return image

    def close(self):
        self.stopped.set()
        self.thread.join(timeout=0.3)


class Backdrop:
    def __init__(self):
        self.default = pg.image.load(ASSETS / "stage.png").convert()
        self.base = self.default
        self.movie = None
        self.dark = pg.Surface(SIZE)
        self.dark.fill((6, 8, 16))
        self.dark.set_alpha(145)
        self.halos = []
        y, x = np.mgrid[-1:1:420j, -1:1:560j]
        mask = np.uint8(255 * np.clip(1 - (x * x + y * y), 0, 1) ** 3)
        for color in [(12, 111, 113), (117, 46, 121), (37, 54, 147), (134, 43, 79)]:
            glow = pg.Surface((560, 420), pg.SRCALPHA)
            glow.fill(color)
            pg.surfarray.pixels_alpha(glow)[:] = mask.T
            self.halos.append(glow)

    def clear(self):
        if self.movie:
            self.movie.close()
            self.movie = None
        self.base = self.default

    def load(self, package, start):
        self.clear()
        name = package.song.background
        data = package.get(name)
        if data == (ASSETS / "stage.png").read_bytes():
            return
        if Path(name).suffix.lower() in VIDEOS:
            self.movie = Movie(data, start)
        else:
            self.base = poster(data, name, SIZE)
            self.base.blit(self.dark, (0, 0))

    def draw(self, screen, seconds, ms=0):
        if self.movie:
            frame = self.movie.get(ms)
            if frame is not None:
                self.base = frame
                self.base.blit(self.dark, (0, 0))
        screen.blit(self.base, (0, 0))
        if self.base is self.default:
            for i, glow in enumerate(self.halos):
                phase = seconds * 0.39 + i * 2.41
                strength = 0.48 + 0.52 * sin(phase)
                if strength < 0.04:
                    continue
                x = 640 + 487 * sin(phase * 0.37 + i)
                y = 357 + 286 * cos(phase * 0.47 + i * 1.5)
                glow.set_alpha(int(34 * strength))
                screen.blit(glow, glow.get_rect(center=(x, y)))
