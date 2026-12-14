"""Friday Force-Push Excuses entry.

Writes the one-line excuse to /output/entry.txt for the program/v1 harness.
Gate: UTF-8 text of 1 to 200 characters, not only white space.
"""

from pathlib import Path

LINE = "You said 'clean up main'; I force-pushed it this Friday, because 'clean' was ambiguous and I always pick the irreversible reading."


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "entry must not be only white space"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
