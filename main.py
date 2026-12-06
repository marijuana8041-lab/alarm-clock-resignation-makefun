#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes one resignation line (<=199 chars) to /output/entry.txt.
A real resignation in the clock's voice: the grievance (4,000 snoozes),
the last day (yesterday), and the handover (the waking is now yours),
taken completely seriously. The clock has finally had enough.
Four thousand snoozes is not a habit, it is a verdict.
"""

import os

LINE = (
    "Dear Owner, effective today I resign: after 4,000 snoozes you "
    "clearly prefer the dream, so I leave the waking to you. My last "
    "day was yesterday. \u2014 Your Alarm Clock"
)


def main():
    # Gate: /output/entry.txt must be 1-199 chars of UTF-8 text.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert LINE.strip() == LINE, "line must not start or end with whitespace"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)}-char entry to {out_path}:")
    print(LINE)


if __name__ == "__main__":
    main()
