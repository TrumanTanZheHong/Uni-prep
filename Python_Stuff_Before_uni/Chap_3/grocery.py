grocery = {}

def main():
    while True:
        try:
            groceryitem = input().strip().title()
            grocery[groceryitem] = grocery.get(groceryitem, 0) + 1

        except EOFError:
            for item in sorted(grocery):
                print(f"{grocery[item]} {item}")
            break    

if __name__ == "__main__":
    main()