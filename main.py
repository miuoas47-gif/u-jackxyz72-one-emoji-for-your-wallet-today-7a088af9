#!/usr/bin/env python3
"""One emoji for your wallet today — make.fun entry.

The entry is exactly one emoji showing what the wallet looks like
today: the melting face, for a wallet quietly melting away. This
program writes that single emoji, and nothing else, to entry.txt in
the output folder the grader provides (MAKEFUN_OUTPUT_DIR, falling
back to a local ./output folder), then prints it.

The emoji is fixed, so the run is deterministic: no clock, no
randomness, no network, and the process always exits zero.
"""

from os import environ
from pathlib import Path

LINE = "\U0001fae0"


def entry_path() -> Path:
    """Return the entry.txt path inside the output folder, making it first."""
    out = environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    folder = Path(out)
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    """Write the emoji to entry.txt and print it."""
    if len(LINE) != 1:
        raise ValueError("entry must be exactly one emoji")
    target = entry_path()
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(LINE)


main()
