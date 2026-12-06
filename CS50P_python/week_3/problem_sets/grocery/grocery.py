

def main():
    LIST = []

    while True:
        try:
            food = input().strip().upper()

            in_list = False

            for item in LIST:
                if food in item:
                    item[food] += 1
                    in_list = True

            if not in_list:
                LIST.append({food : 1 })

        except EOFError:
            for item in LIST:
                key, value = next(iter(item.items()))
                print(value, key)
            return

main()
