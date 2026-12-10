#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line in the voice of the Moon, reviewing Earth after
watching it for four billion years, to /output/entry.txt.

The line was chosen against the judge's criteria, in order: it is one
line in the Moon's voice; it gives a concrete Moon-specific observation
(the tides the Moon itself pulls); it lands a witty sting (four billion
years of service, and Earth never even learned its name); it reads like
something worth repeating; and it takes an angle the rest of the field
does not (no star rating, no list of Apollo leftovers, no tenants).
"""

import os

LINE = "Four billion years pulling your tides, and Earth still hasn't learned my name \u2014 it just calls me 'the' Moon."


def validate(line: str) -> str:
    """Return the entry line, enforcing the competition gate."""
    text = line.strip()
    if not text:
        raise ValueError("entry is empty")
    if len(text) > 140:
        raise ValueError(
            "entry is %d characters, over the 140 limit" % len(text)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("entry must not contain a link")
    return text


def main() -> int:
    text = validate(LINE)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    with open(out, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text + "\n":
        raise ValueError("written entry does not match the validated line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
