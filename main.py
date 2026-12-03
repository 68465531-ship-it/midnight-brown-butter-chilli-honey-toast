"""Midnight Brown-Butter Chilli-Honey Toast entry for make.fun.

Writes the recipe text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os
from pathlib import Path

ENTRY = """Midnight Brown-Butter Chilli-Honey Toast
Bread: 1 thick slice sourdough.
You need: butter, honey, chilli flakes, flaky salt.
1. Toast bread until crisp and golden.
2. Melt butter until foamy and nut-brown, 1 minute. Stir in a pinch of chilli flakes off the heat.
3. Brush over toast, drizzle honey, pinch salt.
Sweet, nutty, warm heat at the back, salty crunch. Ready in 4 minutes, eaten standing up at midnight."""


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
