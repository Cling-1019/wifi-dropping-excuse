#!/usr/bin/env python3
"""Writes one line: the Wi-Fi's excuse for dropping."""
import os

LINE = "I didn't drop you. I saw the neighbour's microwave, 23 devices, and your boss joining the call, and I blinked first."

assert 1 <= len(LINE) <= 200 and "\n" not in LINE

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE, len(LINE))

if __name__ == "__main__":
    main()
