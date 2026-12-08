import random

LEVELS = [1, 2, 3]
NUMBER_OF_QUESTIONS = 10

def main():
    level = get_level()

    max = 10 ** level - 1
    min = 10 ** (level - 1)

    score = 0

    for _ in range(NUMBER_OF_QUESTIONS):
        numbers = [random.randint(min, max), random.randint(min, max)]

        answer = 0
        attempts = 0
        while True:
            try:
                answer = int(input(f"{numbers[0]} + {numbers[1]} = "))
                if answer != numbers[0] + numbers[1]:
                    print("EEE")
                    attempts+=1
                else:
                    score+=1
                    break
            except ValueError:
                print("EEE")
                attempts+=1
            if attempts == 3:
                print(f"{numbers[0]} + {numbers[1]} = {numbers[0] + numbers[1]}")
                break

    print(f"Score: {score}")

    return


def get_level() -> int:
    while True:
        try:
            level = int(input("Level: "))
            if not level in LEVELS:
                raise ValueError
            return level
        except(ValueError):
            continue





if __name__ == "__main__":
    main()