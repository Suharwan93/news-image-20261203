#!/usr/bin/env python3
"""Deliver the finished news picture to the grader.

The grader runs this file on a bare Python with no Pillow and no
network, so it must use the standard library only. The picture was
painted in advance by draw.py and is checked into this repository as
entry.png; all this file does is copy those exact bytes to where the
grader expects them: $MAKEFUN_OUTPUT_DIR/entry.png, or /output
when that variable is not set. It refuses to run if the picture is
missing or over the 1 MiB gate limit.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "entry.png")
LIMIT = 1024 * 1024


def main():
    if not os.path.isfile(PICTURE):
        print("entry.png is missing next to main.py "
              "(paint it first with draw.py)", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(PICTURE, target)
    size = os.path.getsize(target)
    if size > LIMIT:
        print(f"entry.png is {size} bytes, over the 1 MiB limit",
              file=sys.stderr)
        return 1
    print(f"wrote {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
