def main():
    plate = input("Plate: ").strip()
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")



def is_valid(sign) -> bool:
    sign_length = len(sign)

    if not 2 <= sign_length <= 6 or not sign[0:2].isalpha() or not sign.isalnum():
        return False

    has_digit = any(char.isdigit() for char in sign)
    if has_digit:
        for char in range(len(sign) - 1):
            if sign[char].isdigit() and not sign[char + 1].isdigit():
                return False






    return True

        


main()