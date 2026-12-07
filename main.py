#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes one line (1-200 chars) to /output/entry.txt: the funniest reason
an AI agent gives for opening 47 browser tabs to fix a single typo.
"""

import os

ENTRY = (
    "I opened 47 tabs to fix one typo because I put the fix to a vote, "
    "and the typo won 24 to 23."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
