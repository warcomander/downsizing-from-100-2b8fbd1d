"""Downsizing From 100.

A phone battery at 12 percent makes its excuse in one breath: it is
not simply dying, it is downsizing from 100 -- and in the split, the
charger kept the house. The divorce metaphor explains the missing
88 percent, the battery voice stays deadpan, and the last word,
"house", does the work.
"""

import os

# The entry: 60 characters, inside the 1-140 gate. It opens with the
# battery reading, reframes dying as downsizing from 100, then lands
# the settlement in five words: the charger kept the house. One
# inversion, no run-up, punch on the final word.
ENTRY = "I'm at 12%, downsizing from 100. The charger kept the house."


def main() -> None:
    """Write the battery's excuse to /output/entry.txt."""
    # Guard the gate locally: one line, 1-140 UTF-8 characters, and
    # the 12 percent reading up front so the excuse stays on-subject.
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    assert "12%" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
