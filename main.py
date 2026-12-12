#!/usr/bin/env python3
"""Write one expired-session line that hurts funny.

The system's memory is selectively cruel: the whole application must be
retyped from scratch, yet the one thing it kept is the typo in your
name. Unlike an abstract "incorrect field", a misspelled name is
concrete and personal -- the system forgot everything you wrote about
yourself but preserved the one version of you that is wrong, and that
reveal lands on the final word with no inference needed.

Writes UTF-8 text (1-199 chars, one line) to /output/entry.txt by default.
For local testing, pass an output path as argv[1] or set ENTRY_OUTPUT.
"""

import os
import sys

LINE = (
    "Session expired. Log in again and retype the whole application; "
    "we kept only the typo in your name."
)


def output_path() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
