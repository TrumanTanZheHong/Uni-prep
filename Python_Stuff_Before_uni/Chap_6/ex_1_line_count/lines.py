import sys

def main():
    # file_path = input("Enter the path of a python file: ")

    try:
        validate_arguments()
        file_path = sys.argv[1]
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            actual_lines = len(lines) - checkforblanklines(file_path)
            print(f"Number of lines in {file_path}: {actual_lines}")
    except FileNotFoundError:
        print("File does not exist")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

def checkforblanklines(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        blank_lines = sum(1 for line in lines if line.strip() == '' or line.strip().startswith('#'))
        return blank_lines

def validate_arguments():
    if len(sys.argv) > 2:
        raise ValueError("Too many command-line arguments")
    elif len(sys.argv) < 2:
        raise ValueError("Too few command-line arguments")
    elif not sys.argv[1].lower().endswith('.py'):
        raise ValueError("Not a Python file")
    

if __name__ == "__main__":
    main()