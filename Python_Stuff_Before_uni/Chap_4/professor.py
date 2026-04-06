import random


def main():
    level = get_level()
    question = 0
    score = 0
    while question < 10:
        x,y = generate_integer(level)
        try:
            answer = int(input(f"{x} + {y} = "))
            question += 1
            if answer == x + y:
                score += 1
            else:
                attepts = 1
                while attepts < 3:
                    print("EEE")
                    answer = int(input(f"{x} + {y} = "))
                    if answer == x + y:
                        break
                    attepts += 1
        except ValueError:
            print("EEE")
    print(f"Score: {score}")
    

def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level < 1 or level > 3:
                raise ValueError
            else:
                return level
        except ValueError:
            pass


def generate_integer(level):
    if level == 1:
        x = random.randint(0, 9)
        y = random.randint(0, 9)
        return x,y 
    elif level == 2:
        x = random.randint(0, 99)
        y = random.randint(0, 99)
        return x,y
    else:
        x = random.randint(0, 999)
        y = random.randint(0, 999)
        return x,y


if __name__ == "__main__":
    main()