"""
watch.py - CS50P week_7 problem on regular expressions
Author: Zubin Chowdhury (@ZubinCH)
Date: 21.12.2026
Purpose: Extract an embed YouTube link from a HTML tag and return a viewable link in the format "https://youtu.be/+"
"""

import re


def main():
    print(parse(input("HTML: ").strip()))


def parse(s: str) -> str:
    pattern = r"(?:src=\"https?://)(?:www\.)?(?:youtube\.com/embed/)+(?P<hash>[a-z0-9]+)(/?\")"

    if matches := re.search(pattern, s, re.IGNORECASE):
        link = matches.group("hash")
        return f"https://youtu.be/{link}"
    else:
        return None


if __name__ == "__main__":
    main()