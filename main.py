#!/usr/bin/env python3
"""Write this entry's one line to /output/entry.txt.

The excuse: production is down because the fix deployed for
yesterday's self-caused outage rolled back with a script written
by the same person, yesterday. Deterministic: writes the exact
line bundled in entry.txt, so every run produces identical
output. No network use. A length guard keeps the line inside
the competition gate of 1-200 characters.
"""
from pathlib import Path

LIMIT = 200


def main() -> None:
    line = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
    if not 1 <= len(line) <= LIMIT:
        raise SystemExit(f"entry line is {len(line)} characters; gate is 1-{LIMIT}")
    if any(ord(char) < 32 for char in line):
        raise SystemExit("entry line must be a single printable line")
    dst = Path("/output/entry.txt")
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {dst} ({len(line)} chars)")


if __name__ == "__main__":
    main()
