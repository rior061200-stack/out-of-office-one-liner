#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to /output/entry.txt.
The line is plain ASCII, 116 characters, no trailing newline, so the
sealed gate (1-120 characters of UTF-8 text) passes with 4 to spare.
"""
import os

LINE = "Out until Monday: 47 unread emails hold my desk hostage, the plant has my password, and yes, I will reply when back."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
