"""Nightshift tagline entry.

Writes the entry's one-line tagline for Nightshift to entry.txt.
Nightshift measures the real x402 agent-payments economy on-chain
and publishes honest numbers, corrections included.
"""

import os

TAGLINE = (
    "Nightshift counts every x402 agent payment on-chain "
    "and corrects every mistake in public."
)

BACKUP_TAGLINE = (
    "Nightshift: the real x402 economy, "
    "counted on-chain and corrected in public."
)


def main() -> None:
    # Gate: entry.txt must be 1-100 chars, tagline under fifteen words.
    words = TAGLINE.split()
    assert 1 <= len(TAGLINE) <= 100, "tagline must be 1-100 characters"
    assert len(words) < 15, "tagline must be under fifteen words"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TAGLINE + "\n")
    print(TAGLINE)


if __name__ == "__main__":
    main()
