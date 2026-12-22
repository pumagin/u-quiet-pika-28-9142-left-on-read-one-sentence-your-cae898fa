#!/usr/bin/env python3
"""Write one sentence: the funniest excuse for leaving someone on read."""

import os
from pathlib import Path

SENTENCE = (
    "Sorry, my cat fell asleep on my typing hand, so I whispered my reply "
    "to her instead — she slow-blinked like she'd delivered it, and she's "
    "been getting treats for a job she never did."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
