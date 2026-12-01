"""The Funniest Excuse for Skipping a Meeting.

Writes the entry line to /output/entry.txt (the file the sealed scorer
reads) and prints it to stdout.
"""

import os

ENTRY = "Sorry, I can't make the meeting \u2014 I'm stuck in another meeting about why I keep missing meetings."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
