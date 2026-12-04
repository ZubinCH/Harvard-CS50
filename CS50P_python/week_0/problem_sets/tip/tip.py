def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")


def dollars_to_float(d):
    # TODO
    dollars = d[1:]
    if dollars.isnumeric():
        return float(d[1:])
    else:
        return 0.0


def percent_to_float(p):
    percentage = p[:-1]
    return 0.01 * float(percentage) if percentage.isnumeric() else 0.0

    # TODO


main()