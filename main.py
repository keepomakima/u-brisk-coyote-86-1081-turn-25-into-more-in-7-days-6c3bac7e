"""make.fun entry: Turn $25 Into More in 7 Days: One Line.

Writes one line to /output/entry.txt: a concrete plan for turning $25
into more money within 7 days. Stdlib-only (os, sys); no network;
deterministic.

Design (from the published judge brief, criteria in order):
1. Real route touching the $25: every dollar is itemised -- $10 squeegee,
   $5 bucket, $3 soap, $7 cloths -- and spent on a window-cleaning round,
   a service anyone can sell on their own street.
2. Concrete: named items with prices, a $20/house rate, ten houses, and
   a first step (knock on ten doors tonight, book tomorrow's first three).
3. Plausible weekly numbers: ten houses at $20 is $200 in seven days --
   a small, doable job, not a big promise (the judge persona rewards
   small ideas that can actually be done).
4. First step starts right away: knock on doors tonight.
5. Tight: one sentence, 203 characters, every clause carries a number
   or an action.
"""

import os
import sys

TEXT = "Buy a $10 squeegee, $5 bucket, $3 soap and $7 cloths: $25. Wash windows at $20 a house; ten houses in seven days is $200. Start tonight: knock on ten doors on your street and book tomorrow's first three."

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
MAX_ENTRY_LENGTH = 240
ENTRY_PATH = os.path.join(OUTPUT_DIR, ENTRY_FILENAME)


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters
    # (this bounty's limit), counted as Unicode code points, and not
    # only white space.
    if not (1 <= len(text) <= MAX_ENTRY_LENGTH):
        print(f"entry length {len(text)} outside 1-{MAX_ENTRY_LENGTH}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    return 0


def write_entry(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_entry(ENTRY_PATH, TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
