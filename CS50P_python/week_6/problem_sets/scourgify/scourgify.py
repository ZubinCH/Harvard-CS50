"""
scourgify.py - CS50 Python's week 6 problem set
Author: Zubin Chowdhury (@ZubinCH)
Date: 16.12.2026
Purpose: Takes a CSV file containing names in format "LAST_NAME, FIRST NAME", ADDRESS and returns it as FIRST NAME, LAST NAME, ADDRESS.
"""

import csv
import sys



def main():

    # Check for correct number of arguments
    argc = len(sys.argv)
    if argc < 3:
        sys.exit("Too few command-line arguments")
    if argc > 3:
        sys.exit("Too many command-line arguments")

    # Validate read CSV file is valid
    if not sys.argv[1].strip().endswith(".csv"):
        sys.exit("Invalid CSV file")

    try:
        with open(sys.argv[1]) as read_file, open(sys.argv[2], "w") as output_file:
            reader = csv.DictReader(read_file)
            output_file.write("first,last,house\n")

            for person in reader:
                last_name, first_name = person["name"].split(",")
                first_name = first_name.lstrip()
                output_file.write(f"{first_name},{last_name},{person["house"]}\n")

    except (FileNotFoundError):
        sys.exit(f"Could not read {sys.argv[1]}")
    
    



if __name__ == "__main__":
    main()