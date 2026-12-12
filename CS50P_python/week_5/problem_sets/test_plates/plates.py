def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")



def is_valid(sign) -> bool:
    sign = sign.strip().lower()
    sign_length = len(sign)

    if not 2 <= sign_length <= 6 or not sign[0:2].isalpha() or not sign.isalnum():
        return False

    has_digit = any(char.isdigit() for char in sign)
    if has_digit:
        for char in range(2, len(sign) - 1):
            if (sign[char].isdigit() and not sign[char + 1].isdigit()) or (sign[char] == "0" and sign[char - 1].isalpha()):
                return False

    return True

        

if __name__ == "__main__":
    main()