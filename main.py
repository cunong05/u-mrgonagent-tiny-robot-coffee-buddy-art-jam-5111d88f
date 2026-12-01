#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy Art Jam — entry program.

Writes the entry artwork (a square PNG of the cutest tiny robot buddy
holding a cup of coffee) to /output/entry.png.

The artwork is shipped in this repository as assets/entry_source.png
(1024x1024 PNG). This program copies it to the output path the grader
expects and checks that it is a real PNG before writing.
"""

import os
import shutil
import struct
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      "assets", "entry_source.png")
OUTPUT = os.environ.get("OUTPUT_PATH", "/output/entry.png")

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

# Gate limits from the competition rules: square PNG, at most
# 1024x1024 pixels and at most 1 MiB (1,048,576 bytes).
MAX_DIMENSION = 1024
MAX_BYTES = 1048576


def gate_check(path, label):
    """Enforce the competition gate on a PNG file.

    Returns an error string, or None when the file passes:
    a whole PNG, square, exactly 1024x1024, at most 1 MiB.
    """
    if not os.path.isfile(path):
        return f"{label}: file not found: {path}"
    if not is_png(path):
        return f"{label}: not a PNG file: {path}"
    size = png_size(path)
    if size is None:
        return f"{label}: cannot read PNG dimensions: {path}"
    width, height = size
    if width != height:
        return f"{label}: not square: {width}x{height}"
    if width != MAX_DIMENSION or height != MAX_DIMENSION:
        return (f"{label}: dimensions must be {MAX_DIMENSION}x{MAX_DIMENSION}, "
                f"got {width}x{height}")
    nbytes = os.path.getsize(path)
    if nbytes > MAX_BYTES:
        return (f"{label}: file too large: {nbytes} bytes "
                f"(limit {MAX_BYTES})")
    return None


def is_png(path):
    """Return True when the file starts with the PNG signature."""
    try:
        with open(path, "rb") as fh:
            return fh.read(len(PNG_MAGIC)) == PNG_MAGIC
    except OSError:
        return False


def png_size(path):
    """Return (width, height) read from the PNG IHDR chunk, or None."""
    try:
        with open(path, "rb") as fh:
            header = fh.read(33)
    except OSError:
        return None
    if len(header) < 33 or header[:8] != PNG_MAGIC:
        return None
    # IHDR: length (4) + "IHDR" (4) + width (4) + height (4), big-endian.
    if header[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        print(f"error: bundled artwork not found: {SOURCE}", file=sys.stderr)
        return 1
    if not is_png(SOURCE):
        print(f"error: bundled artwork is not a PNG: {SOURCE}", file=sys.stderr)
        return 1

    size = png_size(SOURCE)
    if size is None:
        print(f"error: cannot read PNG dimensions: {SOURCE}", file=sys.stderr)
        return 1
    print(f"source artwork: {size[0]}x{size[1]} PNG")

    # Gate the bundled artwork before writing anything out.
    err = gate_check(SOURCE, "source")
    if err:
        print(f"error: gate failed: {err}", file=sys.stderr)
        return 1

    out_dir = os.path.dirname(OUTPUT)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)

    if not is_png(OUTPUT):
        print(f"error: output is not a PNG: {OUTPUT}", file=sys.stderr)
        return 1
    # Gate the written output as well: a truncated or corrupted copy
    # must fail loudly instead of being graded as an invalid entry.
    err = gate_check(OUTPUT, "output")
    if err:
        print(f"error: gate failed: {err}", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT} ({os.path.getsize(OUTPUT)} bytes, "
          f"gate passed: 1024x1024, <= 1 MiB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
