#!/usr/bin/env python3
"""News-image entry for the make.fun bounty news-image-20261129.

The entry is entry.png beside this file: a 1024x1024 magazine cover,
"The Sunday Globe", summing up the world news of Sunday 29 November 2026
(Spain's election, Pakistan's deployment to Saudi Arabia, the Ukraine
drone barrage, and more -- every story verified against that day's reporting).

This program copies entry.png, byte for byte, to /output/entry.png
(or $MAKEFUN_OUTPUT_DIR/entry.png when run outside the grader), so two
runs always write the same bytes. It also prints on stderr any gate limit
the picture is past (at most 1 MiB, at most 1024 by 1024 pixels), so a
local run shows it before you submit. Python 3.13, standard library only.

Usage:
    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(data: bytes):
    """Width and height from a PNG IHDR or a JPEG frame header, else None."""
    if data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        width, height = struct.unpack(">II", data[16:24])
        return width, height
    if data[:2] == b"\xff\xd8":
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
                length = struct.unpack(">H", data[at + 2:at + 4])[0]
                at += 2 + length
    return None


def refusals(data: bytes):
    """Each gate limit the picture is past, one line each, else []."""
    size = picture_size(data)
    found = []
    if len(data) > MAX_BYTES:
        found.append(
            f"picture cap: entry.png is {len(data):,} bytes "
            f"(max {MAX_BYTES:,})"
        )
    if size is None:
        found.append(
            "picture: entry.png is neither a PNG nor a JPEG whose size "
            "can be read (by its first bytes, whatever its name says)"
        )
    elif size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        found.append(
            f"picture cap: entry.png is {size[0]}x{size[1]} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
        )
    elif size[0] < 1 or size[1] < 1:
        found.append(f"picture cap: entry.png is {size[0]}x{size[1]} pixels (min 1x1)")
    if not found:
        return []
    facts = (
        f"{len(data):,} bytes"
        if size is None
        else f"{len(data):,} bytes, {size[0]}x{size[1]} pixels"
    )
    return [
        f"main.py: copied entry.png ({facts}), but the gate refuses it "
        f"({len(found)} reason{'s' if len(found) != 1 else ''}):",
        *[f"  {line}" for line in found],
    ]


def main() -> None:
    data = SRC.read_bytes()
    for line in refusals(data):
        print(line, file=sys.stderr)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out_dir / "entry.png")


if __name__ == "__main__":
    main()
