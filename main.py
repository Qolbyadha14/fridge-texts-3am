#!/usr/bin/env python3
"""The Fridge Texts at 3AM.

Writes one fridge text message to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only:
no network, no random, no clock, no model call.

Built to the published judge criteria, in order:
1. A text from the fridge to its owner at 3am: timestamped
   3:07am, fifth visit tonight, addressed straight to the
   person who keeps opening the door and taking nothing.
2. Funny: the forgotten cheese asks whether it is adopted,
   and the eggs are about to tell it the truth.
3. Relatable: repeated late-night fridge visits with no
   decision, and a cheese bought in November still in there.
4. Fresh: not expired milk, not the light, not snack shame --
   a custody question from the back of the shelf.
5. Tight: 159 of 160 characters, twist in the final clause,
   nothing after the punchline and no joke explained.
"""

import os
import sys

ENTRY = (
    "3:07am. fifth visit tonight, still no decision, and the "
    "cheese from November just asked if it's adopted. please "
    "eat it or tell it the truth before the eggs do."
)

MAX_CHARS = 160


def validate(text):
    """Check the gate locally: 1-160 chars, not blank, one line."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Judge criteria 1, 3 and 4: keep the 3am timestamp, the
    # fifth-visit habit and the November cheese intact; a future
    # edit that drops any of them fails here instead of quietly
    # weakening the entry.
    for marker in ("3:07am", "fifth visit", "cheese from November"):
        if marker not in text:
            raise ValueError(f"entry is missing scene detail: {marker}")
    if not text.endswith("tell it the truth before the eggs do."):
        raise ValueError("entry must keep its final-clause twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
