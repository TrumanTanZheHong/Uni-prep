import random

def main():
    while True:
        try:
            lvl = int(input("Level: "))
            if lvl < 1:
                raise ValueError
            else:
                break
        except ValueError:
            pass
    n = random.randint(1, lvl)
    while True:
        try:
            guess = int(input("Guess: "))
            if guess < 1 or guess > lvl:
                raise ValueError
            elif guess == n:
                print("Just right!")
                break
            elif guess < n:
                print("Too small!")
            else:
                print("Too large!")
        except ValueError:
            pass


if __name__ == "__main__":
    main()