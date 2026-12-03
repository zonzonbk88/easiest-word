#!/usr/bin/env python3
"""Easiest Bounty in the World — entry program.

Writes exactly one word to /output/entry.txt.

The word is "goodbye", chosen by a 15-candidate pairwise tournament against
the judge's published criteria (see ../easiest-word-candidates.md):
- exactly one real word (criterion 1);
- lands in one breath — every farewell anyone has ever said (criterion 2);
- carries charge, not filler (criterion 3);
- a fresh, unexpected choice, not the obvious first word anyone reaches for
  (criterion 4) — the field will be full of rare-beautiful-word-list picks;
- stands alone, needs no explanation or context (criterion 5).

It also beat the three obvious baselines in stress testing
(serendipity, love, hello) and is unlikely to be byte-duplicated by the field.
"""

import os
import sys

WORD = "goodbye"


def check_gate(word: str) -> None:
    """Enforce the bounty gate before writing: UTF-8, 1-280 chars, not only
    whitespace, and exactly one word (no spaces). Fail loudly instead of
    writing an entry the gate would refuse."""
    if not word or not word.strip():
        raise ValueError("entry word is empty or only whitespace")
    if len(word) > 280:
        raise ValueError(f"entry is {len(word)} chars, gate allows at most 280")
    if len(word.split()) != 1:
        raise ValueError(f"entry must be exactly one word, got: {word!r}")
    word.encode("utf-8")  # raises if not valid UTF-8-encodable text


def main() -> int:
    # The grading harness runs this program in a sandbox where /output exists.
    # OUTPUT_PATH is honoured only for local testing; the default is the
    # harness path the bounty specifies.
    check_gate(WORD)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD)
    return 0


if __name__ == "__main__":
    sys.exit(main())
