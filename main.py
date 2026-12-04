"""The Headline From Crypto's Last Day.

make.fun competition u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c
(harness program/v1, sandbox without network).

The program writes exactly one newspaper headline -- one line, 1-200
characters, valid UTF-8 -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The headline is a fixed, deterministic string: no randomness, no clock,
no network, no input files. Two runs therefore produce byte-identical
output, as the grader's determinism check requires.
"""

import os
import sys

# The chosen headline (66 characters, one line, no trailing newline).
# Why this line: it wears the obituary form a real newspaper uses on a
# death ("In Lieu of Flowers, Family Requests..."), so it reads as a
# genuine headline, and the twist -- even in death the family still
# wants more crypto -- lands the joke twice: crypto died, and the grift
# outlived it. Dark humor, sharp, one line, no explanation needed.
HEADLINE = "Crypto Dies at 17; In Lieu of Flowers, Family Requests More Crypto"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    data = HEADLINE.encode("utf-8")
    # Gate (from the competition rules): 1-200 characters, not only
    # whitespace, a single line.
    assert 1 <= len(HEADLINE) <= 200, "headline length out of gate"
    assert HEADLINE.strip(), "headline must not be only whitespace"
    assert "\n" not in HEADLINE and "\r" not in HEADLINE, "must be one line"
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
