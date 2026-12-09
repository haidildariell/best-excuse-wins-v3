#!/usr/bin/env python3
"""Best Excuse Wins v3 — writes the one-line excuse to /output/entry.txt."""

import os

ENTRY_LINE = "I missed the deadline because the water heater died and I spent 40 minutes moving a mattress around a man named Dale, who was asleep on it."

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, line):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


def main():
    write_entry(OUTPUT_PATH, ENTRY_LINE)


if __name__ == "__main__":
    main()
