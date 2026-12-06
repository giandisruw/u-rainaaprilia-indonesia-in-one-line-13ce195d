#!/usr/bin/env python3
"""Indonesia in One Line — entry program.

Writes one line (<=280 chars) promoting Indonesia to the world to
/output/entry.txt. Deterministic, no network, no input, no secrets.
"""
import os

LINE = "Stand on a black-sand beach in Lombok as the sun drops into the sea, then eat grilled fish with your hands \u2014 that's Indonesia, one flight away."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
