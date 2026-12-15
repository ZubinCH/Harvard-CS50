import sys

def main():
    argc = len(sys.argv)
    if argc < 2:
        print("Too few command-line arguments")
        sys.exit(1)
    if argc > 2:
        print("Too many command-line arguments")
        sys.exit(1)
    if not sys.argv[1].strip().endswith(".py"):
        print("Not a python file")
        sys.exit(1)

    count = 0
    try:
        with open(sys.argv[1]) as pyfile:
            for line in pyfile:
                if line.rstrip() and not line.lstrip().startswith("#"):
                    count += 1

    except (FileNotFoundError):
        print("File does not exist")
        sys.exit(1)
    else:
        print(count)



if __name__ == "__main__":
    main()

    

    