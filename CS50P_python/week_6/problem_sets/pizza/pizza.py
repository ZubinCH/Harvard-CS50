import sys, csv
from tabulate import tabulate


def main():
    argc = len(sys.argv)
    if argc < 2:
        sys.exit("Too few command-line arguments")
    if argc > 2:
        sys.exit("Too many command-line arguments")
    if not sys.argv[1].strip().endswith(".csv"):
        sys.exit("Not a CSV file")

    try:
        with open(sys.argv[1]) as file:
            reader = csv.DictReader(file)
            menu_dict = list(reader)

        print(tabulate(menu_dict, headers="keys", tablefmt="grid"))
        
    except FileNotFoundError:
        sys.exit("File does not exist")



if __name__ == "__main__":
    main()

