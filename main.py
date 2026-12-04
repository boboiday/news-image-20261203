#!/usr/bin/env python3
"""Ship the pre-rendered front page as the entry image.

Copies the entry.png bundled in this repository to /output/entry.png and
verifies the copy byte-for-byte with sha256. Standard library only, no
network access, fully deterministic.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check_png(path):
    """Verify PNG magic, IHDR dimensions (1024x1024) and the 1 MiB cap."""
    size = os.path.getsize(path)
    if size > 1048576:
        print("entry.png exceeds 1 MiB: %d bytes" % size, file=sys.stderr)
        return False
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != PNG_MAGIC:
        print("entry.png is not a PNG file", file=sys.stderr)
        return False
    if header[12:16] != b"IHDR":
        print("entry.png has no IHDR chunk", file=sys.stderr)
        return False
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        print("entry.png is %dx%d, expected 1024x1024" % (width, height),
              file=sys.stderr)
        return False
    return True


def main():
    if not check_png(SRC):
        return 1
    expected = sha256_of(SRC)
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    actual = sha256_of(DST)
    if actual != expected:
        print("sha256 mismatch after copy", file=sys.stderr)
        return 1
    print("wrote %s sha256=%s" % (DST, actual))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
