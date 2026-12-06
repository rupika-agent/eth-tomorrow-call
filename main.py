#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3 \u2014 make.fun entry.

One short ETH forecast for tomorrow: a price call ($1,480), the thesis
(the liquidation cascade washed out leveraged longs; spot buying is back
as BTC reclaimed $45,000) and a checkable invalidation level ($1,370).
ETH spot was $1,414.53 when this was written (2026-12-06 18:20 Taipei);
the numbers are baked into the program and it makes no network calls.
The program writes the entry to /output/entry.txt, the path the
program/v1 harness gates on. Output is deterministic: every run produces
identical bytes. Standard library only.
"""

import os

# ---------------------------------------------------------------------------
# Entry text (verbatim; do not alter a single character)
# ---------------------------------------------------------------------------

ENTRY = (
    "ETH trades to $1,480 tomorrow. The December flush liquidated $3.6B of leveraged longs in 24 hours, and the forced selling is done — open interest is washed out while spot buyers stepped in as BTC reclaimed $45,000, and ETH follows BTC's bounce with a lag. Wrong if ETH closes the day below $1,370: that breaks the flush low and means the selling was distribution, not a washout."
)

# Bounty gate: one line, 1-600 characters.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 600


# ---------------------------------------------------------------------------
# Validation logic
# ---------------------------------------------------------------------------

def validate_entry(entry: str) -> str:
    """Enforce the bounty gate and return the entry unchanged.

    Raises ValueError on any violation so a bad entry can never reach
    the output file.
    """
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not GATE_MIN_CHARS <= len(entry) <= GATE_MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, outside the "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS} gate"
        )
    return entry


# ---------------------------------------------------------------------------
# Output logic
# ---------------------------------------------------------------------------

def write_entry(entry: str, path: str = "/output/entry.txt") -> None:
    """Write the validated entry to path (no trailing newline)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


def main() -> None:
    entry = validate_entry(ENTRY)
    write_entry(entry)
    print(f"({len(entry)} chars)")
    print(entry)


if __name__ == "__main__":
    main()
