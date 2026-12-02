"""Entry for make.fun bounty "The Dinner Table Argument Line".
Entry text (revised v2): Turkey is just dry chicken with better PR, and the only reason we eat it every year is that nobody at this table is brave enough to say it's overrated.
Limit: Maximum 180 characters (about 25 words). No trailing newline is written.
"""
import os
ENTRY = "Turkey is just dry chicken with better PR, and the only reason we eat it every year is that nobody at this table is brave enough to say it's overrated."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
