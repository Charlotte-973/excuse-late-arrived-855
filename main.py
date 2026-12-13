#!/usr/bin/env python3
"""Write one funny excuse for being late to /output/entry.txt."""

import os

# Revised: proving he arrived at 8:55 makes the deliberate 20-minute
# deliberation in the car more specific, absurd, and deadpan.
LINE = (
    "Sorry I'm late — I arrived at 8:55 and spent 20 minutes in my car "
    "deciding if I respect this meeting."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
