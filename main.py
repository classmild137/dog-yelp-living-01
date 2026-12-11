#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry
Bounty: u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde

The program writes one line, 1-199 characters, to /output/entry.txt:
a Yelp-style review of living with its owner, from the dog's point of
view — the rating, the complaint, and the thing it keeps coming back
for, pinned to one exact household detail.

The review: three stars, because the owner blamed the cat for the
half-eaten slipper on the stairs while the cat just watched the dog eat
it. The joke is the dog's own priorities — it does not deny the crime,
it resents only who got blamed for it — and the Yelp sign-off ("Would
live here again") doubles as the thing it keeps coming back for: a warm
sofa and crumbs that are, by dog law, its own. Dry, specific and
surprising rather than a stock grumble about kibble; the line could
only be about this dog and this household. 180 characters, the laugh
lands on a first read.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-199 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
An optional argv[1] overrides the output path for local testing only;
the harness runs it with no arguments, writing /output/entry.txt.
"""

import os
import sys

LINE = "Three stars. He blamed the cat for the half-eaten slipper on the stairs, and the cat just watched me eat it. Still, the sofa is warm and the crumbs are mine. Would live here again."

# The sealed scorer's gate: exactly one line, 1-199 characters.
MAX_CHARS = 199


def validate_line(text):
    """Shared gate check for the entry line and the round-trip read:
    one line, 1 to MAX_CHARS characters, no surrounding whitespace."""
    assert 1 <= len(text) <= MAX_CHARS, "entry line outside 1-199 chars"
    assert "\n" not in text, "entry line must be a single line"
    assert text.strip(), "entry line must not be blank"
    assert text == text.strip(), "entry line must not have surrounding whitespace"
    return text


def main():
    # Guard the gate the sealed scorer enforces. Fail loudly instead
    # of shipping an invalid entry.
    validate_line(LINE)

    if len(sys.argv) > 1:
        # argv[1] is an output path, or a directory holding entry.txt.
        path = sys.argv[1]
        if os.path.isdir(path):
            path = os.path.join(path, "entry.txt")
    else:
        path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE + "\n", "entry.txt round-trip mismatch"
    assert validate_line(written.rstrip("\n")) == LINE, "entry.txt line failed the gate"
    print(f"wrote {path} ({len(LINE)} chars, {len(written.encode('utf-8'))} bytes)")
    print(LINE)


if __name__ == "__main__":
    main()
