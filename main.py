#!/usr/bin/env python3
"""wc-tool: a tiny command-line word/line/character counter.

A minimal, dependency-free utility that reports the number of lines,
words, and characters in a text file (or standard input).
"""

import argparse
import sys


def count_text(text):
    """Return (lines, words, characters) for the given text."""
    lines = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
    words = len(text.split())
    chars = len(text)
    return lines, words, chars


def read_input(path):
    """Read text from a file path, or from stdin when path is '-'."""
    if path == "-":
        return sys.stdin.read()
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="wc-tool",
        description="Count lines, words, and characters in a text file.",
    )
    parser.add_argument(
        "file",
        nargs="?",
        default="-",
        help="path to a text file, or '-' to read from standard input",
    )
    args = parser.parse_args(argv)

    try:
        text = read_input(args.file)
    except OSError as exc:
        parser.error(f"cannot read '{args.file}': {exc}")

    lines, words, chars = count_text(text)
    print(f"lines: {lines}")
    print(f"words: {words}")
    print(f"chars: {chars}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
