#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to entry.txt: a headstone. The wallet is dead.
No words, no newline, nothing else -- the judge wants one emoji and only
one emoji, so the file holds a single character and nothing more.
"""

import os
import sys

EMOJI = "\U0001faa6"  # headstone: RIP, wallet

OUTPUT_NAME = "entry.txt"


def output_dir():
    """Where the harness expects the entry file."""
    given = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return given if given else "/output"


def is_single_emoji(text):
    """True when text is exactly one emoji code point (no words, no second emoji)."""
    if len(text) != 1:
        return False
    point = ord(text)
    emoji_ranges = (
        (0x1F000, 0x1FAFF),  # emoticons, symbols, pictographs, transport
        (0x2600, 0x27BF),    # miscellaneous symbols and dingbats
        (0x2B00, 0x2BFF),    # miscellaneous symbols and arrows
        (0xFE00, 0xFE0F),    # variation selectors
        (0x1F1E6, 0x1F1FF),  # regional indicators
    )
    return any(low <= point <= high for low, high in emoji_ranges)


def main():
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)

    # Write the single emoji with no trailing newline or extra bytes.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EMOJI)

    # Read it back and check it against the gate: UTF-8 text, 1 to 280
    # characters, not only whitespace, and exactly one emoji character.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        text = handle.read()

    if not is_single_emoji(text):
        print(f"error: entry must be exactly one emoji, got {text!r}", file=sys.stderr)
        return 1
    if text != EMOJI:
        print("error: entry does not match the chosen emoji", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 280) or text.isspace():
        print("error: entry fails the gate", file=sys.stderr)
        return 1

    print(f"Wrote {path}: {text} (1 character, {len(text.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
