def main():
    greeting = input("Greeting: ")
    print(f"${value(greeting)}")


def value(phrase: str) -> int:
    phrase = phrase.strip().lower()
    if phrase.startswith("hello"):
        return 0
    elif phrase[0:1] == "h":
        return 20
    else:
        return 100


if __name__ == "__main__":
    main()
    
        
