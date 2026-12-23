import sys


def main():
    if len(sys.argv) == 1:
        print("Meow")
    elif len(sys.argv) == 3 and sys.argv[1] == "-n":
        n = int(sys.argv[2])
        print("Meow\n") * n
    
    else:
        print("usage: meow2.py")


    ...

if __name__ == "__main__":
    main()