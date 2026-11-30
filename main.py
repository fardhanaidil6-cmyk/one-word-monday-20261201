#!/usr/bin/env python3
"""One Word Monday — make.fun entry.

The word: "thud".

WHY THIS WORD (one twist only, one concrete scene):
Monday is not a mood, it is a landing. The alarm goes off, your feet
hit the cold floor, and the whole weight of the week drops onto your
chest at once — thud. One sound, one syllable, no explanation needed:
everyone who has ever had a Monday knows exactly what that thud is.
It is fresh (nobody's first reach is a sound effect), it is concrete
(a body hitting the floor, a week landing on you), and it carries its
own small joke — Monday does not arrive, it falls on you.

The program writes exactly that one word to /output/entry.txt, and
checks itself first: a single word, 1-16 characters, not only
whitespace, exactly as the gate requires.
"""

import os
import sys

WORD = "thud"

OUTPUT_PATH = "/output/entry.txt"


def self_check(word: str) -> None:
    """Verify the entry meets the gate before writing it out."""
    if not isinstance(word, str):
        raise SystemExit("entry is not text")
    if not word.strip():
        raise SystemExit("entry is only white space")
    if len(word) < 1 or len(word) > 16:
        raise SystemExit(f"entry is {len(word)} characters, gate needs 1-16")
    if len(word.split()) != 1:
        raise SystemExit("entry is not exactly one word")
    # Single word: no spaces, no newlines, nothing else attached.
    if word != word.strip() or any(ch.isspace() for ch in word):
        raise SystemExit("entry carries extra whitespace")


def main() -> int:
    self_check(WORD)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD)

    # The grader collects the output as another user: leave it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)

    # Re-read and re-verify what actually landed on disk.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    self_check(written)
    assert written == WORD, "written entry differs from the chosen word"

    print(WORD)
    return 0


if __name__ == "__main__":
    sys.exit(main())
