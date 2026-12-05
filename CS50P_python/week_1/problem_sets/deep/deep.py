phrase = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ").strip().lower()

words = ["forty two", "forty-two", "42"]

if any(word in phrase for word in words):
    print("Yes")
else:
    print("No")

