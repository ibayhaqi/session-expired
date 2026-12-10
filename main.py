#!/usr/bin/env python3
"""Write one expired-session line that hurts funny.

The line gives the notice a bureaucrat's voice and a selective memory:
forty fields must be redone from memory, while the system retained the
one incorrect field. The setup is about effort, so the retention twist
lands unannounced on the final words; the sting is the wince of anyone
who has ever refilled a long form from scratch.

Writes UTF-8 text (1-199 chars, one line) to /output/entry.txt by default.
For local testing, pass an output path as argv[1] or set ENTRY_OUTPUT.
"""

import os
import sys

LINE = (
    "Session expired. Log in again and redo forty fields from memory; "
    "we retained the incorrect one."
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
