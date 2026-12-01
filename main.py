#!/usr/bin/env python3
"""Placard from 3026 — one museum wall card for a 2026 rice cooker.

Writes the placard text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, deterministic: the same bytes on every run.
"""

import os

ENTRY_TEXT = (
    "Rice Cooker, c. 2026. A heated vessel in which a household steamed "
    "rice each day; the cup beside it measured one portion, the red lamp "
    "meant cooking, the green lamp meant waiting, and the warm setting "
    "stayed on so long that it was first catalogued as a ritual object."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


MAX_CHARS = 280


def validate(text: str) -> None:
    """Enforce the gate: UTF-8 text, 1-280 characters, not only whitespace."""
    if not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    if text.count(".") < 1:
        raise SystemExit("entry must be a sentence")


def main() -> None:
    os.umask(0o022)
    validate(ENTRY_TEXT)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    # Self-check: what landed on disk must be byte-identical to the text.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY_TEXT:
        raise SystemExit("written entry.txt differs from ENTRY_TEXT")
    print(f"wrote {path} ({len(ENTRY_TEXT)} characters)")


if __name__ == "__main__":
    main()
