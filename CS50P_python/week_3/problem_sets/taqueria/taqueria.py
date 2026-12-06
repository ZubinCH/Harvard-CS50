
MENU = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}


def main():
    sum = 0

    while True:
        try:
            food = input("Item: ").strip().lower().title()
            if food in MENU:
                sum += MENU[food]
                print(f"Total: {usd(sum)}")
        except EOFError:
            break

def usd(value: float) -> str:
    try:
        return f"${value:,.2f}"
    except TypeError:
        print(value, type(value))

main()