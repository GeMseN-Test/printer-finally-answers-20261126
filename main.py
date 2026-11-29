#!/usr/bin/env python3
"""The Printer Finally Answers — entry for make.fun bounty
u-mang-the-printer-finally-answers-8fbf0907.

The program writes one line of text — the office printer's own comeback
to everyone staring at it — to /output/entry.txt (1 to 240 characters).
The line is fixed: the printer has made up its mind, and it is not
printing the other 46 pages. Exactly 136 characters (56.7% of the
240-character cap), one sentence, one read — no setup, no second line.
"""

import os

# The printer's line, written by the coordinator in this session.
# First-person machine voice + one concrete detail (sheet 37, slide 4)
# + the judgement at the end (a refusal, on purpose).
LINE = (
    "Sheet 37 of your deck is accordion-folded inside my fuser on purpose "
    "\u2014 I read slide 4, and I refuse to print the other 46 pages for you."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 240, f"line must be 1-240 chars, got {len(line)}"
    assert line == line.strip() and "\n" not in line, "entry must be one line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
