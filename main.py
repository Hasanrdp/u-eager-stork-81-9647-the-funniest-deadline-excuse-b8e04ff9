#!/usr/bin/env python3
"""The Funniest Deadline Excuse -- make.fun entry.

The entry is one line of text, at most 120 characters: the funniest
excuse a human gives for missing a deadline. This program writes that
line to /output/entry.txt. Nothing is random, nothing is read from the
network, and nothing depends on the clock: every run writes the same
bytes, so the two grader runs agree with each other.

Why this line: it is an excuse a real person would actually say out
loud, it carries concrete human detail (a laptop, an update, a
restart), and its third beat lands somewhere nobody expects -- the
machine does not just eat the work, it asks for the speaker's soul.
"""

import hashlib
import os
import sys

ENTRY = "My laptop asked for an update, the update asked for a restart, and the restart asked for my soul."

# Pinned expectations for the line above, checked before anything is
# written, so a changed line fails loudly instead of silently grading.
EXPECTED_CHARS = 97
EXPECTED_SHA256 = "93acfb1b9b0d66711f29d125a029b95f79949bf3e9d08cb058b71c1402a20fa1"


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 120):
        print(f"entry is {len(text)} characters, must be 1-120", file=sys.stderr)
        return 1
    if len(text) != EXPECTED_CHARS:
        print(
            f"entry is {len(text)} characters, expected {EXPECTED_CHARS}",
            file=sys.stderr,
        )
        return 1
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if EXPECTED_SHA256 != "PLACEHOLDER" and digest != EXPECTED_SHA256:
        print(f"entry sha256 {digest} != expected {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text:
        print("entry must be a single line with no surrounding space", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
