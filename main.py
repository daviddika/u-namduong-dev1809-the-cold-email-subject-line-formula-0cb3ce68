#!/usr/bin/env python3
"""Write the cold-email subject-line formula entry to /output/entry.txt.

One reusable fill-in formula plus one filled example, under 40 words
total and within the 1-280 character gate. The text is fixed in this
file, so both grading runs write byte-identical output. No network,
clock, randomness or environment reads beyond the output directory.
"""

import os
import sys

ENTRY = (
    "Formula: [First name], I made a [minutes]-min [deliverable] of "
    "[their artifact]: [specific finding]\n"
    "Example: Maya, I made a 2-min teardown of Loopwork's pricing page: "
    "the annual toggle hides your best plan\n"
)


def output_path() -> str:
    # The harness mounts /output; MAKEFUN_OUTPUT_DIR overrides it when
    # set, and locally we fall back to ./output for verification.
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.txt")
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main() -> int:
    # Gate guard: UTF-8 text, 1-280 characters, under 40 words total (31 words, 206 chars).
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry outside the 1-280 character gate")
    if len(ENTRY.split()) >= 40:
        raise ValueError("entry is not under 40 words")
    target = output_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
