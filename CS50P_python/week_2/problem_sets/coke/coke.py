def main():
    due = 50

    ACCEPTED = [5, 10, 25]

    while due > 0:
        print(f"Amount due: {due}")
        inserted = input("Insert coin: ").strip()
        try:
            inserted = int(inserted)
        except ValueError:
            continue
        if inserted in ACCEPTED:
            due -= inserted

    print(f"Changed owed: {due * -1}")




main()