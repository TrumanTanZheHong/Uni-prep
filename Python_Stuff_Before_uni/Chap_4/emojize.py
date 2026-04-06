import emoji
# import sys
# import requests

def main():
    emoji_input = input("Input: ").strip().lower()
    print(emoji.emojize(f"Output: {emoji_input}", language="alias"))

if __name__ == "__main__":
    main()