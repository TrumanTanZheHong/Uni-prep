import sys
from pyfiglet import Figlet
import random


def main():
    if len(sys.argv) == 3 and sys.argv[1].lower() == "-f":
        figlet = Figlet()
        f = sys.argv[2]
    else:
        figlet = Figlet()
        f = random.choice(figlet.getFonts())

    figlet.getFonts()
    figlet.setFont(font=f)
    s = input("Input: ")
    print("Output: ")
    print(figlet.renderText(s))


if __name__ == "__main__":
    main()