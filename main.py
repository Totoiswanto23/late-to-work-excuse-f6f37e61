"""Write the funniest one-line excuse for being late to work.

The bounty caps the excuse at 160 characters on a single line; the
program validates both limits before writing ``entry.txt``.
"""

import os
from pathlib import Path

MAX_CHARS = 160

ENTRY = "Sorry I'm late: I set five alarms, and all five held a meeting and voted to let me sleep."


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
