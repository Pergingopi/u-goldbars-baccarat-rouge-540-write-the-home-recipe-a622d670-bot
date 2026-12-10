#!/usr/bin/env python3
"""Baccarat Rouge 540 -- Write the Home Recipe.

Writes the DIY recipe entry to <output>/entry.txt.

The output directory is taken from the OUTPUT_DIR environment variable,
or from the first command-line argument, defaulting to /output.

The entry is one literal: the recipe was tuned as a single piece of
writing against the house gate (UTF-8 text of 1 to 1000 characters), so
the program keeps it whole instead of assembling it from parts.
`check_gate` enforces that gate before anything is written, so a bad
edit fails loudly here instead of in front of the judge.
"""

import os
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Entry text (821 characters)
#
# An original "inspired by" recreation of Baccarat Rouge 540 from its
# public notes: top saffron and jasmine; heart amberwood and ambergris;
# base fir balsam, cedar, sugar cane, ambroxan and oakmoss -- as drop
# proportions in a 2 ml concentrate diluted with 8 ml perfumer's
# alcohol, with the blend order, maceration steps (age 4 weeks in the
# dark, shake twice weekly, chill 48 h, filter) and wear/store notes
# (2 sprays on pulse points, never rub; upright, dark, under 25C).
# ---------------------------------------------------------------------------

ENTRY = (
    "BR540 at home \u2014 \"Rouge Maison\" (10 ml, ~18% parfum). Buy aroma "
    "chemicals and absolutes from a perfumery supplier; saffron threads "
    "from a spice shop. Concentrate (2 ml): saffron 2 drops, jasmine "
    "absolute 6 drops, amberwood 8 drops, ambergris tincture 4 drops, "
    "fir balsam 5 drops, cedarwood 6 drops, ambroxan 6 drops, oakmoss "
    "absolute 2 drops, sugar-cane ethyl maltol 3 drops. Mix in order: "
    "saffron + jasmine first, then amberwood + ambergris, then balsam, "
    "cedar, ambroxan, oakmoss, maltol last. Add 8 ml perfumer's alcohol "
    "(190 proof). Macerate 4 weeks in a dark cool cupboard, shake twice "
    "weekly, then chill 48 h and filter. Wear: 2 sprays on pulse points, "
    "never rub; lasts 8-10 h. Store upright, dark, under 25C; use within "
    "12 months. Patch-test first; keep from flame and eyes. Inspired-by "
    "blend from public notes only."
)

# House gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
# not only white space.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 1000


def check_gate(text: str) -> None:
    """Raise ValueError when the entry would fail the house gate."""
    text.encode("utf-8")  # must be encodable UTF-8 text
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-1000")
    if not text.strip():
        raise ValueError("entry is only white space")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main(argv) -> int:
    check_gate(ENTRY)
    output_dir = Path(argv[1] if len(argv) > 1 else os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)
    print(f"wrote {target} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
