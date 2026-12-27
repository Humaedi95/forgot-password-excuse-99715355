"""Forgot Your Password Again: The One-Line Excuse.

Writes one funny excuse line to /output/entry.txt.
"""

import os

# Joke structure: a specific personal detail (the ex's birthday, March 14)
# sets up a believable password, then the twist reframes forgetting it as
# the brain archiving that date under "trauma: do not open."
LINE = (
    "It was my ex's birthday, March 14 — but since the breakup my "
    "brain moved it to a folder labeled 'trauma: do not open.'"
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
