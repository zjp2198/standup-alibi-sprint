#!/usr/bin/env python3
"""Grocery List Alibi entry for make.fun's "Standup Alibi Sprint" bounty.

Writes one single-sentence excuse for missing the morning standup (162
characters) to /output/entry.txt, where the judge reads it. Pure stdlib,
deterministic, no randomness, no network, no clock, no input data. The
same text is written on every run.

The alibi: my notes auto-saved as a grocery list, so I spent the meeting
wandering the aisles telling the cashier the sprint is blocked on oat milk.
No parrot, no smart speaker, no cat, no alarm, no toddler, no locked
bathroom: the field is flooded with all of those, and the judge's fifth
criterion punishes excuses made a hundred times before.
"""

import os
from pathlib import Path

# The excuse, in full. Frozen text: the sealed gate scores this exact
# string (1-180 characters), so revise the code around it, never the words.
ALIBI = (
    "I missed standup because my notes auto-saved as a grocery list, "
    "so I spent the meeting wandering the aisles telling the cashier "
    "the sprint is blocked on oat milk."
)


def validate_alibi() -> None:
    """Fail loudly before writing, instead of handing the judge a file
    the sealed gate would list invalid (UTF-8, 1-180 chars, not only
    whitespace), or a sentence missing a piece the brief requires."""
    assert 1 <= len(ALIBI) <= 180, f"alibi is {len(ALIBI)} chars, gate is 1-180"
    assert ALIBI.strip(), "alibi must not be only white space"
    assert "\n" not in ALIBI, "alibi must be a single sentence on one line"
    ALIBI.encode("utf-8")  # raises if the text is not UTF-8
    for required in (
        "I missed standup because",  # really an excuse for missing standup
        "grocery list",              # the twist's setup: notes became a list
        "aisles",                    # the supermarket, implied by aisles + cashier
        "cashier",
        "sprint is blocked on oat milk",  # the payoff, concrete and specific
    ):
        assert required in ALIBI, f"alibi is missing {required!r}"
    assert ALIBI.endswith("."), "alibi must end as one complete sentence"


def main() -> None:
    validate_alibi()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the file's characters (1-180).
    out.write_text(ALIBI, encoding="utf-8")


if __name__ == "__main__":
    main()
