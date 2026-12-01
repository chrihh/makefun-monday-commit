#!/usr/bin/env python3
"""Monday Morning Commit — a one-line entry for the make.fun bounty
u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

# The whole entry: one commit message, equal parts confession and cover story.
LINE = "fix: it worked on friday (narrator: it did not)"


def entry_path() -> str:
    """Where the scorer reads the entry from."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    with open(entry_path(), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
