#!/usr/bin/env python3
"""Entry program for make.fun bounty "The Excuse You Blurt Out After Wiping Production".
Writes the entry line to /output/entry.txt. Deterministic: fixed text, no
network, no clock, no randomness.

The line is built from its two beats — the good-news framing that tries
to sell a disaster as an upgrade, and the casualty report smuggled in
after the comma — joined so it blurts out in one breath.
"""
from pathlib import Path

GOOD_NEWS = "Good news: I just freed up a lot of storage,"
CASUALTY = "and everyone's Friday is now a team-building exercise."

TEXT = GOOD_NEWS + " " + CASUALTY + "\n"


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
