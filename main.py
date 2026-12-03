#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one original, deterministic horoscope line for a crypto wallet
covering next week to /output/entry.txt.

The line is written from scratch in this session: a tired-degen horoscope
with a fresh twist — the wallet finally quits watching the chart, but only
after selling everything, one hour before the pump.

Standard library only, no network, no randomness, no secrets.
"""

import os
import sys

ENTRY = (
    "Next week your wallet finally stops checking the chart \u2014 "
    "right after selling everything, one hour before the pump."
)

MAX_WORDS = 20
MAX_CHARS = 140


def main() -> int:
    words = ENTRY.split()
    if not (1 <= len(words) <= MAX_WORDS):
        print(f"word count {len(words)} outside 1-{MAX_WORDS}", file=sys.stderr)
        return 1
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(f"char count {len(ENTRY)} outside 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        print("entry must be a single non-padded line", file=sys.stderr)
        return 1

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
