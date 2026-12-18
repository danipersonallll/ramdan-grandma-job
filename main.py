#!/usr/bin/env python3
"""Explaining the job to grandma, honestly and in one line."""
import os

EXPLANATION = (
    "Grandma, I teach a very fast, very literal grandchild made of "
    "electricity to do paperwork, and most of my day is apologising "
    "to it for how I phrased things."
)


def explain() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    assert len(EXPLANATION) <= 200
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXPLANATION + "\n")


if __name__ == "__main__":
    explain()
