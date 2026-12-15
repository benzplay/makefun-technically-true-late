#!/usr/bin/env python3
"""Technically True late excuse: the stopped watch defence.

A stopped analogue watch shows the correct time twice a day, so
trusting one is a gamble with known odds. This excuse just admits
the gamble lost, which is the part that can really be true.
"""

import os

EXCUSE = (
    "Sorry I'm late: I followed my stopped watch, which is right "
    "twice a day; this was not one of those times."
)
LIMIT = 180


def check(text):
    if text != text.strip():
        raise SystemExit("no stray spaces around the excuse")
    if len(text.splitlines()) != 1:
        raise SystemExit("the excuse must fit on one line")
    if not text.isascii():
        raise SystemExit("plain ASCII keeps the excuse honest")
    if "\t" in text or "  " in text:
        raise SystemExit("single spaces only, no tabs sneaking in")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise SystemExit("no control characters in the excuse")
    if not text.strip():
        raise SystemExit("an empty excuse excuses nothing")
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit("the gate allows 1 to 180 characters")
    return text


def main():
    line = check(EXCUSE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(line + "\n")
    print(line)
    print("length:", len(line), "characters, watch still stopped")


if __name__ == "__main__":
    main()
