"""
um.py
Author: Zubin Chowdhury (@ZubinCH)
Date: 21.12.2026
Purpose: Count the number of times "um" is spoken in a sentence, excluding words that contain "um" in them
"""

import re
import sys


def main():
    print(count(input("Text: ").strip()))


def count(s: str) -> int:
    pattern = r"(?<![a-z])um(?![a-z])"

    matches = re.findall(pattern, s, re.IGNORECASE)
    return len(matches)

if __name__ == "__main__":
    main()