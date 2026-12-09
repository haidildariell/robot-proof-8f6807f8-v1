"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one single sentence (20 words) proving the writer is human
to /output/entry.txt. Python standard library only, deterministic,
no network access.
"""

import os

ENTRY_TEXT = (
    "I have stubbed my left pinky toe on the same table leg 40 times "
    "and still haven't moved the table."
)

MAX_WORDS = 25


def word_count(text):
    return len(text.split())


def is_single_sentence(text):
    stripped = text.strip()
    if not stripped:
        return False
    # Exactly one sentence-ending mark, at the very end.
    terminators = sum(stripped.count(mark) for mark in (".", "!", "?"))
    return terminators == 1 and stripped[-1] in (".", "!", "?")


def check_length(text):
    assert 1 <= len(text) <= 250, "entry must be 1-250 characters"
    assert text.strip() == text, "entry must not have leading/trailing space"


def check_sentence_shape(text):
    assert is_single_sentence(text), "entry must be exactly one sentence"


def validate(text):
    check_length(text)
    words = word_count(text)
    assert words <= MAX_WORDS, "entry exceeds 25 words: %d" % words
    check_sentence_shape(text)
    return words


def main():
    words = validate(ENTRY_TEXT)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT + "\n")
    print("wrote %s (%d words, 1 sentence)" % (output_path, words))


if __name__ == "__main__":
    main()
