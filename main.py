#!/usr/bin/env python3
"""One-line out-of-office auto-reply.

Publishes a single vacation auto-reply to entry.txt so the
competition runner can collect it without any other setup.
Only the standard library is used and the output is fixed.
"""

from pathlib import Path
import os

LINE = "Out until Monday the 14th. My inbox is a beach right now: warm, empty, and ignoring everyone equally."
EXPECTED_LENGTH = 101


def output_directory() -> Path:
    """Where the entry file goes; overridable for local testing."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def reply_line() -> str:
    """The one line we publish, checked to be exactly 101 chars."""
    if LINE != LINE.strip():
        raise ValueError("reply must not have leading or trailing spaces")
    if len(LINE) != EXPECTED_LENGTH:
        raise ValueError(f"reply must be {EXPECTED_LENGTH} chars, got {len(LINE)}")
    return LINE


def publish() -> Path:
    """Write the line to entry.txt and hand back its location."""
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(reply_line() + "\n", encoding="utf-8")
    return target


def main() -> None:
    print(publish())


if __name__ == "__main__":
    main()
