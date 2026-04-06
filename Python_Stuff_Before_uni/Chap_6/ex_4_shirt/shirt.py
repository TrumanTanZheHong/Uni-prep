import sys
from PIL import Image

def main():
    try:
        validate_arguments()
        shirt = Image.open("shirt.png")
        photo = Image.open(sys.argv[1])
        size = shirt.size
        photo = photo.resize(size)
        photo.paste(shirt, shirt)
        photo.save(sys.argv[2])
    except FileNotFoundError:
        print("Input does not exist")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

def validate_arguments():
    if len(sys.argv) < 3:
        raise ValueError("Not enough command-line arguments")
    elif len(sys.argv) > 3:
        raise ValueError("Too many command-line arguments")
    elif not sys.argv[1].lower().endswith(('.png', '.jpg', '.jpeg')) or not sys.argv[2].lower().endswith(('.png', '.jpg', '.jpeg')):
        raise ValueError("Not a PNG or JPG file")
    elif sys.argv[1].lower().endswith('png') and sys.argv[2].lower().endswith('jpg'):
        raise ValueError("Cannot convert PNG to JPG")
    elif sys.argv[1].lower().endswith('jpg') and sys.argv[2].lower().endswith('png'):
        raise ValueError("Cannot convert JPG to PNG")


if __name__ == "__main__":
    main()