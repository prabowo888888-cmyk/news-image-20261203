#!/usr/bin/env python3
"""Copy the finished news poster into the grader's output directory.

Standard library only, no network. The poster image (entry.png) sits next
to this script in the repo; this program reads it and writes it out as
entry.png inside MAKEFUN_OUTPUT_DIR (default /output).
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    if not os.path.isfile(SRC):
        raise SystemExit("entry.png missing next to main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # A plain byte-for-byte copy: running this twice always yields
    # identical output bytes, because the source image never changes.
    shutil.copyfile(SRC, dst)


if __name__ == "__main__":
    main()
