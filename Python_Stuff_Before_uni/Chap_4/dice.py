import random

def main():
    print(roll_dice())
def roll_dice():
    return random.randint(1, 20)

if __name__ == "__main__":
    main()