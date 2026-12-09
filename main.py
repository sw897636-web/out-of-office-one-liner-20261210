"""Out-of-Office One-Liner Showdown entry.

Writes a single out-of-office auto-reply line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only; deterministic.
"""

import os

LINE = "Out until Monday the 14th. The beach has taken over my inbox: warm, empty, and ignoring everyone equally."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(path)


if __name__ == "__main__":
    main()
