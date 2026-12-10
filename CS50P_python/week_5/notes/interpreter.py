
from math import nan

def main():
    interpret = input("Expression: ").strip()

    z = calc(interpret)

    if z or z == 0:
        print(z)
        return

def calc(interpret: str) -> float:
    SYMBOLS = ["+", "-", "*", "/"]

    symbols = interpret.split()
    if len(symbols) < 3:
        return nan

    try:
        value1 = float(symbols[0])
        value2 = float(symbols[2])
    except ValueError:
        return nan

    if symbols[1] in SYMBOLS:
        match(symbols[1]):
            case "+":
                return value1 + value2
            case "-":
                return value1 - value2
            case "/":
                try:
                    return value1 / value2
                except (ValueError, ZeroDivisionError):
                    return nan
            case "*":
                return value1 * value2

        return nan



if __name__ == "__main__":
    main()



