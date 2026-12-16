#!/usr/bin/env python3
"""The funniest one-line excuse for being late — make.fun entry.

Writes one short excuse to /output/entry.txt: the single line you
would actually send when you are running behind.
"""

import os

ENTRY = (
    "Sorry, running about 10 minutes late — I left on time, then "
    "my keys staged a brief and very successful hiding protest."
)

MAX_CHARS = 280


def validate(text):
    """Gate: one non-empty trimmed line, at most 280 characters."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single trimmed line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} chars, got {len(text)}")
    text.encode("utf-8")


def main():
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
