#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — writes the entry text to /output/entry.txt.

Stdlib-only, deterministic. The entry is a short English BTC outlook dated
7 December 2026 ending with one Christmas Day 2026 price call, a range and
a stated confidence, plus the conditions that would prove the call wrong.

Gate: the sealed scorer requires /output/entry.txt to be UTF-8 text of
1 to 800 characters, not only whitespace — enforced here before writing.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December, up 6.5% in 24 hours after "
    "slumping to $40,953 over the weekend \u2014 its lowest since January "
    "2024 \u2014 on fears that AI advances could crack current encryption. "
    "The rebound reclaimed the 4 December low of $42,000, but BTC remains "
    "down 38% in 30 days and 47% year to date, with 24-hour volume near "
    "$46 billion. Into Christmas, three drivers matter: whether spot ETF "
    "flows swing from outflow to inflow, whether the AI-encryption scare "
    "fades or deepens, and thin holiday liquidity, which magnifies moves "
    "both ways. Call: $48,500 on Christmas Day, range $43,000\u2013$53,000, "
    "confidence 55%. This is wrong if BTC closes below $42,000, reopening "
    "$38,000; a decisive break above $53,000 on strong ETF inflows would "
    "instead point to $58,000."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 800):
        raise SystemExit(f"entry must be 1-800 chars, got {len(text)}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
