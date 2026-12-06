# news-image-20261206 entry: a program that writes one image of the day's news.
#
# The image is "Sunday's World" — a picture-editor summary of Sunday 6 December
# 2026, drawn in this repository by draw_variants.py (PIL) and held here as
# entry.png: six stories (Pakistan mine attack, F-16 down near Hormuz, Gaza,
# Ukraine's Kaniv dam, the Hasan execution, Gambia votes) plus an "also today"
# strip. The program runs with no network, so it simply copies that image to
# the output path; the same bytes are written on every run.
#
# Run it outside the grader's container with:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / IMAGE_NAME
    # The grader runs the program in a container where /output is writable and
    # the repository is read-only; MAKEFUN_OUTPUT_DIR stands in for /output
    # when the program is run anywhere else.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = out_dir / IMAGE_NAME

    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        print(f"{IMAGE_NAME} is {len(data)} bytes (max {MAX_BYTES})", file=sys.stderr)
        return 1
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print(f"{IMAGE_NAME} is not a PNG", file=sys.stderr)
        return 1
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"{IMAGE_NAME} is {width}x{height} (max {MAX_SIDE}x{MAX_SIDE})",
              file=sys.stderr)
        return 1

    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    print(f"wrote {target} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
