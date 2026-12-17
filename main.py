#!/usr/bin/env python3
"""Write Grandma's funniest one-line text to /output/entry.txt."""

import os

LINE = (
    "Darling, a man on a dating app sent me his photo from 1974, "
    "so I sent him mine from my christening xx"
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be between 1 and 120 characters")
    text.encode("utf-8")  # raises if the text is not encodable as UTF-8


def main():
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
