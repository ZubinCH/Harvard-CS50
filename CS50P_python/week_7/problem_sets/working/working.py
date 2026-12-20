"""
working.py
Author: Zubin Chowdhury (@ZubinCH)
Date: 21.12.2026
Purpose: Take two times in 12-hour format and convert them to 24-hour format.
"""

import re
import sys


def main():
    print(convert(input("Hours: ").strip()))



def convert(s: str) -> str:
    pattern = r"^(?P<hour1>[0-9]{1,2})(?P<minutes1>:[0-9]{1,2})? (?P<a1>(AM|PM)) to (?P<hour2>[0-9]{1,2})(?P<minutes2>:[0-9]{1,2})? (?P<a2>(AM|PM))$"

    if matches := re.search(pattern, s, re.IGNORECASE):
        return("Valid")
    else:
        raise ValueError

     




if __name__ == "__main__":
    main()