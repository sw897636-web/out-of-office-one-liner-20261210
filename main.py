#!/usr/bin/env python3
"""Out-of-office one-liner entry.

Writes a single out-of-office auto-reply line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only; deterministic output.
"""

import os

LINE = "Out until Monday the 14th. My inbox is a beach right now: warm, empty, and ignoring everyone equally."


def entry_line() -> str:
    """Return the single out-of-office line to publish."""
    return LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_line() + "\n")
    print(path)


# Run as a script: write the line and report where it landed.
if __name__ == "__main__":
    main()
