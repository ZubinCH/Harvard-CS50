
NAMES = []

def main():
    while True:
        try:
            name = input("Name: ").strip().lower().title()
            NAMES.append(name)

        except EOFError:
            break

    phrase = "Adieu, adieu, to"

    match (len(NAMES)):
        case 0:
            return
        case 1:
            print (f"{phrase} {NAMES[0]}")
        case 2:
            print(f"{phrase} {NAMES[0]} and {NAMES[1]}")
        case _:
            number_of_names = len(NAMES)
            print(f"{phrase} ", end="")
            
            for index in range(number_of_names):
                if index != number_of_names - 1:
                    print(f"{NAMES[index]}, ", end="")
                else:
                    print(f"and {NAMES[index]}")



if __name__ == "__main__":
    main()