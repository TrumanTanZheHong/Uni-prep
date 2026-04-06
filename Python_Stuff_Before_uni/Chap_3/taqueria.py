dict = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

def main():
    total = 0.00
    while True:
        y = ifitemonmenu("Item: ")
        if y != 0.00:
            total = total + y
            print(f"Price: ${total:.2f}")


def ifitemonmenu(prompt):
    while True:
        try:
            item = input(prompt).title()
            if item in dict:
                return dict[item]
        except EOFError:
            break


if __name__ == "__main__":
    main()