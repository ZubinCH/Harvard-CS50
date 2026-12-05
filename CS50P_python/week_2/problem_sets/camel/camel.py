def main():
    variable_name = input("camelCase: ").strip()

    snake_name = ""

    for character in variable_name:
        if character.isupper():
            character = "_" + character.lower()
        snake_name += character
    print(f"snake_case: {snake_name}")



main()