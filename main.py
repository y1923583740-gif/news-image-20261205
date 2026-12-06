#!/usr/bin/env python3
"""Entry program for the make.fun bounty
'Sum up 5 December's world news in one image' (news-image-20261205).

Standard library only: the grading environment installs nothing before
running, so this program simply copies the bundled entry.png (the
finished 1024x1024 artwork) to the output directory. The image bytes
are fixed, so every run produces byte-identical output.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUT_NAME = "entry.png"


def main():
    if not os.path.isfile(SRC):
        raise SystemExit("entry.png missing beside main.py")
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(OUT_DIR, OUT_NAME))


if __name__ == "__main__":
    main()
