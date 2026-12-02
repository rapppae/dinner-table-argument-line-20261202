"""make.fun bounty entry: "The Dinner Table Argument Line".

Entry (v3): Cereal is soup, and anyone who says otherwise has never eaten it at midnight standing over the sink like the rest of us.
Limit: one plain-text sentence, at most 180 characters (about 25 words).
The entry is written to entry.txt with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "Cereal is soup, and anyone who says otherwise has never eaten it at midnight standing over the sink like the rest of us."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
