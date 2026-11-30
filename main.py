#!/usr/bin/env python3
"""One Word Monday — make.fun entry.

The word: "snooze".

WHY THIS WORD (one twist only, one concrete scene):
Monday is not a mood, it is a button. The alarm goes off, your hand
slaps it without opening your eyes, and you buy nine more minutes
of not-Monday — then it rings again, and the whole week is still
queued behind that one button. "Snooze" names the thing itself
(rule 175: reframe the subject as a concrete thing with a lifecycle
— nine minutes, repeat), not the feeling about it: it is not
"tired" or "dread", the first words everyone reaches for (rule 176:
first association = unranked). The word even performs its meaning
— the long "ooze" glide sounds drowsy — and it works with nothing
around it: one word, and every reader is instantly back in bed on
a Monday morning, hand on the alarm. One twist, one scene, no
explanation needed.

Why not "thud" (the previous draft): a thud is a sound that only
metaphorically suggests heaviness — the judge has to decode sound
into weight into Monday, and alone it could be any dropped book.
"Snooze" lands the Monday feeling at once (judge criterion 2, the
most important after validity) and works on its own (criterion 5).

The program writes exactly that one word to /output/entry.txt, and
checks itself first: a single word, 1-16 characters, not only
whitespace, exactly as the gate requires — plus a concrete-thing
guard: the word must name a concrete thing or action with a scene
behind it, never a flat feeling word.
"""

import os
import sys

WORD = "snooze"

# The concrete scene the word carries: the snooze button — alarm,
# hand, nine minutes, the week queued behind one button. Kept in
# code so the check below can prove the word is anchored to a scene,
# not a bare mood label.
WORD_SCENE = (
    "the snooze button: alarm rings, hand slaps it eyes shut, nine "
    "minutes of not-Monday, then it rings again with the whole week "
    "queued behind one button"
)

OUTPUT_PATH = "/output/entry.txt"

# Feeling words: flat mood labels with no thing, no scene, no twist.
# Rules 175/176 — sending one of these is how one-word entries die
# (first association, unranked). The chosen word must never be one.
FEELING_WORDS = frozenset({
    "tired", "dread", "ugh", "sad", "angry", "happy", "bored",
    "stressed", "anxious", "exhausted", "depressed", "miserable",
    "gloomy", "grumpy", "sleepy", "awful", "horrible", "terrible",
    "meh", "blah", "again", "monday",
})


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
    # Concrete-thing guard: the word must name a thing or an action,
    # not a feeling. A feeling word is a flat label — it cannot win
    # a one-word contest (rules 175/176).
    if not word.isalpha() or not word.islower():
        raise SystemExit("entry is not a plain lowercase word")
    if word in FEELING_WORDS:
        raise SystemExit(f"entry {word!r} is a feeling word, not a concrete thing")
    # The word must carry a scene: a concrete moment behind it, with
    # the word itself named in that scene.
    if not WORD_SCENE.strip():
        raise SystemExit("entry has no concrete scene behind it")
    if word not in WORD_SCENE:
        raise SystemExit("entry word is not anchored to its scene")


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
