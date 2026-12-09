"""Best Excuse Wins entry.

Writes exactly one file, entry.txt, containing a single 99-character
excuse line.
"""

import os

ENTRY = "I was ready on time, but my Wi-Fi took a mental health day and left me alone with a spinning wheel."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
