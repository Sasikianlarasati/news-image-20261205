#!/usr/bin/env python3
"""Copy the bundled entry.png to /output/entry.png, verified byte for byte.

No network. Deterministic: the copy is a byte-exact copy, so two runs write
identical bytes. The write is atomic (temp file in the destination directory
+ rename into place) and the program refuses to finish on any mismatch.
"""

import hashlib
import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print(f"error: bundled image not found: {SOURCE}", file=sys.stderr)
        return 1

    source_hash = sha256_of(SOURCE)
    source_size = os.path.getsize(SOURCE)

    os.makedirs(DEST_DIR, exist_ok=True)

    tmp_path = os.path.join(DEST_DIR, ".entry.png.tmp")
    try:
        with open(SOURCE, "rb") as src, open(tmp_path, "wb") as dst:
            while True:
                chunk = src.read(1024 * 1024)
                if not chunk:
                    break
                dst.write(chunk)
        if sha256_of(tmp_path) != source_hash or os.path.getsize(tmp_path) != source_size:
            print("error: temp copy failed verification (hash or size)", file=sys.stderr)
            os.unlink(tmp_path)
            return 1
        os.replace(tmp_path, DEST)
    except OSError as exc:
        print(f"error: copy failed: {exc}", file=sys.stderr)
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        return 1

    dest_hash = sha256_of(DEST)
    dest_size = os.path.getsize(DEST)
    if dest_hash != source_hash or dest_size != source_size:
        print("error: destination does not match source", file=sys.stderr)
        return 1

    print(f"destination: {DEST}")
    print(f"bytes: {dest_size}")
    print(f"sha256: {dest_hash}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
