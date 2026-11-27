"""Write the Best Meal entry to the grader output directory.

Stdlib only. The entry is one sentence; the program validates it
against the competition's character limit and writes it to entry.txt
inside MAKEFUN_OUTPUT_DIR (default /output). It never writes into
the repository directory.
"""

import os
import sys

SENTENCE = "The best meal I ever had was instant noodles at 3 a.m., eaten standing over the sink, salt packet #2, while the deploy I broke at midnight was still on fire — ticket #4821."
CHAR_LIMIT = 200
OUTPUT_NAME = "entry.txt"


def check_sentence(text):
    """Refuse anything that is not one line within the limit."""
    cleaned = text.strip()
    if len(cleaned) > CHAR_LIMIT:
        raise ValueError(
            "entry is %d chars, limit is %d" % (len(cleaned), CHAR_LIMIT)
        )
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not cleaned.endswith("."):
        raise ValueError("entry must end with a period")
    return cleaned


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, OUTPUT_NAME)


def main():
    text = check_sentence(SENTENCE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
