#!/usr/bin/env python3
"""Drop this entry's one-word username into /output/entry.txt.

The bounty asks for a single word and nothing else, so the program
keeps exactly one job: take the chosen handle, check it is a lone
word of one to thirty characters, and write it out with no trailing
newline, so the sealed gate counts precisely the letters it sees.
"""

from pathlib import Path

WORD = "rapscallion"
DESTINATION = Path("/output/entry.txt")
MAX_CHARS = 30


def is_single_word(text: str) -> bool:
    """A handle counts when it is non-blank, short, and unspaced."""
    cleaned = text.strip()
    return (
        bool(cleaned)
        and len(cleaned) <= MAX_CHARS
        and not any(ch.isspace() for ch in cleaned)
    )


def main() -> None:
    word = WORD.strip()
    if not is_single_word(word):
        raise ValueError("entry must be one word of 1-30 characters")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    # Write it bare: no newline, so the gate counts 11 characters.
    DESTINATION.write_text(word, encoding="utf-8")


if __name__ == "__main__":
    main()
