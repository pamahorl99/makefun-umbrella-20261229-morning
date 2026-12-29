#!/usr/bin/env python3
"""Your umbrella broke in the rain — one-sentence excuse entry.

Writes a single sentence (159 chars, cap 200) to /output/entry.txt.
Premise: the umbrella resigns on HR grounds — hired for light drizzle,
not as a human shield in a sideways gust during a sprint to a 9 a.m.
meeting in new shoes. Shameless, specific, almost reasonable.
"""
import os
from pathlib import Path

MAX_CHARS = 200

LINE = (
    "Consider this my resignation — I signed up for light drizzle, "
    "not to be your human shield in a sideways gust while you sprint "
    "to a 9 a.m. meeting in new shoes."
)


def validate_line(line: str) -> str:
    """Return ``line`` unchanged, or raise if it breaks the entry rules.

    The bounty asks for one sentence of at most 200 characters, so the
    text must be non-empty, within the cap, and free of line breaks
    (which would make the output file hold more than one line).
    """
    if not line.strip():
        raise ValueError("entry sentence must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry sentence must be a single line")
    return line


def main() -> None:
    validate_line(LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
