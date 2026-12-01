"""Placard from 3026: a museum wall card for a 2026 toaster.

Writes one single-sentence wall card to /output/entry.txt.
Standard library only; no network, no files read from outside the repo.
"""

import os
import sys

# The wall card: one sentence, deadpan, in the flat voice of a museum label.
ENTRY = (
    "Toaster, 2026: a machine that accepted bread and returned it "
    "either pale or blackened, with no setting in between, a mystery "
    "its owners addressed by standing beside it and watching."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main():
    text = ENTRY
    if not text.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(
            "error: entry is %d characters, gate is %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    # The card must be exactly one sentence: a single terminal period.
    if text.count(".") != 1 or not text.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote entry.txt: %d characters" % len(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
