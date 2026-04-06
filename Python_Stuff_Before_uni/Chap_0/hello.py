def main():
    name = input("What's your name? ")
    name = name.strip().title()  
        # Remove any leading/trailing whitespace and capitalize the first letter of each word

    hello(name)


def hello(to="world"):

    print(f"Hello, {to}!")

main()