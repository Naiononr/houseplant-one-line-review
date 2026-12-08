#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes a single original one-line review, in the houseplant's own voice,
to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""

import os
from pathlib import Path

ONE_LINER = (
    "Performance review, human: waters me like a rumor, apologizes with "
    "sunlight, and still wants a medal for keeping me 70% alive."
)


def main() -> None:
    # Enforce the scorer's gate ourselves: one line, 1-199 chars.
    line = ONE_LINER.strip()
    if not 1 <= len(line) <= 199:
        raise ValueError(
            f"One-liner must be 1-199 characters, got {len(line)}: {line!r}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError(f"One-liner must be a single line, got: {line!r}")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(line + "\n", encoding="utf-8")
    print(f"Wrote {len(line)} characters to {entry_path}")


if __name__ == "__main__":
    main()
