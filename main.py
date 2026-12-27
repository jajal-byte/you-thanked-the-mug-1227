#!/usr/bin/env python3
"""You Thanked the Mug — the coffee machine's Monday excuse.

The mechanism is workplace resentment from an appliance: the
machine can brew faster, but last Monday the mug got thanked
and the beans got praised while the machine got nothing. So
the slow coffee is not a malfunction, it is emotional pacing
from an employee who feels unseen.
"""

from pathlib import Path

LINE = (
    "Monday confession: I can go faster, but last Monday you thanked "
    "the mug, praised the beans, and never once looked at me. "
    "I am pacing myself emotionally."
)

CAP = 160
# Exact length guard: mug thanked, beans praised, machine
# ignored — all three beats must stay in that order.
EXPECTED = 152


def main() -> None:
    """Write the single entry line to the grader output file."""
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    assert len(LINE) == EXPECTED, f"line drifted: {len(LINE)} != {EXPECTED}"
    assert "\n" not in LINE, "entry must stay on one line"
    Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
