"""Offline text pattern checker. Reports locations and categories, not values."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

PATTERNS = {
    "CPF-like": re.compile(r"(?<!\d)\d{3}\.\d{3}\.\d{3}-\d{2}(?!\d)"),
    "CNPJ-like": re.compile(r"(?<!\d)\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}(?!\d)"),
    "CNJ-case-like": re.compile(r"(?<!\d)\d{7}-\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}(?!\d)"),
    "email": re.compile(r"(?<![\w.])[^\s@]+@[^\s@]+\.[a-zA-Z]{2,}"),
    "Brazil-phone-like": re.compile(r"(?<!\d)\(\d{2}\)\s*\d{4,5}-\d{4}(?!\d)"),
}

def scan(text: str) -> list[tuple[int, str]]:
    """Return one category per matching line; never include matching text."""
    return [(number, label)
            for number, line in enumerate(text.splitlines(), 1)
            for label, pattern in PATTERNS.items()
            if pattern.search(line)]

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+", help="Plain UTF-8 text files")
    args = parser.parse_args(argv)
    detected = False
    for path in args.files:
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            print(f"Unable to read input file: {path.name}", file=sys.stderr)
            return 2
        results = scan(text)
        for line, label in results:
            print(f"{path.name}:{line}: {label}")
        detected |= bool(results)
    if not detected:
        print("No configured patterns found. Human review remains necessary.")
    return int(detected)

if __name__ == "__main__":
    raise SystemExit(main())
