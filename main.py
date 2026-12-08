#!/usr/bin/env python3
"""The Office One-Liner Open — make.fun entry.

Writes one deterministic office joke to $MAKEFUN_OUTPUT/entry.txt
(default /output/entry.txt).
"""

import os
from pathlib import Path

LINE = (
    "I labeled my yogurt 'performance review' — the fridge thief hasn't "
    "touched it all week. Nobody here opens one of those voluntarily."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line must be 1-280 characters, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must be trimmed, exactly as judged"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
