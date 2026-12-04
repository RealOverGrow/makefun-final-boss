#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry.

Writes one short, original final-boss name to /output/entry.txt:
a single name, one to three words, nothing else.
"""

import os
import sys

# The boss name: three words, spoken like a sentence passed on the last
# encounter. A verdict is final by definition — there is no appeal, no
# second fight, no next phase. That is what makes it land as a last boss.
BOSS_NAME = "The Last Verdict"


def main() -> int:
    # Gate: the entry must be UTF-8 text of 1 to 60 characters, not only
    # whitespace, and one to three words with nothing else.
    if not (1 <= len(BOSS_NAME) <= 60) or not BOSS_NAME.strip():
        raise ValueError("boss name fails the 1-60 character gate")
    if not (1 <= len(BOSS_NAME.split()) <= 3):
        raise ValueError("boss name must be one to three words")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(BOSS_NAME + "\n")
    print(f"Wrote {path}: {BOSS_NAME!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
