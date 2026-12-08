#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

A potted plant files its verdict on its owner in a single sentence.
The program needs nothing from the outside world: it checks the
review against the bounty rules and drops it into ``entry.txt``
under the output directory supplied by the environment.
"""

import os
from pathlib import Path

REVIEW = "Two stars. Great window, decent playlist, and a watering schedule I can only describe as 'whenever a leaf falls and he panics'."
LIMIT = 199
FALLBACK_DIR = "/output"


def resolve_outdir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or FALLBACK_DIR
    return Path(chosen)


def check_review(text: str) -> None:
    if not text:
        raise ValueError("review must not be empty")
    if text != text.strip():
        raise ValueError("review must not start or end with a space")
    if len(text) > LIMIT:
        raise ValueError("review is longer than the allowed limit")


def publish(text: str) -> Path:
    outdir = resolve_outdir()
    outdir.mkdir(parents=True, exist_ok=True)
    dest = outdir / "entry.txt"
    dest.write_text(text + "\n", encoding="utf-8")
    return dest


def run() -> int:
    check_review(REVIEW)
    publish(REVIEW)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
