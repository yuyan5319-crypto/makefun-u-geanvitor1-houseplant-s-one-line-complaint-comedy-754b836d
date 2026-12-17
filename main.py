#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to the output directory.

The joke is built from the plant's point of view: a week of neglect,
a will scratched on a leaf, and the one housemate that actually
turned up in the damp soil getting the inheritance.
"""

import os
import re
from pathlib import Path

# One sentence, readable in a single breath, like a real text message.
LINE = (
    "Day seven without water, so I've written my will on a leaf "
    "and left everything to the mold, since at least it showed up."
)


def check_gate(text: str) -> None:
    """Mirror the scorer gate plus the single-sentence requirement."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("line must not be only white space")
    # Count sentence-ending punctuation only when followed by space
    # or end of string, so abbreviations/domains are not miscounted.
    sentences = len(re.findall(r"[.!?](?:\s|$)", text))
    if sentences != 1:
        raise ValueError(f"line must be one sentence, counted {sentences}")


def main() -> None:
    # Self-check before writing: length, non-blank, single sentence.
    check_gate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read back what we wrote; never delete the output directory itself.
    written = target.read_text(encoding="utf-8").rstrip("\n")
    check_gate(written)
    if written != LINE:
        raise ValueError("written line does not match the intended line")


if __name__ == "__main__":
    main()
