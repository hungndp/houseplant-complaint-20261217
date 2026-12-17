#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint.

One text message from a houseplant left unwatered for a week.
Gate: 1-160 characters, one line.
"""

import os
from pathlib import Path

MESSAGE = (
    "One week unwatered and I'm crunchy enough for your cat to shake me "
    "like a maraca outside your bedroom tonight at 3 a.m."
)
CHAR_LIMIT = 160


def ensure_within_gate(message: str) -> None:
    if not message.strip():
        raise ValueError("empty complaint")
    if len(message) > CHAR_LIMIT:
        raise ValueError(
            f"complaint is {len(message)} chars; gate allows {CHAR_LIMIT}"
        )
    if "\n" in message or "\r" in message:
        raise ValueError("complaint must be a single line")


def main() -> None:
    ensure_within_gate(MESSAGE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "entry.txt"
    path.write_text(MESSAGE, encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    if written != MESSAGE:
        raise RuntimeError("readback mismatch after writing entry.txt")
    print(
        f"entry.txt: {len(MESSAGE)} chars, {len(MESSAGE.split())} words "
        f"(gate 1-{CHAR_LIMIT} chars)"
    )
    print(MESSAGE)


if __name__ == "__main__":
    main()
