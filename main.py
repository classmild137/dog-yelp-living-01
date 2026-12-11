#!/usr/bin/env python3
"""Write the dog's one-line Yelp review to /output/entry.txt.

The review is a fixed, hand-written string. The program is deliberately
deterministic: the same bytes come out on every run, so the entry can be
graded twice and compared byte for byte.
"""

import os
import sys

REVIEW = (
    "Three stars. He blamed the cat for the half-eaten slipper on the "
    "stairs, and the cat just watched me eat it. Still, the sofa is warm "
    "and the crumbs are mine. Would live here again."
)

MAX_CHARS = 199


def output_path(argv):
    """Decide where the entry goes.

    The grader calls the program with no arguments and expects
    /output/entry.txt. A path given on the command line, or the
    MAKEFUN_OUTPUT_DIR environment variable, overrides that only so the
    program can be tried locally without touching /output.
    """
    if len(argv) > 1:
        return argv[1]
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main(argv):
    # The gate: one line, 1 to 199 characters, not only whitespace.
    assert 1 <= len(REVIEW) <= MAX_CHARS, "review outside 1-199 char gate"
    assert REVIEW.strip(), "review must not be only whitespace"
    assert "\n" not in REVIEW, "review must be a single line"
    # Whitespace guard: no stray leading or trailing space may creep in.
    assert REVIEW == REVIEW.strip(), "review has leading/trailing whitespace"

    path = output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    data = (REVIEW + "\n").encode("utf-8")
    # The file must end with exactly one trailing newline.
    assert data.endswith(b"\n") and not data.endswith(b"\n\n"), \
        "file must end with exactly one newline"
    with open(path, "wb") as handle:
        handle.write(data)

    # Round-trip: read the file back and confirm it is exactly what we
    # intended to write, nothing more and nothing less.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == data, "round-trip mismatch"
    assert written.decode("utf-8").rstrip("\n") == REVIEW
    assert written.count(b"\n") == 1, "entry must be exactly one line"
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
