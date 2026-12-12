#!/usr/bin/env python3
"""Checks for the session-expired entry program (no pytest needed)."""

import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run_and_read() -> str:
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "nested", "entry.txt")
        subprocess.run(
            [sys.executable, os.path.join(ROOT, "main.py"), out],
            check=True,
        )
        with open(out, "rb") as f:
            raw = f.read()
        return raw.decode("utf-8")  # raises if not valid UTF-8


def main() -> int:
    text = run_and_read()
    failures = []

    if not (1 <= len(text) <= 199):
        failures.append(f"length {len(text)} not in 1..199")

    if not text.strip():
        failures.append("output is only whitespace")

    if text.strip() != text:
        failures.append("output has leading/trailing whitespace")

    if "\n" in text or "\r" in text:
        failures.append("output is not exactly one line")

    lowered = text.lower()
    for keyword in ("session expired", "log in again"):
        if keyword not in lowered:
            failures.append(f"missing notice element: {keyword}")

    if not text.endswith("the typo in your name."):
        failures.append("punchline does not land on the final words")

    if failures:
        for f in failures:
            print(f"FAIL: {f}")
        return 1
    print(f"PASS: {len(text)} chars, one line, UTF-8, within 199-char gate")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
