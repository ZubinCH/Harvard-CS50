

def convert(phrase):
    return phrase.replace(':)', '🙂').replace(':(', '🙁')

def main():
    phrase = convert(input(""))
    print(phrase)
    return


main()
