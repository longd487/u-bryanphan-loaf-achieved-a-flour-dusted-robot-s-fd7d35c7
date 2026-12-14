#!/usr/bin/env python3
"""Loaf Achieved entrypoint: copy entry.png to the output directory.

Standard library only. Validates the PNG before copying it byte for byte.
"""
import os
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.environ.get("MAKEFUN_OUTPUT_DIR") and not os.access(
        os.path.dirname(out_dir) or "/", os.W_OK
    ):
        out_dir = "out"  # local run outside the sandbox
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        sys.exit(f"entry.png too large: {len(data)} bytes")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("entry.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        sys.exit(f"entry.png too big: {width}x{height}")
    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "wb") as f:
        f.write(data)
    print(f"wrote {dst} ({len(data)} bytes, {width}x{height})")


if __name__ == "__main__":
    main()
