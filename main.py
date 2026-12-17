#!/usr/bin/env python3
"""Write the two-hours-late excuse text to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Boss, I'm so sorry, just woke up two hours late. "
    "I dreamed I already sent this text at 7:04 and believed myself. "
    "Joining now."
)


def main() -> None:
    # Gate: 1-180 characters; brief: under 25 words.
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    word_count = len(ENTRY.split())
    assert word_count < 25, "entry must stay under 25 words"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
