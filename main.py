#!/usr/bin/env python3
"""News image entry for 29 November 2026 (Python 3.13, standard library only).

The entry image is the entry.png beside this file: a front page summing up
Sunday 29 November 2026 — Spain votes in a snap election, junta airstrikes
kill about 60 in Myanmar, and a school blast kills 10 in Afghanistan.
This program validates the picture against the gate's limits and copies it
to /output/entry.png (or $MAKEFUN_OUTPUT_DIR when set, for local runs).
It runs twice and both runs write the same bytes: the copy is byte-for-byte.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def refusals(path):
    """Each gate limit the picture at path is past, one line each."""
    found = []
    try:
        size = os.path.getsize(path)
    except OSError as exc:
        return ["picture: cannot read %s: %s" % (os.path.basename(path), exc)]
    if size > MAX_BYTES:
        found.append("picture cap: %d bytes is over 1048576" % size)
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 24 or head[:8] != PNG_MAGIC:
        found.append("picture: not a PNG file")
        return found
    if head[12:16] != b"IHDR":
        found.append("picture: first chunk is not IHDR")
        return found
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        found.append("picture: %dx%d is over 1024x1024" % (width, height))
    return found


def main():
    problems = refusals(SOURCE)
    for line in problems:
        print(line, file=sys.stderr)
    if problems:
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SOURCE, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
