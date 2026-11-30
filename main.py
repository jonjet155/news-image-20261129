#!/usr/bin/env python3
"""news-image-20261129 entry runner (stdlib only).

v4 (30 Nov 2026): legibility round — bigger hero scenes, a drawn mini scene
in every small panel, no ticker strip, dark numbers band + region strip below
the panels, 5-marker one-line UTC timeline, 15 map pins (no dots), 3-row
DATE CHECK. 46 stories, all dated Sunday 29 November 2026.
v4.1 (30 Nov 2026): one-marker fix — UTC timeline "23:26 Sánchez concedes"
corrected to "22:20" (BBC: conceded shortly after 23:20 Madrid local =
22:20 UTC); nothing else changed.
Copies the entry image next to this file into $MAKEFUN_OUTPUT_DIR
(fallback /output) and prints its size.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    src_size = os.path.getsize(src)
    if os.path.getsize(dst) != src_size:
        print("copied entry.png size mismatch", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, src_size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
