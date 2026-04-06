def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # No punctuation, spaces, or periods allowed (only letters and digits)
    if not s.isalnum():
        return False

    # Minimum 2 and maximum 6 characters
    if not (2 <= len(s) <= 6):
        return False

    # Must start with at least two letters
    if len(s) < 2 or not s[0].isalpha() or not s[1].isalpha():
        return False

    # Digits must come at the end (once a digit appears, all following chars must be digits)
    seen_digit = False
    for c in s:
        if c.isdigit():
            if not seen_digit:
                seen_digit = True
                # first number cannot be '0'
                if c == "0":
                    return False
        else:
            if seen_digit:
                return False

    return True


if __name__ == "__main__":
    main()