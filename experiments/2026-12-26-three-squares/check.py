"""Compare the numbers that are not sums of three squares with 4^a(8b + 7).

    python experiments/2026-12-26-three-squares/check.py
"""

from math import isqrt

LIMIT = 10_000


def not_sums(limit):
    squares = [x * x for x in range(isqrt(limit) + 1)]
    two = {p + q for p in squares for q in squares if p + q <= limit}
    three = {p + q for p in two for q in squares if p + q <= limit}
    return [n for n in range(limit + 1) if n not in three]


def of_the_form(limit):
    found, power = [], 1
    while power * 7 <= limit:
        found += range(power * 7, limit + 1, power * 8)
        power *= 4
    return sorted(found)


def main():
    counted, formula = not_sums(LIMIT), of_the_form(LIMIT)
    print(f"n from 0 to {LIMIT}")
    print(f"not a sum of three squares: {len(counted)}")
    print(f"of the form 4^a(8b + 7):    {len(formula)}")
    print(f"lists identical: {counted == formula}")
    print("first terms:", ",".join(map(str, counted[:12])))


if __name__ == "__main__":
    main()
