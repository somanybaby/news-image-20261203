#!/usr/bin/env python3
"""Entry for news-image-20261203 (Python 3.13, standard library only).

The entry image is entry.png beside this file: a 1024x1024 newspaper
page, "THE WORLD IN ONE DAY — Thursday, December 3, 2026", rendered at
build time by render.py (Pillow, Noto fonts, fully deterministic).
This program copies it verbatim to /output/entry.png; outside the
grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_W = 1024
MAX_H = 1024


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)

    # Mirror the gate's picture caps on stderr so a local run shows any
    # refusal before submission (the gate checks the whole file besides).
    size = os.path.getsize(src)
    dims = png_size(src)
    problems = []
    if size > MAX_BYTES:
        problems.append(f"picture cap: entry.png is {size} bytes (max {MAX_BYTES})")
    if dims is None:
        problems.append("picture: entry.png is not a PNG whose size can be read")
    elif dims[0] > MAX_W or dims[1] > MAX_H:
        problems.append(
            f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels (max {MAX_W}x{MAX_H})")
    for line in problems:
        print(line, file=sys.stderr)
    if not problems:
        print(f"entry.png copied ({size} bytes, {dims[0]}x{dims[1]} pixels)", file=sys.stderr)


if __name__ == "__main__":
    main()
