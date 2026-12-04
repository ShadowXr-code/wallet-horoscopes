#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun bounty entry.

Writes one line, at most 20 words, forecasting the week ahead for a
crypto wallet in horoscope form, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Gate: UTF-8 text of 1 to 140 characters, not only white space.
Deterministic, stdlib only, no network.
"""

import os
import sys

HOROSCOPE = (
    "The moon enters your portfolio next week: one green candle, "
    "three red ones, and you, refreshing at 3am, as foretold."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    text = HOROSCOPE
    if not (1 <= len(text) <= 140):
        print(f"entry is {len(text)} chars, gate needs 1-140", file=sys.stderr)
        return 1
    if len(text.split()) > 20:
        print(f"entry is {len(text.split())} words, gate needs at most 20",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1

    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("entry.txt does not match the entry byte for byte",
              file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(text)} chars, {len(text.split())} words):")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
