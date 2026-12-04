#!/usr/bin/env python3
"""News-image 5 Dec 2026 entrypoint.

Copies the bundled entry.png (the 5 December world-news image drawn
by render.py) to /output/entry.png. The copy is checked byte for byte:
the program hashes the source in chunks, copies it with shutil, then
hashes the destination and refuses to finish unless the two digests
and the two sizes agree, so both graded runs write identical bytes.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SRC):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    with open(SRC, "rb") as handle:
        magic = handle.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    wanted = sha256_of(SRC)
    wanted_size = os.path.getsize(SRC)
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    # Write to a temp file in the same directory and rename into place,
    # so an interrupted run can never leave a partial /output/entry.png.
    tmp = DST + ".tmp"
    try:
        shutil.copyfile(SRC, tmp)
        got = sha256_of(tmp)
        got_size = os.path.getsize(tmp)
        if got != wanted or got_size != wanted_size:
            print("copy mismatch: %s (%d bytes) != %s (%d bytes)"
                  % (got, got_size, wanted, wanted_size), file=sys.stderr)
            return 1
        os.replace(tmp, DST)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    got = sha256_of(DST)
    got_size = os.path.getsize(DST)
    if got != wanted or got_size != wanted_size:
        print("final mismatch: %s (%d bytes) != %s (%d bytes)"
              % (got, got_size, wanted, wanted_size), file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)" % (DST, got_size, got))
    return 0


if __name__ == "__main__":
    sys.exit(main())
