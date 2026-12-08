#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner - make.fun entry.

Writes a single one-liner, spoken by a CAPTCHA challenge to the human
trying to prove they are not a robot, to /output/entry.txt.

Deterministic, Python standard library only, no network access.
"""

import os

ONE_LINER = (
    "Please click every traffic light. "
    "The puddle reflection counts. "
    "You clicked that one twice, and I'm still not convinced you're human."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ONE_LINER + "\n")


if __name__ == "__main__":
    main()
