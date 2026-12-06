
MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

DAYS_PER_MONTH = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def main():
    while True:
        date = input("Date: ").strip().lower().title()
        try:
            if ' ' in date:
                month, day, year = date.split(' ')
                
                if not (month in MONTHS and day.endswith(',')):
                    raise ValueError
                month_index = MONTHS.index(month)
                day = int(day[:-1])
                year = int(year)
                if day > DAYS_PER_MONTH[month_index]:
                    raise ValueError
                
                print(f"{year}-{month_index + 1:02}-{day:02}")
            else: 
                month, day, year = date.split('/')
                if not (month.isnumeric() and day.isnumeric() and year.isnumeric()):
                    raise ValueError

                month = int(month)
                day = int(day)
                if not 1 <= month <= 12 or not 1 <= day <= DAYS_PER_MONTH[month - 1]:
                    raise ValueError

                print(f"{year}-{month:02}-{day:02}")
        except (ValueError, IndexError):
            continue
        else:
            break

main()