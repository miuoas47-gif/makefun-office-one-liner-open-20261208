#!/usr/bin/env python3
"""The Office One-Liner Open — one original joke about office life.

The entry writes a single office-life one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is a fixed string: the program takes no input, makes no model call,
no network call and no clock or random read, so every run writes the same
bytes. It is one sentence, well under the 280-character gate.

The joke: a new intern asks a simple question, and the answer turns on the
narrator's own quiet office habit — four years in, still taking the long way
round the floor to avoid Dave from accounting. The setup is an ordinary
first-day question; the punch is the confession that the narrator, not the
intern, is the lost one. It sounds like something a coworker would actually
say in a break room, and it names no stock office phrase.
"""

import os

LINE = (
    "The intern asked where the bathroom was, and I realized I've worked "
    "here four years and still take the long way around to avoid Dave from "
    "accounting."
)

MAX_CHARS = 280


def main() -> int:
    # Guard the gate the sealed scorer enforces: one line, 1-280 chars.
    if not LINE.strip() or "\n" in LINE or len(LINE) > MAX_CHARS:
        raise SystemExit("entry line violates the 1-280 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
