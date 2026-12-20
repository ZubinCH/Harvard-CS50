"""
numb3rs.py - CS50P problem for week_7
Author: Zubin Chowdhury (@ZubinCH)
Date: 19.12.2026
Purpose: Validate that a user inputted a valid IPv4 address
"""

import re


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip: str) -> bool:
    pattern = r"^([0-9]{1,3})\.([0-9]{1,3})\.([0-9]{1,3})\.([0-9]{1,3})$"
    matches = re.search(pattern, ip)
    if not matches:
        return False

    for number in matches.groups():
        if len(number) > 1 and number.startswith("0"):
            return False
        if int(number) > 255:
            return False

    return True


if __name__ == "__main__":
    main()