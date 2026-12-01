#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes one horoscope line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python 3.13, standard library only. Deterministic: the same fixed line
on every run. The line is 117 characters, inside the 1-159 gate.
"""

import os

LINE = (
    "The stars say Friday's deploy will go perfectly \u2014 "
    "which is how you'll know the outage is booked for Saturday morning."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
