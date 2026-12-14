#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late — one-line entry.

Joke mechanics:
- Deadpan escalation: a small lie ('family emergency') told to skip
  a stop snowballs into a lifelong obligation — godfather to twins.
- The liar ends in a worse position than being late: he now owes a
  family christenings, birthdays and moral guidance forever.
- Specificity sells it: twins, a christening that 'ran long', and
  the bus driver as the unlikely patriarch of the new family.
- The excuse is technically true by the end, which is the twist:
  he really was at a family event, just one he invented into being.
The line is 134 characters, inside the 200-character gate.
Kept short on purpose: the escalation needs no setup beyond the lie.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 I told the bus driver my stop was a family "
    "emergency, so now I'm godfather to his twins and the christening "
    "ran long."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
