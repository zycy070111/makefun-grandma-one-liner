#!/usr/bin/env python3
"""Write the funniest one-line message a grandma would send."""
import os
from pathlib import Path

LINE = (
    "I put your photo on the fridge so the cat respects you now. "
    "Eat something, dear — you're mostly elbows. Love, Grandma"
)
MAX_CHARS = 120


def validate(line: str) -> None:
    assert line and "\n" not in line, "must be exactly one non-empty line"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars exceeds {MAX_CHARS}"
    assert line.endswith("Love, Grandma")
    # Keep her voice in the line: affection first, feeding orders second.
    assert "dear" in line and "Eat something" in line


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{len(LINE)}/{MAX_CHARS} chars: {LINE}")


if __name__ == "__main__":
    main()
