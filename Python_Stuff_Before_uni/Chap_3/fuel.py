def main():
    z =  convert(input("Fraction: "))
    print(gauge(z))


def convert(fraction):
    x = y = 0
    while True:
        try:
            x, y = map(int, fraction.split("/"))  
            if 0 <= x <= y <= 4:
                return x / y
            else:
                    raise ValueError
        except (ValueError, ZeroDivisionError):
            pass


def gauge(percentage):
    if percentage == 1:
        return "F"
    elif percentage == 0:
        return "E"
    else:
        return f"{percentage:.0%}"


if __name__ == "__main__":
    main()
