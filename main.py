#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Percent, One Last Line — a dying phone's final sentence (v2).

Round 1 showed the field saturated with charger/tabs/alarm farewells,
so v2 changes mechanism entirely: not a list of goodbyes but a deathbed
confession — its last one, spent at 1%. The phone admits the 2 a.m.
call to the owner's boss was a pocket dial, then twists once more at
the very end: it let the call
ring on purpose, because it wanted witnesses. One specific, everyday
anxiety, a spiteful dying voice, and the punch word last.
"""

import os

LINE = (
    "At 1%, my last confession: that 2 a.m. call to your boss was a pocket dial, "
    "and I let it ring—I wanted witnesses."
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
