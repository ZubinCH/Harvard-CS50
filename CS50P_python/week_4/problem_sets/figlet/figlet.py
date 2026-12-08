from pyfiglet import Figlet
import sys
import random

figlet = Figlet()
fonts = figlet.getFonts()

FONT_SPECIFIER = ["-f", "--font"]

def main():
    if len(sys.argv) == 3:
        if not sys.argv[1] in FONT_SPECIFIER:
            print("Invalid usage")
            sys.exit()
        
        font = sys.argv[2].strip().lower()

    elif len(sys.argv) == 1:
        font = random.choice(fonts)

    else:
        print("Invalid usage")
        sys.exit()

    if not font in fonts:
        print("Invalid usage")
        sys.exit()

    figlet.setFont(font=font)

    expression = input("Input: ")
    print("Output: ")
    print(figlet.renderText(expression))





if __name__ == "__main__":
    main()