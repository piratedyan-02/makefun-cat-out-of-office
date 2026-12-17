#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "Cat's Out-of-Office" (https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5),
by @piratedyan-02. Deterministic: same bytes every run.
"""
import os
from pathlib import Path

TEXT = 'AUTO-REPLY: My human is on vacation. I have taken the warm chair, moved dinner to whenever I yell, and your email will be sat on in order of importance.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
