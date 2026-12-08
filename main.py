#!/usr/bin/env python3
"""One-line memecoin pitch entry.

Writes the pitch line to /output/entry.txt.

Revision (mega-loop, 2026-12-08): the entry is now SneezeIncoming
(ACHOO), which dethroned the previous LeftOnRead (SEEN) line in a
36-challenger pairwise mega-loop judged on the brief's criteria.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def build_pitch() -> str:
    name = "SneezeIncoming (ACHOO)"
    setup = "it builds, builds, builds - then vanishes the moment everyone is watching"
    hook = "99% of its supply is anticipation"
    return f"{name}: {setup}; {hook}."


def main() -> None:
    pitch = build_pitch()
    assert 1 <= len(pitch) <= 160, "pitch outside the 1-160 char gate"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(pitch)


if __name__ == "__main__":
    main()
