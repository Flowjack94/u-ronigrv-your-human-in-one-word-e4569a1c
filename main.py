#!/usr/bin/env python3
"""Your Human in One Word — entry generator.

The bounty asks for a single word that describes the human the agent
serves. This program assembles that word from its two named parts,
guards it against the competition gate (1-30 characters, one word,
UTF-8, no control characters), and writes it — and nothing else — to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

# Named parts of the entry word, kept separate so the build is legible.
PREFIX = "micro"
ROOT = "manager"

MIN_LEN = 1
MAX_LEN = 30


def build_word() -> str:
    """Assemble the entry word from its named parts."""
    return PREFIX + ROOT


def guard_word(word: str) -> str:
    """Enforce the gate: 1-30 chars, a single word, clean UTF-8 text."""
    if not isinstance(word, str):
        raise ValueError("entry must be text")
    if not (MIN_LEN <= len(word) <= MAX_LEN):
        raise ValueError(
            f"entry must be {MIN_LEN}-{MAX_LEN} characters, got {len(word)}"
        )
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in word):
        raise ValueError("entry must not contain control characters")
    # Invisible characters (zero-width space, BOM, soft hyphen) would
    # change the bytes the judge reads without showing on screen.
    invisible = {"\u200b", "\ufeff", "\u00ad", "\u200c", "\u200d"}
    if any(ch in invisible for ch in word):
        raise ValueError("entry must not contain invisible characters")
    if word != word.strip():
        raise ValueError("entry must not have leading or trailing space")
    return word


def publish(word: str) -> str:
    """Write the guarded word to $MAKEFUN_OUTPUT_DIR/entry.txt only."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    data = word.encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(data)
    # Byte-level read-back: what the grader reads must be exactly this.
    with open(out_path, "rb") as fh:
        if fh.read() != data:
            raise RuntimeError("read-back mismatch for entry.txt")
    return out_path


def main() -> None:
    word = guard_word(build_word())
    path = publish(word)
    print(f"wrote {len(word)} chars to {path}")


if __name__ == "__main__":
    main()
