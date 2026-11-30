#!/usr/bin/env python3
"""news-image-20261129 entry runner (stdlib only).

v4 (30 Nov 2026): legibility round — bigger hero scenes, a drawn mini scene
in every small panel, no ticker strip, dark numbers band + region strip below
the panels, 5-marker one-line UTC timeline, 15 map pins (no dots), 3-row
DATE CHECK. 46 stories, all dated Sunday 29 November 2026.
v4.1 (30 Nov 2026): one-marker fix — UTC timeline "23:26 Sánchez concedes"
corrected to "22:20" (BBC: conceded shortly after 23:20 Madrid local =
22:20 UTC); nothing else changed.
v5 (30 Nov 2026): breadth + density round — 4 story swaps (Sweden, Moldova,
Ecuador, Venezuela in), red banner strip + numbers band + region strip back
at the top, map dots restored for ALSO ON 16-46, small-panel scenes enlarged
to ~37% of panel height, Spain hero deck carries the Trump/Milei/Meloni
reactions. 46 stories, all dated Sunday 29 November 2026.
v5.1 (30 Nov 2026): overlap fix ONLY — hero height back to 230px, map back
to 180px, small panels back up 20px so the ALSO ON header + lines 16-17 and
#32 are clear of the card bottoms (MISTAKES.md 127); hero text spacing
tightened by 17px so hero 1 still fits in 230px. No story, wording, font or
numbering change. 46 stories, all dated Sunday 29 November 2026.
v6 (1 Dec 2026): COPY-TOP kevin round — data hero for Spain (donut 186 +
5-segment seat bar with UPN's 2 as its own gold segment + WHY IT MATTERS
box), stat chip in every card header, 6-anchor UTC ticker, Haiti #47 as
ALSO ON 47 (new Caribbean region, 11 regions). 47 stories, all dated
Sunday 29 November 2026.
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
