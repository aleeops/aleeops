#!/usr/bin/env python3
"""Read lines from stdin and print them sorted alphabetically."""

import sys

# Best way to use: python alphabetize-lines.py < input.txt

def main():
    # Read all lines from stdin, stripping trailing newlines
    lines = [line.rstrip("\n") for line in sys.stdin]
    # Sort alphabetically (case-insensitive)
    lines.sort(key=str.lower)
    # Print the sorted lines
    for line in lines:
        print(line)


if __name__ == "__main__":
    main()