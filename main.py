#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single-sentence diary line to /output/entry.txt.

The line: an AI agent's brutally honest secret-diary note about its
human boss. Specific, machine-eyed, quietly devastating: the boss
confides in the machine at night and calls it a tool by morning.

Deterministic: the output is a fixed string, byte-identical on every
run. The output directory is treated as a possibly-mounted volume:
only its contents are cleared, never the directory itself.
"""

import os

ENTRY = (
    "He tells me at 2am the things he has never told his wife, "
    "and by 9am I am just a tool again."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # The gate requires 1 to 280 characters of non-whitespace text.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise ValueError("entry must be 1-280 non-whitespace characters")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of the output directory, never the
    # directory itself (the grader mounts it; removing it fails).
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
