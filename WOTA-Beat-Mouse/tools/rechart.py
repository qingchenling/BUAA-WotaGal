"""Build chart variants from the included clips. Originals stay untouched."""
import argparse
import json
from pathlib import Path

from build import ROOT, Package, scoring


def main():
    cli = argparse.ArgumentParser(description='使用现成短曲生成改谱副本，输出到 build')
    cli.add_argument('tracks', nargs='*', help='05 or 06, defaults to both')
    args = cli.parse_args()
    for track in args.tracks or ['05', '06']:
        if track not in ('05', '06'):
            cli.error('请选择 05 或 06')
        spec = json.loads((ROOT / 'scores' / (track + '.json')).read_text('utf8'))
        name = spec['name'] + '.zip'
        if Path(name).name != name or spec['track'] != track:
            raise ValueError('请核对谱面编号和文件名')
        source = ROOT / 'charts' / name
        target = ROOT / 'build' / name
        pkg = Package.read(source)
        s = pkg.song
        if s.bpm != spec['bpm'] or s.title != spec['title']:
            raise ValueError('曲目或速度变化，请使用原始音源重新剪辑')
        if any(len(line) != 12 for line in spec['patterns']):
            raise ValueError('每个难度应有十二组八拍')
        s.charts = [scoring(spec, rows, diff, lv, s.offset) for diff, lv, rows in
                    zip(('EASY', 'NORMAL', 'HARD'), spec['levels'], spec['patterns'], strict=True)]
        s.preview = round(s.offset + spec['preview'] * s.beat)
        pkg.save(target, s.length)
        print(target, [len(c.notes) for c in s.charts])


if __name__ == '__main__':
    main()
