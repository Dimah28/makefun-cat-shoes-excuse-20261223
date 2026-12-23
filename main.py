#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late Because Your
Cat Sat on Your Shoes.

Writes one line to entry.txt inside MAKEFUN_OUTPUT_DIR (the
harness sets it to /output). Python standard library only,
deterministic: identical bytes every run.

Judge brief, in order: on subject, an excuse for being late
because a cat sat on the shoes and refused to move; funny as
a line meant to make someone laugh; specifically, relatably
cat-hostage rather than a generic cat joke; a concrete,
real-sounding detail such as warm shoes or an unblinking
stare; natural as an excuse to a boss, teacher or friend.
So the cat is warming both shoes, unblinking, and has just
rejected a tuna bribe and a formal apology -- the hostage
negotiation, the bribe and the deadpan escalation all land
in one breath, inside the 1-159 gate, at the length past
one-line winners favour.
"""

import os

ENTRY = (
    "Sorry I'm late: my cat is warming both my shoes, "
    "unblinking, and just rejected a tuna bribe and my "
    "formal apology."
)


def main():
    if not 1 <= len(ENTRY) <= 159:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate is 1-159")
    if "\n" in ENTRY:
        raise SystemExit("entry must be one line")
    if "cat" not in ENTRY or "shoes" not in ENTRY:
        raise SystemExit("entry must be about the cat on the shoes")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
