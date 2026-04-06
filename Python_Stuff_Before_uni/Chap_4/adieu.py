import inflect

def main():
    p = inflect.engine()
    names = []
    while True:
        try:
            n = input("Name: ").title().strip()
            names.append(n)
        except EOFError:
            print(f"Adieu, adieu, to {p.join(names)}")
            # if len(names) == 1:
            #     print(f"Adieu, adieu, to {names[0]}")
            # elif len(names) == 2:
            #     print(f"Adieu, adieu, to {names[0]} and {names[1]}")
            # else:
            #     print(f"Adieu, adieu, to {', '.join(names[:-1])}, and {names[-1]}")
            #     break

if __name__ == "__main__":
    main()