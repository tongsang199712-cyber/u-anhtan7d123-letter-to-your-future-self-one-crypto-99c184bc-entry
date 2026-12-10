#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a single short letter to /output/entry.txt.
Gate: UTF-8 text, 1-500 chars, not only whitespace.
"""

import os

ENTRY = (
    "Dear future me \u2014 remember the night you panic-sold at the bottom "
    "after three red candles, then woke up to the recovery you had already missed. "
    "The lesson was never timing; it was that fear decides faster than sense. "
    "So hold the plan you wrote calmly, not the one panic wrote at 3 a.m. \u2014 "
    "your future self will thank you."
)


def main() -> None:
    # Validate the gate before writing.
    if not isinstance(ENTRY, str) or not (1 <= len(ENTRY) <= 500):
        raise ValueError(f"entry length {len(ENTRY)} is outside 1-500 chars")
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    ENTRY.encode("utf-8")  # must be valid UTF-8

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)  # no trailing newline

    # Re-read and verify byte-for-byte.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("verification failed: file content differs from entry")
    if not (1 <= len(written) <= 500) or not written.strip():
        raise ValueError("verification failed: gate check on written file")

    print(f"Wrote {out_path} ({len(written)} chars)")
    print(written)


if __name__ == "__main__":
    main()
