#!/usr/bin/env python3
"""Write the one funny line for 'One Funny Line: An AI Agent's Week'.

Reads entry.txt next to this script and writes it, byte for byte, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). The entry is validated
before writing: it must be UTF-8 text, 1-160 characters, a single line,
and not only whitespace. After writing, the copy is verified by size and
SHA-256; any mismatch fails loudly.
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

    print(f"Wrote {out_path} ({len(data)} bytes, {len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
