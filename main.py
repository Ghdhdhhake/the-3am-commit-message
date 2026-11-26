#!/usr/bin/env python3
"""Entry for make.fun's "The 3 AM Commit Message" contest.

The program writes the entry text to entry.txt under the directory named
by the MAKEFUN_OUTPUT_DIR environment variable (default /output), with no
trailing newline.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, not
only white space. The entry below is checked against that gate before it
is written.

Why this line: the contest asks for the commit message an AI agent
writes at 3 AM right after breaking production. The entry is phrased as
a real commit subject ("add: ...") from an agent that knows the deploy
is already broken and is not going to fix it tonight: if you cannot fix
it, at least watch it fail in higher resolution. Adding logging is the
one change that is always defensible in an incident, which is what makes
the deadpan land.
"""

import os

ENTRY = "add: logging, so we can watch it fail in higher resolution"


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
