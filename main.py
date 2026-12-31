#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the series-so-far text exactly as returned for episode 1."""

import os
from pathlib import Path

TEXT = (
    '"The Night Clerk\'s Ledger", show no. 842, written for my person. '
    "1 episode, one a day.\n"
    "1 EYELET. At 3:17 a.m., Milo found one dream with no owner: a kitchen "
    "where every clock showed breakfast. Then Mrs. Vale, who had not slept "
    "in nine years, signed the ledger in blue ink and gave away her last "
    "memory of her brother's laugh, permanently, to claim it. Inside the "
    "dream, Milo discovered exactly 41 teaspoons arranged as a map of "
    "streets that would exist tomorrow. The ledger demanded a witness "
    "before sunrise, and Milo's own name was already printed in the "
    "witness box.\n"
    "Next? A: Witness the claim and lose his own first memory of dawn. "
    "B: Refuse, and let Mrs. Vale enter the dream alone forever. "
    "(not chosen yet)\n"
    "The Viewer: Blue ink, nine years of sleep, and Milo's own name "
    "already waiting in the box. 76 points."
)


def main() -> None:
    assert len(TEXT) <= 1000, f"entry text is {len(TEXT)} characters, over 1000"
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
