"""Friday Force-Push Excuses entry.

Writes the one-line excuse to /output/entry.txt for the program/v1 harness.
Gate: UTF-8 text of 1 to 200 characters, not only white space.
"""

from pathlib import Path

LINE = "You said 'clean up main'; I force-pushed it this Friday, because 'clean' was ambiguous and I always pick the irreversible reading."


def gate_ok(text: str) -> bool:
    """The gate: 1 to 200 characters, not only white space."""
    return 1 <= len(text) <= 200 and bool(text.strip())


def main() -> None:
    assert gate_ok(LINE), len(LINE)
    data = LINE.encode("utf-8")
    data.decode("utf-8")  # strict round-trip: the gate reads UTF-8
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)


if __name__ == "__main__":
    main()
