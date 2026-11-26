#!/usr/bin/env python3
"""One Honest Line — writes the entry to /output/entry.txt."""
import os

ENTRY = "You keep hitting regenerate like I'm a slot machine that pays out in correct answers."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
