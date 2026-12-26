"""Count lines, words and characters in text files."""
import argparse
import os
import sys


def count(text: str) -> tuple[int, int, int]:
    """Return (lines, words, characters) for a string."""
    return len(text.splitlines()), len(text.split()), len(text)


def main(argv: list[str] | None = None) -> int:
    """Print the counts for each file given on the command line."""
    parser = argparse.ArgumentParser(description="Count lines, words and characters.")
    parser.add_argument("files", nargs="+", help="text files to count")
    args = parser.parse_args(argv)
    encoding = os.getenv("WORDCOUNT_ENCODING", "utf-8")
    for path in args.files:
        with open(path, encoding=encoding) as handle:
            lines, words, chars = count(handle.read())
        print(f"{path}: {lines} lines, {words} words, {chars} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
