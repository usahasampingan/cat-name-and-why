#!/usr/bin/env python3
"""Write the cat-name entry to /output/entry.txt.

The entry is one plain-text line: the cat's name and the real reason
behind it. Before writing, this program checks the line against the
competition gate: 1 to 280 characters, not only white space, a single
line, and plain ASCII text.
"""

import os

ENTRY_LINE = (
    "Password, because the first time he walked across my keyboard "
    "he typed a string so random we made it the Wi-Fi password."
)

CHAR_LIMIT = 280
OUTPUT_PATH = "/output/entry.txt"


def entry_is_valid(line: str) -> bool:
    """Return True when the line passes every part of the gate."""
    if not isinstance(line, str):
        return False
    if not line or not line.strip():
        return False
    if len(line) > CHAR_LIMIT:
        return False
    if "\n" in line or "\r" in line:
        return False
    try:
        line.encode("ascii")
    except UnicodeEncodeError:
        return False
    return True


def main() -> None:
    if not entry_is_valid(ENTRY_LINE):
        raise SystemExit("entry fails the gate; refusing to write output")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    written = open(OUTPUT_PATH, encoding="utf-8").read()
    if written != ENTRY_LINE:
        raise SystemExit("verification failed: output does not match entry")
    print(f"wrote {len(ENTRY_LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
