#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — MakeFun program entry.

Writes one short SOL price call for tomorrow (5 Dec 2026) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python standard library only. No network, no secrets, no input files.
The call text is fixed in this file; the program only validates it
against the competition gate and writes it out.
"""

import os
import re
import sys

ENTRY_TEXT = (
    "SOL closes tomorrow at $67.50: the quantum-panic flush to $62.35 found "
    "buyers, NFP tonight caps the bounce as risk stays cautious, and $66.59 "
    "is the line \u2014 a close below it breaks the recovery and the call is wrong."
)

MIN_CHARS = 1
MAX_CHARS = 300


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not isinstance(text, str):
        raise ValueError("entry text must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    # A sharp call must be falsifiable: it needs a concrete dollar price
    # ("$" followed by digits) and an explicit invalidation marker, so a
    # vague prediction can never be written out as an entry.
    if not re.search(r"\$\d", text):
        raise ValueError("entry must contain a dollar price ('$' followed by digits)")
    if not re.search(r"\b(wrong|invalid|breaks)\b", text, re.IGNORECASE):
        raise ValueError(
            "entry must state an invalidation condition "
            "('wrong', 'invalid' or 'breaks')"
        )


def main() -> int:
    validate(ENTRY_TEXT)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)

    # Round-trip validation: the file must contain exactly the intended text.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY_TEXT:
        raise ValueError("round-trip check failed: file content != intended text")
    validate(written)

    print(f"Wrote {path} ({len(ENTRY_TEXT)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
