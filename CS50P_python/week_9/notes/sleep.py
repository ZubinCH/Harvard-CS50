
def main():
    n = int(input("What's n?: ").strip())


    for s in sheep(n):
        print(s)


def sheep(n):
    flock = []

    for i in range(n):
        yield "🐑" * (i + 1)

if __name__ == "__main__":
    main()