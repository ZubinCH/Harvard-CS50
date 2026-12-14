def main():
    while True:
        try:
            amount = input("Fraction: ").strip()
            percentage = convert(amount)
        except(ValueError, ZeroDivisionError):
            continue
        else:
            break

    print(gauge(percentage))


def convert(fraction: str) -> int:
    X, Y = fraction.split('/')
    X = int(X)
    Y = int(Y)
    result = round(X / Y * 100.0)
    if result < 0.0 or result > 100.0:
        raise ValueError
    return result


def gauge(percentage: int) -> str:
    if percentage >= 99:
        return "F"
    elif percentage <= 1:
        return "E"
    return f"{percentage}%"


if __name__ == "__main__":
    main()