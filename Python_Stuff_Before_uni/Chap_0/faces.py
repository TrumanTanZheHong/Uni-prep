
def main():
    greeting = input()
    print(convert(greeting))

def convert(emoji=""):
        emoji = emoji.replace(":)", "🙂")
        emoji = emoji.replace(":(", "🙁")
        return emoji

main()