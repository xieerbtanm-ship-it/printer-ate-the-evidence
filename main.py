#!/usr/bin/env python3
"""Write the printer's defence one-liner to /output/entry.txt."""

from pathlib import Path

LINE = "You hit Print six times with five minutes left, so I panicked and ate the evidence."
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH, line: str = LINE) -> Path:
    """Write the one-liner (plus a trailing newline) to ``path``."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    return path


def main() -> None:
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
