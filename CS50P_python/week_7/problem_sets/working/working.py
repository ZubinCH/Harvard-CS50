"""
working.py
Author: Zubin Chowdhury (@ZubinCH)
Date: 21.12.2026
Purpose: Take two times in 12-hour format and convert them to 24-hour format.
"""

import re
import sys


def main():
    try:
        print(convert(input("Hours: ").strip()))
    except ValueError:
        sys.exit("Invalid time")


def convert(s: str) -> str:
    pattern = r"^(?P<hour1>[0-9]{1,2})(?P<minutes1>:[0-9]{1,2})? (?P<a1>(A|P))M to (?P<hour2>[0-9]{1,2})(?P<minutes2>:[0-9]{1,2})? (?P<a2>(A|P))M$"

    if matches := re.search(pattern, s, re.IGNORECASE):
        # Check if minutes exist
        if (minutes1 := matches.group("minutes1")) is None:
            minutes1 = 0
        if (minutes2 := matches.group("minutes2")) is None:
            minutes2 = 0
        if isinstance(minutes1, str):
            minutes1 = int(minutes1[1:])
        if isinstance(minutes2, str):
            minutes2 = int(minutes2[1:])

        # Check all numbers are within boundaries
        if (hour1 := int(matches.group("hour1"))) > 12 or (hour2 := int(matches.group("hour2"))) > 12 or minutes1 > 59 or minutes2 > 59:
            raise ValueError

        # Check AM or PM
        if matches.group("a1") == "P" and hour1 != 12:
            hour1 += 12
        if matches.group("a2") == "P" and hour2 != 12:
            hour2 += 12

        # Make format strings and add trailing zeros for numbers less than 10
        minutes1_s = f"{minutes1}" if minutes1 > 9 else f"0{minutes1}"
        minutes2_s = f"{minutes2}" if minutes1 > 9 else f"0{minutes2}"
        hour1_s = f"{hour1}" if hour1 > 9 else f"0{hour1}"
        hour2_s = f"{hour2}" if hour2 > 9 else f"0{hour2}"

        return hour1_s + ":" + minutes1_s + " to " + hour2_s + ":" + minutes2_s                  
    else:
        raise ValueError
     
if __name__ == "__main__":
    main()