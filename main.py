#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins.

One deadpan line from a battery at 3%: the charger exists, it is
plugged in, it is faithfully powering a wall downstairs — and
somehow that distance was still too much to ask. The joke is the
gap between having everything needed and doing nothing with it.
"""

import os

LINE = (
    "I'm at 3% because my charger is downstairs faithfully "
    "charging the wall, and apparently that's too far."
)


def main() -> None:
    words = LINE.split()
    assert len(words) == 17, f"line drifted to {len(words)} words"
    assert LINE.startswith("I'm at 3%"), "battery voice must open at 3%"
    assert 1 <= len(LINE) <= 200, "outside the gate's length range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
