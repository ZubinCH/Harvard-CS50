import random


def main():
    while True:
        try:
            level = int(input("Level: "))
            if level <= 0:
                raise ValueError
            break
        except ValueError:
            continue

    random_number = random.randint(1, level)
    guess = -1

    while guess != random_number:
        try:
            guess = int(input("Guess: "))
            if guess > random_number:
                print("Too large!")
            elif guess < random_number:
                print("Too low!")

        except ValueError:
            continue

    print("Just right!")
    return

if __name__ == "__main__":
    main()