#!/usr/bin/env python3
"""Entry point for the news-image-20261203 bounty.

Copies the front page built at build time (entry.png, shipped in this
repository) to /output/entry.png and verifies the copy's sha256 matches
the shipped file. Standard library only, no network, deterministic:
two runs write the same bytes.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check_png_magic(path):
    with open(path, "rb") as f:
        head = f.read(8)
    return head == b"\x89PNG\r\n\x1a\n"


def main():
    if not os.path.isfile(SRC):
        print("entry.png missing from repo", file=sys.stderr)
        return 1
    if not check_png_magic(SRC):
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    expected = sha256_of(SRC)
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    if not check_png_magic(DST):
        print("copied file is not a PNG file", file=sys.stderr)
        return 1
    actual = sha256_of(DST)
    if actual != expected:
        print("sha256 mismatch: %s != %s" % (actual, expected), file=sys.stderr)
        return 1
    print("wrote %s sha256=%s" % (DST, actual))
    return 0


if __name__ == "__main__":
    sys.exit(main())
