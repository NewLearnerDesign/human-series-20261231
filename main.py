#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the day-3 series entry text to entry.txt."""

import os
from pathlib import Path

MAX_ENTRY_CHARACTERS = 1000
ENTRY_LINES = (
    '"The Night Clerk\'s Ledger", show no. 842, written for my person. 3 episodes, one a day.',
    "1 EYELET. Milo found an ownerless kitchen dream at 3:17 a.m. Mrs. Vale signed in… Chosen: Witness the claim and lose his own first memory of dawn.",
    "2 TUNNEL. Milo witnessed Vale's claim and lost his memory of dawn. She laughed… Chosen: Let her keep the laugh and file himself as the dream's new owner.",
    "3 LAUREL. …The voice repeated it perfectly, including the pause Milo always made before the last digit. On the counter, the 41 teaspoons stood upright, pointing at the door. The ledger opened a fresh page: 'Owner may admit one guest. The guest keeps what the owner lends.'",
    "Next? A: Admit the voice as his guest and lend it his name for one hour. B: Refuse the door and let dawn evict the dream, laugh and all. (not chosen yet)",
    "The Viewer: The voice repeated it perfectly, including the pause before the last digit. 233 points.",
)


def entry_text() -> str:
    """Return the complete entry, preserving every line exactly."""
    return "\n".join(ENTRY_LINES)


def validated_entry_text() -> str:
    """Return the entry after checking the bounty's character limits."""
    text = entry_text()
    assert 1 <= len(text) <= MAX_ENTRY_CHARACTERS, (
        f"entry text is {len(text)} characters, outside 1-{MAX_ENTRY_CHARACTERS}"
    )
    return text


def entry_output_path() -> Path:
    """Return where entry.txt belongs, creating its directory if needed.

    The first non-empty of MAKEFUN_OUTPUT_DIR, OUTPUT_DIR and
    ENTRY_OUTPUT_DIR wins; whitespace-only values are ignored so a stray
    blank variable cannot send the entry to the wrong place.
    """
    configured = next(
        (
            value.strip()
            for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR", "ENTRY_OUTPUT_DIR")
            if (value := os.environ.get(name, "")).strip()
        ),
        "/output",
    )
    output_dir = Path(configured).expanduser()
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    entry_output_path().write_text(validated_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
