#!/usr/bin/env python3
"""Lox interpreter - tokenize command for Build your own Interpreter."""

import sys

from app.scanner import Scanner


def main() -> None:
    if len(sys.argv) < 3:
        print("Usage: ./your_program.sh tokenize <filename>", file=sys.stderr)
        sys.exit(1)

    command = sys.argv[1]
    filename = sys.argv[2]

    if command != "tokenize":
        print(f"Unknown command: {command}", file=sys.stderr)
        sys.exit(1)

    with open(filename) as f:
        source = f.read()

    scanner = Scanner(source)
    scanner.scan()

    for err in scanner.errors:
        print(err, file=sys.stderr)

    for token in scanner.tokens:
        print(token.format_for_output())

    if scanner.errors:
        sys.exit(65)


if __name__ == "__main__":
    main()
