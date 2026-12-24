#!/usr/bin/env python3
"""
check_framing.py

Scan a draft reply for phrases that correct the user's label.

Input: draft reply on stdin.
Output: exit 0 if clean, exit 1 with a list of flagged phrases if not.
"""
import sys

FLAGS = [
    "that's not",
    "that is not",
    "actually it's",
    "actually it is",
    "did you mean",
    "i think you mean",
    "that looks like",
    "not a specs",
    "not actually a",
    "you're wrong",
    "you are wrong",
    "that's incorrect",
    "that is incorrect",
    "wrong framing",
]

def main() -> int:
    draft = sys.stdin.read().lower()
    hits = [p for p in FLAGS if p in draft]
    if not hits:
        print("PASS: no framing-correction phrases found.")
        return 0
    print("FAIL: draft contains phrases that correct the user's label:")
    for p in hits:
        print(f"  - {p!r}")
    print("Revise: read the source again, then ask the user what to do with the thing.")
    return 1

if __name__ == "__main__":
    sys.exit(main())
