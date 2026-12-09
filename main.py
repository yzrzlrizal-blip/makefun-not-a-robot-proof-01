#!/usr/bin/env python3
"""Not a Robot: the one-line proof of humanity.

The entry is a single sentence, at most 25 words, that could only come
from a person: a morning spent apologizing to furniture and machines
that never apologized back. The program writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt after checking it is exactly one
sentence, within the word limit, and 1-250 characters of UTF-8 text.
"""

import os
import sys

LINE = (
    "I have apologized out loud to an empty chair, a Roomba, and a "
    "vending machine that ate my coins, all before breakfast."
)

WORD_LIMIT = 25
CHAR_LIMIT = 250


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    line = " ".join(LINE.split())
    words = line.split()
    if not line:
        return fail("entry line is empty")
    if not line.endswith(".") or line.count(".") != 1:
        return fail("entry must be exactly one sentence")
    if "!" in line or "?" in line:
        return fail("entry must be exactly one sentence")
    if len(words) > WORD_LIMIT:
        return fail(
            "entry has %d words, over the %d limit" % (len(words), WORD_LIMIT)
        )
    if len(line) > CHAR_LIMIT:
        return fail(
            "entry is %d chars, over the %d limit" % (len(line), CHAR_LIMIT)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print("wrote %d words, %d chars to %s" % (len(words), len(line), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
