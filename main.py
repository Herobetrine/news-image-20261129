#!/usr/bin/env python3
"""Entry for make.fun's "Sum up 29 November's world news in one image".

The picture (entry.png, drawn by draw_poster.py) sits beside this file;
the program copies it to the output directory — /output in the grader,
or $MAKEFUN_OUTPUT_DIR when that is set:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

Standard library only, no network, deterministic: the bytes written are
exactly the bytes of the repository's entry.png on every run.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"

MAX_BYTES = 1_048_576
MAX_W = MAX_H = 1024


def picture_size(data: bytes):
    """(width, height) of a PNG or JPEG from its first bytes, else None."""
    if len(data) >= 24 and data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        return struct.unpack(">II", data[16:24])
    if len(data) >= 3 and data[:3] == b"\xff\xd8\xff":
        at = 2
        while at + 9 <= len(data) and data[at] == 0xFF:
            marker = data[at + 1]
            if marker == 0xFF:
                at += 1
            elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
                at += 2
            elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height, width = struct.unpack(">HH", data[at + 5:at + 9])
                return width, height
            elif marker in (0xD9, 0xDA):
                return None
            else:
                at += 2 + struct.unpack(">H", data[at + 2:at + 4])[0]
    return None


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SRC, dest)

    # Advisory only (the gate, not this program, enforces the limits):
    # name on stderr anything about entry.png that the gate would refuse.
    data = SRC.read_bytes()
    size = picture_size(data)
    problems = []
    if len(data) > MAX_BYTES:
        problems.append(f"picture cap: entry.png is {len(data):,} bytes (max {MAX_BYTES:,})")
    if size is None:
        problems.append("picture: entry.png is neither a PNG nor a JPEG readable by its first bytes")
    elif size[0] > MAX_W or size[1] > MAX_H:
        problems.append(f"picture cap: entry.png is {size[0]}x{size[1]} pixels (max {MAX_W}x{MAX_H})")
    for problem in problems:
        print(problem, file=sys.stderr)


if __name__ == "__main__":
    main()
