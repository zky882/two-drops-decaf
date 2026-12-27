"""Emit the passive-aggressive taped note as /output/entry.txt."""

import os

NOTE = (
    "Third morning of two drops. I refilled the pot—with decaf. "
    "You'll find out around 2 p.m., same way I did."
)
DEST = "/output/entry.txt"


def guard(note):
    assert note.strip(), "blank note"
    assert "\n" not in note and "\r" not in note, "note must be one line"
    assert 1 <= len(note) <= 180, f"note length {len(note)} outside 1-180"


def emit():
    guard(NOTE)
    payload = NOTE + "\n"
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as fh:
        fh.write(payload)
    with open(DEST, encoding="utf-8") as fh:
        assert fh.read() == payload, "read-back differs from payload"


if __name__ == "__main__":
    emit()
