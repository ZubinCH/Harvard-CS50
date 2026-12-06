def main():
    gauge = get_frac()

    if gauge >= 99.0:
        print("F")
        return
    elif gauge <= 1.0:
        print("E")
        return

    print(str(gauge) + "%")


def get_frac():
    while True:
        try:
            fraction = input("Fraction: ").strip().split('/')
            if len(fraction) != 2:
                raise ValueError 
            
            X, Y = float(fraction[0]), float(fraction[1])
            result = round(X / Y * 100.0)
            if result < 0.0 or result > 100.0:
                raise ValueError
            return result
        except (ValueError, ZeroDivisionError):
            continue

main()