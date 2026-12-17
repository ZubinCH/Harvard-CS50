"""
shirt.py - CS50P python week 6 problem-set
Author: Zubin Chowdhury (@ZubinCH)
Date: 16.12.2026
Purpose: Takes an image (jpeg, jpg, or png) and fits a CS50 shirt on to it 
"""

from PIL import Image, ImageOps

import os
import sys


def main():
    accepted_file_types = {".jpeg", ".jpg", ".png"}

    # sys argv checks
    argc = len(sys.argv)
    if argc < 3:
        sys.exit("Too few command-line arguments")
    if argc > 3:
        sys.exit("Too many command-line arguments")

    # get file type
    input_file_type = os.path.splitext(sys.argv[1])[1].lower()
    output_file_type = os.path.splitext(sys.argv[2])[1].lower()

    if input_file_type not in accepted_file_types:
        sys.exit("Invalid input")

    if output_file_type not in accepted_file_types:
        sys.exit("Invalid output")

    if input_file_type != output_file_type:
        sys.exit("Input and output have different extensions")
    

    # open images
    try:
        with Image.open(sys.argv[1]).convert("RGBA") as input_img, Image.open("shirt.png").convert("RGBA") as shirt:
            # resize and crop input
            input_img = ImageOps.fit(input_img, shirt.size)
            input_img.paste(shirt, shirt)
            input_img.convert("RGB").save(sys.argv[2])

    except FileNotFoundError:
        sys.exit("Input does not exist")


if __name__ == "__main__":
    main()