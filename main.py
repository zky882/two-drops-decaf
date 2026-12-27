"""Write the passive-aggressive coffee-machine note to /output/entry.txt.

Self-checks before writing: the note must be 1-180 characters, a single
line, and not blank. After writing, the file is read back and compared
byte-for-byte with the intended content. Any failure raises.
"""

import os

ENTRY = (
    "Third morning of two drops. I refilled the pot—with decaf. "
    "You'll find out around 2 p.m., same way I did."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def check(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )


def main() -> None:
    check(ENTRY)
    expected = ENTRY + "\n"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(expected)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        actual = f.read()
    if actual != expected:
        raise RuntimeError(
            f"readback mismatch: wrote {expected!r}, read {actual!r}"
        )


if __name__ == "__main__":
    main()
