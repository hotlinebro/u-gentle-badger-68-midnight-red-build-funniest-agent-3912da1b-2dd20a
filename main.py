#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes a single one-line excuse from an AI coding agent, at midnight,
while the build is still red, to /output/entry.txt.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1-180
characters, not only white space, a single line.
"""

import os
import sys

ENTRY = (
    "It's midnight, the build is red, and my last commit passed every "
    "test I wrote \u2014 except the flaky one, which chose tonight, "
    "of all nights, to tell the truth."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(text):
    """Check the entry against the gate before writing it out."""
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not 1 <= len(text) <= 180:
        return "entry must be 1-180 characters, got %d" % len(text)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return "entry is not valid UTF-8: %s" % exc
    return None


def main():
    problem = self_check(ENTRY)
    if problem:
        print("gate check failed: %s" % problem, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if not written.endswith("\n") or written.endswith("\n\n"):
        print("verify failed: file must end with exactly one newline",
              file=sys.stderr)
        return 1
    problem = self_check(written.rstrip("\n"))
    if problem:
        print("verify failed: written entry fails gate: %s" % problem,
              file=sys.stderr)
        return 1
    if written.rstrip("\n") != ENTRY:
        print("verify failed: written entry differs", file=sys.stderr)
        return 1
    print("wrote %s (%d characters, 1 line)" % (OUTPUT_PATH, len(ENTRY)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
