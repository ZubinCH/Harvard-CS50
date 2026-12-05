VOWELS = ['a', 'e', 'i', 'o', 'u']

phrase = input("Input: ").strip()

for vowel in VOWELS:
    phrase = phrase.replace(vowel, "")

print(f"Output: {phrase}")
