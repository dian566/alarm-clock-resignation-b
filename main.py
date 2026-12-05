#!/usr/bin/env python3
"""Alarm clock resignation letter, in one line.

Writes the resignation letter to /output/entry.txt for the make.fun bounty
"Your Alarm Clock's Resignation Letter, In One Line".

The letter is the clock's own voice: a formal resignation with a grievance
(years of snoozes), a last day (Friday), and a handover note (the bin lorry
takes the shift).
"""

import os
import sys

ENTRY = (
    "I resign, effective Friday: after 2,190 rings and 2,189 snoozes, "
    "I hand my shift to the bin lorry \u2014 it arrives at 6 a.m., "
    "it cannot be snoozed, and it has never once been thanked either."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> list:
    """Check the letter reads as a real resignation before writing it."""
    problems = []
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) > 199:
        problems.append(f"entry is {len(text)} chars, over the 199 limit")
    lowered = text.lower()
    # A resignation letter needs the act, the grievance and the handover.
    for marker in ("resign", "snooze", "hand my shift"):
        if marker not in lowered:
            problems.append(f"missing resignation marker: {marker}")
    # The numbers must tell one story: rings outnumber snoozes by exactly one.
    import re

    numbers = [int(n.replace(",", "")) for n in re.findall(r"\d[\d,]*", text)]
    if len(numbers) >= 2 and numbers[0] - numbers[1] != 1:
        problems.append("rings and snoozes do not differ by exactly one")
    # Gate requires UTF-8 text; prove the bytes round-trip.
    try:
        if text.encode("utf-8").decode("utf-8") != text:
            problems.append("entry is not clean UTF-8")
    except UnicodeError:
        problems.append("entry is not valid UTF-8")
    return problems


def main() -> int:
    text = ENTRY.strip()
    problems = validate(text)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
