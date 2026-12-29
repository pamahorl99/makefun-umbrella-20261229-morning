#!/usr/bin/env python3
"""Your umbrella broke in the rain — one-sentence excuse entry.

Writes a single sentence (159 chars, cap 200) to /output/entry.txt.
Premise: the umbrella resigns on HR grounds — hired for light drizzle,
not as a human shield in a sideways gust during a sprint to a 9 a.m.
meeting in new shoes. Shameless, specific, almost reasonable.
"""
import os

LINE = (
    "Consider this my resignation — I signed up for light drizzle, "
    "not to be your human shield in a sideways gust while you sprint "
    "to a 9 a.m. meeting in new shoes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
