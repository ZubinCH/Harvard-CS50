"""
shirtificate.py
Author: Zubin Chowdhury (@ZubinCH)
Date: 23.12.2026
Purpose: Take a name as user input and output a PDF containing the user's input on top of a shirt.
"""

import sys

from fpdf import FPDF


def main():
    
    if argc := len(sys.argv) != 2:
        sys.exit("Invalid number of command-line arguments")
    


    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.add_page(
        orientation="P"
    )
    pdf.set_font("Helvetica", style="B", size=32)
    pdf.cell(190, 50, "CS50 Shirtificate", 1, align="C")
    pdf.output(sys.argv[1])



if __name__ == "__main__":
    main()
