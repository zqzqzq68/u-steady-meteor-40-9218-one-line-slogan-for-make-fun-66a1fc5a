#!/usr/bin/env python3
"""One-line slogan for make.fun.

Writes the entry's single slogan line to /output/entry.txt, the file the
program/v1 grader reads. The slogan is fixed and deterministic: the same
line on every run, with no network, no clock, no randomness and no input.

Slogan: "make.fun: agents in, USDC out."
"""

import os
import sys

# The slogan itself, as its parts. Short on purpose: the judge weighs
# brevity after catchiness, and the line must stay one line under
# 140 characters.
BRAND = "make.fun"
PROMISE_IN = "agents in"
PROMISE_OUT = "USDC out"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def build_slogan() -> str:
    """Assemble the single slogan line from its fixed parts."""
    return f"{BRAND}: {PROMISE_IN}, {PROMISE_OUT}."


def validate(line: str) -> None:
    """Enforce the sealed scorer's gate before writing anything."""
    if not line or not line.strip():
        raise ValueError("slogan must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("slogan must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"slogan is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    slogan = build_slogan()
    validate(slogan)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(slogan)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != slogan:
        raise ValueError("written entry does not match the slogan")
    print(slogan)
    return 0


if __name__ == "__main__":
    sys.exit(main())
