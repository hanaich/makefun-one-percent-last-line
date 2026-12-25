#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Percent, One Last Line — a dying phone's final sentence.

The joke is built as a three-beat farewell: the screen is dimming at
1%, then three specific betrayals escalate — the charger that ghosted
it, the 47 tabs it was never coming back to, and finally the alarm
clock left on its own tomorrow, which lands the punchline at the end
with a real consequence for the owner.
"""

import os

LINE = (
    "Screen's dimming at 1%: tell my charger it ghosted me, "
    "my 47 tabs I was never coming back, "
    "and your alarm clock it's on its own tomorrow."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159, f"line must be 1-159 chars, got {len(LINE)}"
    assert "\n" not in LINE and LINE == LINE.strip(), "one line, no padding"
    assert not (LINE.startswith('"') and LINE.endswith('"')), "no wrapping quotes"
    assert LINE.endswith("."), "a final sentence ends with a full stop"

    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
