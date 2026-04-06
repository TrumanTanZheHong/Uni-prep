import sys
import csv

def main():
    try:
        validate_arguments()
        file_path = sys.argv[1]
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            data = [row for row in reader]
        with open(sys.argv[2], 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['first', 'last', 'house'])
            writer.writeheader()
            for row in data:
                last, first = row['name'].split(", ")
                writer.writerow({'first': first, 'last': last, 'house': row['house']})

    except FileNotFoundError:
        print(f"Could not read {sys.argv[1]}")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

def validate_arguments():
    if len(sys.argv) < 3:
        raise ValueError("Not enough command-line arguments")
    elif len(sys.argv) > 3:
        raise ValueError("Too many command-line arguments")
    elif not sys.argv[1].lower().endswith('.csv') or not sys.argv[2].lower().endswith('.csv'):
        raise ValueError("Not a CSV file")


if __name__ == "__main__":
    main()