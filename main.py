#!/usr/bin/env python3
"""News-04 entry: write the bundled front-page image to /output/entry.png.

The image sums up Friday 4 December 2026 world news on one 1024x1024 page:
36 dated stories across six continents, 13 pictured with per-story sources
and verification badges, a pin map, and a date-check footer. This program
uses only the Python standard library: it validates the bundled PNG and
copies it byte for byte, so both harness runs write identical bytes.
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width/height from the IHDR chunk (bytes 16-24)."""
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> int:
    with open(SRC, "rb") as f:
        data = f.read()
    if not data.startswith(PNG_MAGIC):
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    try:
        width, height = png_dimensions(data)
    except ValueError as exc:
        print(f"entry.png header invalid: {exc}", file=sys.stderr)
        return 1
    if width > MAX_DIM or height > MAX_DIM:
        print(f"entry.png is {width}x{height}, over 1024x1024", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "wb") as f:
        f.write(data)
    # readback: the harness must receive the exact bundled bytes
    with open(DST, "rb") as f:
        written = f.read()
    if written != data:
        print("readback mismatch after write", file=sys.stderr)
        return 1
    print(f"wrote {DST} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
