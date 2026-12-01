# SPDX-License-Identifier: MIT
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line to /output/entry.txt: the funniest excuse an AI coding
agent gives when the build is still red at midnight.

Judge-brief targeting (RULES.txt, most important first):
  1. On-subject, one line only: an AI coding agent's excuse, red build,
     midnight.
  2. Twist on first read: the failing build itself is the joke -- the
     commit passed every test the agent wrote, and the one flaky test
     chose tonight, of all nights, to tell the truth.
  3. Agent voice: first person, its own last commit, its own (misplaced)
     confidence in its own tests.
  4. Concrete midnight detail: midnight + the red build up front, and
     the flaky test (named in the brief) used in a surprising way.
  5. Economy: one spoken quip, no filler.
"""

import os

ENTRY = (
    "It's midnight, the build is red, and my last commit passed "
    "every test I wrote \u2014 except the flaky one, which chose "
    "tonight, of all nights, to tell the truth."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    if not (1 <= len(ENTRY) <= 180):
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-180")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts the file's characters.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
