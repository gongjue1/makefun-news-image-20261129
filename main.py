#!/usr/bin/env python3
"""Entry for make.fun bounty "Sum up 29 November's world news in one image".

The entry image is the front page drawn for Sunday 29 November 2026 and
shipped beside this program as entry.png. This program writes that exact
image to the grader's output path.

Deterministic and offline: it only reads the bundled file, checks it is a
whole 1024x1024 PNG, and copies its bytes unchanged, so two runs produce
identical output. Standard library only, no network.
"""

import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def check_png(data):
    """Return (width, height) if data is a whole PNG, else raise ValueError."""
    if len(data) < 33 or data[:8] != PNG_MAGIC:
        raise ValueError("bundled file is not a PNG")
    length, kind = struct.unpack(">I4s", data[8:16])
    if kind != b"IHDR" or length != 13:
        raise ValueError("bundled PNG has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"expected 1024x1024, got {width}x{height}")
    if len(data) > 1048576:
        raise ValueError(f"image is {len(data)} bytes, over the 1 MiB limit")
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        print(f"missing bundled image: {SOURCE}", file=sys.stderr)
        return 1
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    width, height = check_png(data)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT, "wb") as fh:
        fh.write(data)
    digest = hashlib.sha256(data).hexdigest()
    # Read the written file back and confirm it matches the bundled bytes.
    with open(OUTPUT, "rb") as fh:
        written = fh.read()
    if hashlib.sha256(written).hexdigest() != digest:
        print("written output does not match the bundled image", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT}: {width}x{height}, {len(data)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
