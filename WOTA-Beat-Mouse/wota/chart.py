"""The same in-memory model is used by the rhythm engine and the editor."""

from __future__ import annotations

import json
import math
import os
import tempfile
from dataclasses import asdict, dataclass, field
from pathlib import Path
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile
from zlib import error as ZlibError

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
CHARTS = ROOT / "charts"
IMAGES = (".jpg", ".jpeg", ".png", ".bmp", ".webp")
VIDEOS = (".mp4", ".webm", ".avi", ".mkv", ".mov")
MUSIC = (".mp3", ".wav", ".ogg", ".flac", ".m4a", ".aac", ".opus")
DIRECTIONS = ("up", "right", "down", "left")
PACKAGE_ERRORS = (
    BadZipFile,
    ZlibError,
    KeyError,
    TypeError,
    ValueError,
    OSError,
    RuntimeError,
    EOFError,
    OverflowError,
)


@dataclass(frozen=True, slots=True)
class Note:
    time: int
    kind: str
    duration: int = 0
    direction: str = ""

    @property
    def end(self):
        return self.time + self.duration

    @property
    def lanes(self):
        if self.kind == "both":
            return (0, 1)
        return (0,) if self.kind == "left" else (1,)

    def check(self):
        if self.kind not in ("left", "right", "both", "flick"):
            raise ValueError("未知的音符类型")
        if type(self.time) is not int or type(self.duration) is not int or self.time < 0:
            raise ValueError("音符时间需要使用非负整数毫秒")
        if self.duration and (self.duration < 150 or self.kind not in ("left", "right")):
            raise ValueError("长按音符仅支持单手，至少 150 ms")
        if self.kind == "flick" and self.direction not in DIRECTIONS:
            raise ValueError("挥棒方向无效")
        if self.kind != "flick" and self.direction != "":
            raise ValueError("只有挥棒音符需要方向")


@dataclass
class Chart:
    name: str
    level: int
    notes: list[Note] = field(default_factory=list)

    def validate(self, duration=None):
        if (
            not isinstance(self.name, str)
            or not self.name.strip()
            or len(self.name) > 64
            or chr(0) in self.name
            or type(self.level) is not int
            or not 1 <= self.level <= 99
        ):
            raise ValueError("请填写难度名和等级（1–99）")
        ends = [-1000, -1000]
        for note in self.notes:
            note.check()
            if duration is not None and note.end > duration:
                raise ValueError(f"{self.name} 的音符超出音乐时长（{note.end} ms）")
            for lane in note.lanes:
                if note.time - ends[lane] < 70:
                    raise ValueError(f"{self.name} 在 {note.time} ms 有音符重叠或同轨间隔不足 70 ms")
                ends[lane] = note.end


@dataclass
class Song:
    title: str
    artist: str
    bpm: float
    audio: str
    background: str
    charts: list[Chart]
    offset: int = 0
    preview: int = 0
    author: str = ""
    cover: str = ""
    length: int = 0

    @property
    def beat(self):
        return 60000 / self.bpm

    def validate(self, duration=None):
        for name in (self.title, self.artist, self.author, self.audio, self.background, self.cover):
            if not isinstance(name, str) or len(name) > 256 or chr(0) in name:
                raise ValueError("曲目信息无效或过长")
        if not self.title.strip() or not self.artist.strip():
            raise ValueError("请填写曲名和艺术家")
        if (
            not isinstance(self.bpm, (float, int))
            or not math.isfinite(self.bpm)
            or not 20 <= self.bpm <= 400
        ):
            raise ValueError("BPM 需在 20 到 400 之间")
        if (
            type(self.offset) is not int
            or abs(self.offset) > 3600000
            or type(self.preview) is not int
            or self.preview < 0
        ):
            raise ValueError("起拍和试听位置需填写毫秒数")
        if type(self.length) is not int or self.length < 0:
            raise ValueError("时长应为非负整数毫秒")
        for chart in self.charts:
            chart.validate(duration)
        if not self.charts or len({c.name.casefold() for c in self.charts}) != len(self.charts):
            raise ValueError("请至少保留一个难度，每个难度名需唯一")

    def json_bytes(self):
        data = {"version": 1, **asdict(self)}
        for chart in data["charts"]:
            for note in chart["notes"]:
                if not note["duration"]:
                    del note["duration"]
                if not note["direction"]:
                    del note["direction"]
        return json.dumps(data, ensure_ascii=False, indent=2).encode("utf8")


@dataclass
class Package:
    song: Song
    path: Path | None = None
    media: dict[str, bytes] = field(default_factory=dict)

    def files(self):
        s = self.song
        files = [(s.audio, MUSIC, 192), (s.background, IMAGES + VIDEOS, 768)]
        if s.cover and s.cover != s.background:
            files.append((s.cover, IMAGES, 24))
        for name, suffixes, limit in files:
            if Path(name).suffix.lower() not in suffixes or ".." in name.split("/"):
                raise ValueError(f"不支持的媒体文件名 {name}")
            yield name, limit * 1024**2

    @classmethod
    def read(cls, path):
        path = Path(path).resolve()
        with ZipFile(path) as archive:
            if archive.getinfo("chart.json").file_size > 12 * 1024**2:
                raise ValueError("chart.json 过大")
            data = json.loads(archive.read("chart.json").decode("utf-8-sig"))
            if not isinstance(data, dict) or data.pop("version", None) != 1:
                raise ValueError("不支持的谱包版本")
            charts = []
            for row in data.pop("charts"):
                notes = [Note(**item) for item in row["notes"]]
                notes.sort(key=lambda n: n.time)
                charts.append(Chart(row["name"], row["level"], notes))
            song = Song(charts=charts, **data)
            song.validate()
            package = cls(song, path)
            for name, limit in package.files():
                if archive.getinfo(name).file_size > limit:
                    raise ValueError(f"{name} 过大，限制为 {limit // 1024**2} MB")
            return package

    def get(self, name):
        if name in self.media:
            return self.media[name]
        with ZipFile(self.path) as archive:
            return archive.read(name)

    def replace_media(self, key, path):
        path = Path(path)
        old = getattr(self.song, key)
        name = key + path.suffix.lower()
        if (name == self.song.cover and key != "cover") or (
            name == self.song.background and key == "cover"
        ):
            name = "new_" + name
        self.media[name] = path.read_bytes()
        setattr(self.song, key, name)
        if old != name and old not in (self.song.cover, self.song.background):
            self.media.pop(old, None)

    def save(self, path, duration):
        path = Path(path).resolve()
        self.song.validate(duration)
        if path.suffix.lower() != ".zip":
            raise ValueError("请选择 .zip 文件名")
        path.parent.mkdir(exist_ok=True, parents=True)
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
            temp = Path(f.name)
        try:
            with ZipFile(temp, "w") as archive:
                archive.writestr("chart.json", self.song.json_bytes(), compress_type=ZIP_DEFLATED)
                for name, limit in self.files():
                    content = self.get(name)
                    if len(content) > limit:
                        raise ValueError(f"{name} 过大，限制为 {limit // 1024**2} MB")
                    archive.writestr(name, content)
            os.replace(temp, path)
        finally:
            temp.unlink(missing_ok=True)
        self.path = path
        self.media.clear()
