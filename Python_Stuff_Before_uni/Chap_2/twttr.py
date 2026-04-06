def main():
    withvowels = input("Input: ")
    
    print("Output: ", end="")
    print(shorten(withvowels))

def shorten(word):
        newword = ""
        for c in word:
            if c.lower() not in ["a", "e", "i", "o", "u"]:
                newword += c
        return newword
        #         print(c, end="")
        # print()

if __name__ == "__main__":
    main()
