"""Windows entry point for WOTA BEAT and its editor."""

import argparse
import os
import sys
from pathlib import Path


def main():
    if sys.platform != "win32":
        raise SystemExit("WOTA BEAT 仅支持 Windows。")
    parser = argparse.ArgumentParser(description="WOTA BEAT")
    parser.add_argument("--editor", action="store_true", help="打开制谱器")
    parser.add_argument("package", type=Path, nargs="?", help="ZIP 谱包")
    args = parser.parse_args()
    os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
    os.environ.setdefault("SDL_VIDEO_CENTERED", "1")
    os.environ.setdefault("SDL_WINDOWS_DPI_AWARENESS", "permonitorv2")
    os.environ.setdefault("SDL_RENDER_SCALE_QUALITY", "linear")
    from wota.app import main as run

    run(args.package.resolve() if args.package else None, args.editor)


if __name__ == "__main__":
    main()
