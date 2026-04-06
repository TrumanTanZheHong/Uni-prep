import sys
from tabulate import tabulate
import csv
menu = []

def main():
    try:
        validate_arguments()
        file_path = sys.argv[1]
        # file_path = input("Enter the path of CSV file: ")
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            menu = [row for row in reader]
            print(tabulate(menu, headers="keys", tablefmt="grid"))

    except FileNotFoundError:
        print("File does not exist")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

def validate_arguments():
    if len(sys.argv) < 2:
        raise ValueError("No command-line arguments")
    elif len(sys.argv) > 2:
        raise ValueError("Too many command-line arguments")
    elif not sys.argv[1].lower().endswith('.csv'):
        raise ValueError("Not a CSV file")

if __name__ == "__main__":
    main()