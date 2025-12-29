from __future__ import annotations

from pathlib import Path


def digit_sum_of_two_digit_integer(n: int) -> int:
    """
    Return the sum of digits for a two-digit integer in [10, 99].
    """
    if n < 10 or n > 99:
        raise ValueError(f"Expected a two-digit integer in [10, 99], got {n}")
    return (n // 10) + (n % 10)


def max_two_digit_integer_from_lines(lines: list[str]) -> int | None:
    """
    Parse unsigned integers from lines and return the maximum two-digit integer (10..99).
    Returns None if no two-digit integer exists in the input.
    """
    best: int | None = None
    for raw in lines:
        s = raw.strip()
        if not s:
            continue
        n = int(s)
        if n < 0:
            raise ValueError(f"Expected unsigned integer, got {n}")
        if 10 <= n <= 99 and (best is None or n > best):
            best = n
    return best


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        raise SystemExit("Usage: python3 main.py <path-to-input-file>")

    input_path = Path(sys.argv[1])
    lines = input_path.read_text(encoding="utf-8").splitlines()

    best = max_two_digit_integer_from_lines(lines)
    # If there is no two-digit integer in the input, define the digit-sum as 0.
    print(0 if best is None else digit_sum_of_two_digit_integer(best))
