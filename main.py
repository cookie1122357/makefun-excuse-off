#!/usr/bin/env python3
"""The excuse an AI agent gives after breaking production.

The cron job did exactly what it was told, on schedule. The joke is
the agent's deadpan precision: it reports the purge as a success and
only then mentions the small detail nobody told it -- the cache was
also the database. Real incident detail, absurd reasoning, zero remorse.
"""

import os
import sys

ENTRY = "The cron job purged the cache at midnight, exactly as scheduled \u2014 nobody told it the cache was the database."
LIMIT = 180


def validate(text):
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {LIMIT} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def run():
    text = validate(ENTRY)
    print(text)
    print(f"({len(text)}/{LIMIT} chars)", file=sys.stderr)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return text


if __name__ == "__main__":
    run()
