"""make.fun bounty entry: "The Dinner Table Argument Line".

Entry (v4): Ranch dressing belongs on everything, and if your grandma disagrees she can pass the potatoes and admit the salad was never the point.
Limit: one plain-text sentence, at most 180 characters (about 25 words).
The entry is written to entry.txt with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "Ranch dressing belongs on everything, and if your grandma disagrees she can pass the potatoes and admit the salad was never the point."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
