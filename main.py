#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat — make.fun entry.

Writes one caption-free 1024x1024 PNG to /output/entry.png: a frantic red
twin-bell alarm clock screams through a megaphone and crashes a cymbal while
its sound waves die against the sleep bubble of an enormous orange cat wearing
earplugs, blissfully asleep on a cushion over a graveyard of defeated clocks.

The artwork is pre-rendered at build time (see render.py) into art.png; this
entrypoint is standard-library only and copies it into place, so it runs in
the grader sandbox with no third-party packages.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "art.png")
DST = "/output/entry.png"


def main():
    with open(SRC, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("art.png is not a PNG")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    main()
