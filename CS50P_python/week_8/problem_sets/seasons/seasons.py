"""
seasons.py - CS50P week 8 problem on object oriented programming
Author: Zubin Chowdhury (@ZubinCH)
Date: 21.12.2026
Purpose: Take a date as input from a user and output in English words how many minutes have passed since.
"""

from datetime import date
import inflect
import re
import sys


# Classes



def main():
    birth_date = input("Date of birth: ").strip()

    try:
        print(convert(days(birth_date)))
    except ValueError:
        sys.exit("Invalid format")


# Find the days between today and date of birth
def days(birth_date: str) -> int:
    pattern = r"^([0-9]{4})-([0-9]{2})-([0-9]{2})$"
    
    if matches := re.search(pattern, birth_date):
        year, month, day = birth_date.split("-")
    else:
        raise ValueError


    return (date.today() - date(int(year), int(month), int(day))).days


# Convert days to minutes in English words
def convert(days: int) -> str:
    if not isinstance(days, int):
        raise ValueError

    minutes = days * 24 * 60
    return inflect.engine().number_to_words(minutes, andword="").capitalize() + " minutes"




if __name__ == "__main__":
    main()




