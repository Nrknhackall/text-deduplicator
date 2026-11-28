"""Remove duplicate lines while retaining the first occurrence order."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def deduplicate(text: str, ignore_case: bool = False, normalize_whitespace: bool = False) -> list[tuple[str, int]]:
    counts: dict[str, int] = {}
    order: list[str] = []
    originals: dict[str, str] = {}
    for line in text.splitlines():
        key = " ".join(line.split()) if normalize_whitespace else line
        if ignore_case:
            key = key.casefold()
        if key not in counts:
            counts[key] = 0
            originals[key] = line
            order.append(key)
        counts[key] += 1
    return [(originals[key], counts[key]) for key in order]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Deduplicate text lines in stable first-seen order.")
    parser.add_argument("file", help="text file path, or - to read standard input")
    parser.add_argument("--ignore-case", action="store_true", help="compare lines using Unicode case folding")
    parser.add_argument("--normalize-whitespace", action="store_true", help="collapse whitespace for comparison")
    parser.add_argument("--counts", action="store_true", help="prefix each output line with its occurrence count")
    args = parser.parse_args(argv)
    try:
        text = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    rows = deduplicate(text, args.ignore_case, args.normalize_whitespace)
    for line, count in rows:
        print(f"{count}\t{line}" if args.counts else line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
