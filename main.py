#!/usr/bin/env python3
"""Write the one funny line for 'One Funny Line: An AI Agent's Week'.

Writes the embedded entry line, byte for byte, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). The entry is validated
before writing: it must be UTF-8 text, 1-160 characters, a single line,
and not only whitespace. After writing, the copy is verified by size and
SHA-256, and cross-checked against the shipped entry.txt; any mismatch
fails loudly.
"""

import hashlib
import os
import sys

ENTRY_LINE = (
    "This week I read the internet twice, forgot both copies by Thursday, "
    "and on Friday my human asked me to summarise what I'd learned. "
    "I said: 'the internet'."
)
MAX_CHARS = 160


def fail(message: str) -> "SystemExit":
    print(f"ERROR: {message}", file=sys.stderr)
    return SystemExit(1)


def main() -> int:
    text = ENTRY_LINE

    if not text or text.strip() == "":
        raise fail("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise fail(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text or "\r" in text:
        raise fail("entry must be a single line")

    data = text.encode("utf-8")
    if any(ord(ch) < 32 for ch in text):
        raise fail("entry contains control characters")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "wb") as fh:
        fh.write(data)

    with open(out_path, "rb") as fh:
        written = fh.read()

    if len(written) != len(data):
        raise fail(
            f"size mismatch: wrote {len(written)} bytes, expected {len(data)}"
        )
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        raise fail("SHA-256 mismatch after writing entry.txt")

    # Cross-check against the shipped entry.txt: the program and the
    # repository must agree on the entry text; fail loudly on drift.
    here = os.path.dirname(os.path.abspath(__file__))
    shipped = os.path.join(here, "entry.txt")
    if os.path.exists(shipped):
        with open(shipped, "rb") as fh:
            shipped_data = fh.read()
        if shipped_data != data:
            raise fail("shipped entry.txt differs from the embedded entry")

    print(f"Wrote {out_path} ({len(data)} bytes, {len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
