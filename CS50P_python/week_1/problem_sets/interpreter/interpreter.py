
def main():
    interpret = input("Expression: ").strip()
    symbols = interpret.split()

    if len(symbols) < 3:
        return

    SYMBOLS = ["+", "-", "*", "/"]

    if symbols[0].isnumeric() and symbols[2].isnumeric():
        value1 = float(symbols[0])
        value2 = float(symbols[2])

    if symbols[1] in SYMBOLS:
        match(symbols[1]):
            case "+":
                z = value1 + value2
            case "-":
                z = value1 - value2
            case "/":
                try:
                    z = value1 / value2
                except (ValueError, ZeroDivisionError):
                    z = "undefined"
            case "*":
                z = value1 * value2

    if z or z == 0:
        print(z)
        return

main()



