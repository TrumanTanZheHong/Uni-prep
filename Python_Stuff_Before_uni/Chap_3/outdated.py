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

def main():
    askfordate = input("Date: ")
    try:
        print("Output: ", convert(askfordate))
    except ValueError:
        print("Invalid date")

def convert(askfordate):
    if askfordate.__contains__("/"):
        month, day, year = askfordate.split("/")
        if int(month) > 12 or int(day) > 31:
            raise ValueError
        return f"{int(year):04d}-{int(month):02d}-{int(day):02d}"
    elif askfordate.__contains__(" "):
        day,month_str, year = askfordate.split(" ")
        if month_str in MONTHS:
            month = MONTHS.index(month_str) + 1
        else:
            raise ValueError
        if int(day) > 31:
            raise ValueError
        return f"{int(year):04d}-{month:02d}-{int(day):02d}"
        # if int(month) > 12 or int(day) > 31:
        #     raise ValueError
        # return f"{int(year):04d}-{int(month):02d}-{int(day):02d}"
    else:
        raise ValueError


if __name__ == "__main__":
    main()