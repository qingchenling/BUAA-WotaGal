"""Low-latency output and song time referenced to the DAC, in milliseconds."""

from __future__ import annotations

import io
import time
from threading import Lock

import av
import numpy as np
import sounddevice as sd


def decode(data, rate):
    with av.open(io.BytesIO(data)) as media:
        if not media.streams.audio:
            raise ValueError("未找到音轨")
        stream = media.streams.audio[0]
        resampler = av.AudioResampler(format="flt", layout="stereo", rate=rate)
        blocks = []
        samples = 0
        for frame in media.decode(stream):
            for block in resampler.resample(frame):
                samples += block.samples
                if samples > rate * 900:
                    raise ValueError("音乐时长超过 15 分钟")
                blocks.append(block.to_ndarray().reshape(-1, 2))
        for block in resampler.resample(None):
            blocks.append(block.to_ndarray().reshape(-1, 2))
        if samples < rate // 4:
            raise ValueError("音乐文件太短或解码失败")
        return np.concatenate(blocks)


def clicks(rate):
    t = np.arange(round(0.125 * rate)) / rate
    sounds = {}
    for name, freq in [("left", 830), ("right", 1110), ("both", 1480), ("flick", 1760), ("tick", 900)]:
        phase = 2 * np.pi * (t * freq + (0.5 * t**2 * 4300 if name == "flick" else 0))
        sound = (np.sin(phase) + 0.4 * np.sin(phase * 2.02)) * np.exp(-t * 46)
        sound *= np.minimum(1, t * 900) * (0.27 if name == "tick" else 0.34)
        sounds[name] = sound.astype("f4")[:, None]
    return sounds


class Player:
    def __init__(self):
        self.lock = Lock()
        self.music = None
        self.volume = 0.68
        self.effects = 0.65
        self.gain = 1.0
        self.rate = 48000
        self.stream = None
        self.voices = []
        self.playing = False
        self.anchor = 0.0
        self.cursor = 0
        self.preview = None
        self._open()
        self.sounds = clicks(self.rate)

    def _open(self):
        try:
            hosts = sd.query_hostapis()
        except sd.PortAudioError:
            return
        devices = [h["default_output_device"] for h in hosts if "WASAPI" in h["name"]]
        devices.extend(
            h["default_output_device"] for h in hosts if h["name"] in ("Windows DirectSound", "MME")
        )
        for device in devices:
            if device < 0:
                continue
            stream = None
            try:
                info = sd.query_devices(device, "output")
                host = hosts[info["hostapi"]]["name"]
                wasapi = "WASAPI" in host
                self.rate = int(info["default_samplerate"])
                stream = sd.OutputStream(
                    device=device,
                    channels=min(2, info["max_output_channels"]),
                    samplerate=self.rate,
                    dtype="float32",
                    latency="low",
                    blocksize=0,
                    extra_settings=sd.WasapiSettings() if wasapi else None,
                    callback=self._callback,
                )
                stream.start()
                self.stream = stream
                self.device = info["name"]
                self.backend = host.removeprefix("Windows ")
                return
            except (ValueError, sd.PortAudioError):
                if stream is not None:
                    stream.close()

    @property
    def status(self):
        if self.stream is None:
            return "无可用音频设备 · 静音计时"
        return f"{self.backend}    {self.rate / 1000:g} kHz    {self.stream.latency * 1000:.0f} ms"

    def close(self):
        if self.stream is not None:
            self.stream.close()

    def load(self, samples):
        self.stop()
        self.music = samples
        self.cursor = 0

    @property
    def duration(self):
        return round(len(self.music) * 1000 / self.rate) if self.music is not None else 0

    def _position(self, now):
        # A negative cursor represents pre-roll silence. Between callbacks we
        # interpolate from the predicted presentation time of the next sample.
        if self.playing and self.anchor:
            return self.cursor * 1000 / self.rate + (now - self.anchor) * 1000
        return self.cursor * 1000 / self.rate

    @property
    def position(self):
        with self.lock:
            return self._position(time.perf_counter())

    def play(self, ms=0, preview=False):
        with self.lock:
            self.cursor = round(ms * self.rate / 1000)
            self.anchor = time.perf_counter() if self.stream is None else 0
            self.preview = self.cursor if preview else None
            self.gain = 0.38 if preview else 1.0
            self.playing = True

    def stop(self):
        with self.lock:
            pos = self._position(time.perf_counter())
            self.cursor = round(pos * self.rate / 1000)
            self.playing = False
            self.voices.clear()
            return pos

    def hit(self, kind):
        if self.stream is not None and self.effects:
            with self.lock:
                self.voices.append(self.sounds[kind])

    def _callback(self, out, frames, timing, status):
        out.fill(0)
        now = time.perf_counter()
        with self.lock:
            if self.playing and self.music is not None:
                if self.preview is not None and self.cursor >= min(
                    len(self.music), self.preview + 20 * self.rate
                ):
                    self.cursor = self.preview
                    self.anchor = 0
                start = max(-self.cursor, 0)
                stop = min(frames, len(self.music) - self.cursor)
                if stop > start:
                    gain = self.volume * self.gain
                    if self.preview is not None:
                        remaining = min(len(self.music), self.preview + 20 * self.rate) - self.cursor
                        gain *= min(
                            1.0,
                            (self.cursor - self.preview) / (0.35 * self.rate),
                            remaining / (0.6 * self.rate),
                        )
                    chunk = self.music[self.cursor + start : self.cursor + stop, : out.shape[1]]
                    np.multiply(chunk, gain, out=out[start:stop])
                # Smooth the Windows shared-mode buffer jitter without allowing
                # drift after a dropout or device resynchronization.
                dac = now + max(0.0, timing.outputBufferDacTime - timing.currentTime)
                if abs(dac - self.anchor) < 0.018 and not status.output_underflow:
                    dac = self.anchor + 0.06 * (dac - self.anchor)
                self.anchor = dac + frames / self.rate
                self.cursor += frames
            voices = []
            for sound in self.voices:
                length = min(frames, len(sound))
                out[:length] += sound[:length] * self.effects
                if length < len(sound):
                    voices.append(sound[length:])
            self.voices = voices
            np.clip(out, -1, 1, out=out)
