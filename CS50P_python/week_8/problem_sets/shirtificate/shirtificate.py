"""
shirtificate.py
Author: Zubin Chowdhury (@ZubinCH)
Date: 23.12.2026
Purpose: Take a name as user input and output a PDF containing the user's input on top of a shirt.
"""


from fpdf import FPDF    


def main():
    name_input = input("Name: ").strip()


    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.add_page()

    # title
    pdf.set_font("Helvetica", style="B", size=40)
    pdf.cell(190, 75, "CS50 Shirtificate", 0, align="C")


    # image
    pdf.image("shirtificate.png", 10, 100, 190)

    pdf.set_text_color(r=255, g=255, b=255)
    pdf.set_font("Helvetica", style="B", size=24)
    pdf.set_draw_color("#101010")
    pdf.set_xy(10, 150)
    with pdf.local_context(text_mode="FILL_STROKE", line_width = 1):
        pdf.cell(w=190, text= name_input + " took CS50", align="C")


    # output
    pdf.output("shirtificate.pdf")



if __name__ == "__main__":
    main()
