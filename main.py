def biggest_two_digit_integer(digits: str) -> int:
    # Linear scan for largest non-terminating digit
    if len(digits) < 2:
        raise ValueError("Input must contain at least 2 digits")

    best_first_digit = None
    best_first_index = None

    i = 0
    while i < len(digits) - 1:
        d = int(digits[i])
        if best_first_digit is None or d > best_first_digit:
            best_first_digit = d
            best_first_index = i
        i += 1

    # Linear scan for the largest following digit
    best_second_digit = None

    j = best_first_index + 1
    while j < len(digits):
        d = int(digits[j])
        if best_second_digit is None or d > best_second_digit:
            best_second_digit = d
        j += 1

    # Create the integer from the result of linear scan
    return best_first_digit * 10 + best_second_digit


if __name__ == "__main__":
    import sys

    total = 0

    if len(sys.argv) >= 2:
        with open(sys.argv[1], "r", encoding="utf-8") as f:
            lines = f.readlines()
    else:
        lines = sys.stdin.readlines()

    for raw in lines:
        s = raw.strip()
        if not s:
            continue
        if not s.isdigit():
            raise ValueError(f"Invalid unsigned integer line: {s!r}")
        total += biggest_two_digit_integer(s)

    print(total)
