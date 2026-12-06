"""ETH tomorrow price call.

A fixed one-day ETH prediction, written out for the bounty harness.

The program does three things and nothing else:

1. holds the prediction text as a plain constant,
2. stores that text in ``/output/entry.txt``,
3. prints the same text (with its character count) to stdout.

It never touches the network and never changes file permissions.
"""

from __future__ import annotations

import os
import sys


OUTPUT_PATH = "/output/entry.txt"

# Fixed call: ETH at $1,414.53 now, $1,480 tomorrow. Hard-coded on purpose;
# a one-day price call for this bounty is a judgement, not a live feed.
PREDICTION = (
    "ETH trades to $1,480 tomorrow. "
    "The December flush liquidated $3.6B of leveraged longs in 24 hours, "
    "and the forced selling is done \u2014 open interest is washed out while "
    "spot buyers stepped in as BTC reclaimed $45,000, and ETH follows "
    "BTC's bounce with a lag. "
    "Wrong if ETH closes the day below $1,370: that breaks the flush low "
    "and means the selling was distribution, not a washout."
)


def _prepare_folder(path: str) -> None:
    """Create the output folder when it is missing."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)


def _store_call(path: str, text: str) -> None:
    """Write the prediction text to *path*, byte for byte."""
    _prepare_folder(path)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def _announce(text: str) -> None:
    """Echo the prediction to stdout, prefixed with its character count."""
    print(f"({len(text)} chars)")
    print(text)


def run() -> int:
    """Store the call, then echo it to stdout. Returns a process exit code."""
    _store_call(OUTPUT_PATH, PREDICTION)
    _announce(PREDICTION)
    return 0


if __name__ == "__main__":
    sys.exit(run())
