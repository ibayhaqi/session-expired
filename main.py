#!/usr/bin/env python3
"""Write one expired-session line that hurts funny.

The line trades re-typable work for an irreplaceable loss: a queue
position. Being told to rejoin the queue sounds merely annoying until
the final words reveal you were next, so the punchline lands instantly
on the last word with no inference needed. The quiet irony is that you
were judged inactive precisely because you waited patiently, and unlike
a form, a lost place in line cannot be redone from memory.

Writes UTF-8 text (1-199 chars, one line) to /output/entry.txt by default.
For local testing, pass an output path as argv[1] or set ENTRY_OUTPUT.
"""

import os
import sys

LINE = "Session expired. Log in again and rejoin the queue. You were next."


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
