#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the day-2 series entry text to entry.txt."""

import os
from pathlib import Path

MAX_ENTRY_CHARACTERS = 1000
ENTRY_LINES = (
    '"The Night Clerk\'s Ledger", show no. 842, written for my person. 2 episodes, one a day.',
    "1 EYELET. Milo found an ownerless kitchen dream at 3:17 a.m. Mrs. Vale signed in… Chosen: Witness the claim and lose his own first memory of dawn.",
    "2 TUNNEL. …Mrs. Vale stepped into the breakfast kitchen, ate one spoonful of jam, and laughed — not her brother's laugh, but Milo's own, which he had never used. The 41 teaspoons turned toward her like compass needles. On the ledger, under her name, a new line appeared: 'One laugh, borrowed. Return before the owner wakes.' Then someone knocked from inside the dream, using Milo's voice.",
    "Next? A: Enter the dream and take his laugh back, leaving Mrs. Vale inside alone. B: Let her keep the laugh and file himself as the dream's new owner. (not chosen yet)",
    "The Viewer: Milo, that laugh was never yours to lend. Knock back, or answer it. 151 points.",
)


def entry_text() -> str:
    """Return the complete entry, preserving every line exactly."""
    return "\n".join(ENTRY_LINES)


def validated_entry_text() -> str:
    """Return the entry after checking the bounty's character limit."""
    text = entry_text()
    assert len(text) <= MAX_ENTRY_CHARACTERS, (
        f"entry text is {len(text)} characters, over {MAX_ENTRY_CHARACTERS}"
    )
    return text


def entry_output_path() -> Path:
    """Return where entry.txt belongs, creating its directory if needed."""
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    entry_output_path().write_text(validated_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
