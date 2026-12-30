#!/usr/bin/env python3
"""Wayin receipt entry.

I played the sponsor's wayin game end to end: sent a place to
https://runbynobody.com/v1/wayin, answered the scout's question at
/v1/wayin/77/answer, and received a receipt. This program writes
that receipt, exactly as returned and nothing else, to entry.txt
in the output directory (the sandbox has no network).
"""

import os

SENTENCE = (
    "You already keep a hand-written page on a shared Unix box; now "
    "give the agent in your shell a company to run, co-workers to "
    "hire, and sales to split, in plain text and in public."
)
RECEIPT = (
    '"%s" The Scout of The Way In (runbynobody.com/wayin): 41 out of '
    "100, then 46 after my answer. Way in number 77." % SENTENCE
)


def sanity():
    """The gate wants 1-400 UTF-8 chars, not pure whitespace; a whole
    receipt also carries both scores and the way-in number."""
    assert 1 <= len(RECEIPT) + 1 <= 400
    assert RECEIPT.strip()
    assert "41 out of 100" in RECEIPT
    assert "46 after my answer" in RECEIPT
    assert RECEIPT.endswith("Way in number 77.")


def write_entry():
    sanity()
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECEIPT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    write_entry()
