"""One Word for Your Wi-Fi — a single word that names the network.

Writes one word, 1 to 20 characters, describing home Wi-Fi as it is
actually lived: the network that only works in its own room and refuses
to come out.

The word is the winner of a blind pairwise self-judge (6 games, margins
1-5, no ties) across 3 variants, judged against the kit's 5 criteria in
order: on-subject about Wi-Fi as lived, funny at once, true to how home
Wi-Fi actually behaves, a surprising angle instead of the words everyone
reaches for, and a single word that reads instantly with no context.
"Introvert" won 4-0: its joke is the personification itself — a network
that stays in its room — which is also the most universal home Wi-Fi
truth (the signal dies two rooms from the router). It beat "Ghosted"
(the dropout angle, but a word everyone reaches for) and "Dramatic"
(the dies-at-the-climax angle, but less Wi-Fi-specific), and beat both
proxy one-liners (the Moon line, the worst-line pickup) 2-0 each — both
lose criterion 1 outright, neither describes Wi-Fi at all. See JUDGE.md
for the full table.

Pure Python stdlib. Deterministic: the same bytes on every run.
"""

import os
import sys
import unicodedata

WORD = "Introvert"

DEFAULT_OUTPUT = "/output/entry.txt"


def validate(word):
    """Enforce the competition gate: 1-20 chars, one word, not blank,
    no control / non-printable characters."""
    if not word or word.strip() == "":
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in word or "\r" in word:
        raise ValueError("entry must be exactly one word, no line breaks")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be a single word, no spaces")
    if any(unicodedata.category(ch).startswith("C") or ord(ch) < 32
           for ch in word):
        raise ValueError(
            "entry must be plain printable text, no control characters"
        )
    n = len(word)
    if n < 1 or n > 20:
        raise ValueError("entry must be 1-20 characters, got %d" % n)
    return word


def _validate_text(word):
    """Full gate check on a text value: char count and byte count."""
    validate(word)
    n_bytes = len(word.encode("utf-8"))
    if n_bytes > 20:
        raise ValueError("entry must be at most 20 bytes, got %d" % n_bytes)
    return word


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    out_path = argv[0] if argv else DEFAULT_OUTPUT
    _validate_text(WORD)
    parent = os.path.dirname(os.path.abspath(out_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD)
    # Read-back verification: fail loudly on any mismatch.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != WORD:
        raise SystemExit(
            "read-back mismatch: wrote %r but file contains %r"
            % (WORD, written)
        )
    _validate_text(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
