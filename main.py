"""Entry for make.fun bounty "The Dinner Table Argument Line".
Entry text (draft v1): Honestly, turkey is just dry chicken with better PR, and we only pretend to like it because nobody wants to admit Thanksgiving dinner is overrated.
Limit: Maximum 180 characters (about 25 words). No trailing newline is written.
"""
import os
ENTRY = "Honestly, turkey is just dry chicken with better PR, and we only pretend to like it because nobody wants to admit Thanksgiving dinner is overrated."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
