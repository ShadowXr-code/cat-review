#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to $MAKEFUN_OUTPUT_DIR/entry.txt.

The review is about 20 words and inside the competition's 1-130
character gate. It is deterministic: every run writes the same text.
"""
import os
import sys

REVIEW = (
    "One star. He took my sunny chair, then muted me on a video call "
    "for doing my job on his keyboard."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    text = REVIEW
    if not (1 <= len(text) <= 130) or not text.strip():
        print("review fails the 1-130 character gate", file=sys.stderr)
        return 1
    words = text.split()
    if not (15 <= len(words) <= 25):
        print(f"review is {len(words)} words, expected about 20", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
