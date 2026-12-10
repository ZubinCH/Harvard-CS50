def main():
    phrase = input("Input: ").strip()
    print(f"Output: {shorten(phrase)}")
    return
    

def shorten(word: str) -> str:
    VOWELS = ['a', 'e', 'i', 'o', 'u']
    for vowel in VOWELS:
        word = word.replace(vowel, "")
    return word

if __name__ == "__main__":
    main()