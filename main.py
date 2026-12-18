"""Smart fridge group-chat verdict after the fourth 2 AM opening.

The dog, asleep since 9, is the innocent scapegoat the fridge
refuses to let take the blame for the shredded cheese.
"""

import os
import stat

LINE = "2 AM update: fourth opening tonight, he ate shredded cheese straight from the bag in my cold glow, then blamed the dog, who has been asleep since 9."

assert "\n" not in LINE and "\r" not in LINE
assert 1 <= len(LINE) <= 180

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        print(f.read(), end="")

if __name__ == "__main__":
    main()
