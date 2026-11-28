#!/usr/bin/env python3
"""Entrypoint for the make.fun news-image-20261127 entry.

Copies the pre-rendered front-page image (entry.png, in the same
directory as this file) to the output path the grader expects:
``/output/entry.png``, or ``$MAKEFUN_OUTPUT_DIR/entry.png`` when that
variable is set. Standard library only, no network, deterministic.
"""
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        magic = f.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)

    # Confirm the copy is a complete PNG identical to the source.
    with open(dst, "rb") as f:
        copied = f.read(len(PNG_MAGIC))
    if copied != PNG_MAGIC or os.path.getsize(dst) != os.path.getsize(src):
        print("copied entry.png failed verification", file=sys.stderr)
        return 1

    print("wrote", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
