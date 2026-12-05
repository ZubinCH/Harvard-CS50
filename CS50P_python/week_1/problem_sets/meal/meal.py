def main():
    time = input("What time is it? ").strip().lower()

    match (convert(time)):
        case n if 7 <= n <= 8:
            print("breakfast time")
        case n if 12 <= n <= 13:
            print("lunch time")
        case n if 18 <= n <= 19:
            print("dinner time")
    return

def convert(time):
    pm = False

    if "am" in time[-2:]:
        time = time[:-2].strip()
    elif "pm" in time[-2:]:
        time = time[:-2].strip()
        pm = True
        
    hours = time[0:2]
    if ":" in hours:
        hours = hours[0:1]

    try:
        hours = float(hours)
    except ValueError:
        return 0

    if pm:
        hours += 12

    minutes = time[-2:]
    try:
        minutes = float(minutes)
    except ValueError:
        return 0

    minutes_converted = round(minutes / 60.0, 2)

    return (hours + minutes_converted) % 24


if __name__ == "__main__":
    main()