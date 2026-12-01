from fractions import Fraction
from pathlib import Path


def add(left, right):
    size = max(len(left), len(right))
    result = [Fraction(0) for _ in range(size)]
    for index, value in enumerate(left):
        result[index] += value
    for index, value in enumerate(right):
        result[index] += value
    return trim(result)


def subtract(left, right):
    size = max(len(left), len(right))
    result = [Fraction(0) for _ in range(size)]
    for index, value in enumerate(left):
        result[index] += value
    for index, value in enumerate(right):
        result[index] -= value
    return trim(result)


def multiply(left, right):
    result = [Fraction(0) for _ in range(len(left) + len(right) - 1)]
    for i, left_value in enumerate(left):
        for j, right_value in enumerate(right):
            result[i + j] += left_value * right_value
    return trim(result)


def power(base, exponent):
    result = [Fraction(1)]
    for _ in range(exponent):
        result = multiply(result, base)
    return result


def trim(values):
    values = list(values)
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return values


def quotient_by_grid_divisor(numerator, ratio):
    # Divide by (x - 1)(x - ratio), using exact descending elimination.
    numerator = list(numerator)
    degree = len(numerator) - 1
    if degree < 2:
        raise ValueError("the numerator must have degree at least two")
    quotient = [Fraction(0) for _ in range(degree - 1)]
    for top_degree in range(degree, 1, -1):
        coefficient = numerator[top_degree]
        quotient[top_degree - 2] = coefficient
        numerator[top_degree] -= coefficient
        numerator[top_degree - 1] += (ratio + 1) * coefficient
        numerator[top_degree - 2] -= ratio * coefficient
    if any(value != 0 for value in numerator):
        raise AssertionError("divisibility by the grid divisor failed")
    return trim(quotient)


def scale(values, denominator):
    return [Fraction(value, denominator) for value in values]


def assert_nonnegative(values, name):
    if any(value < 0 for value in values):
        raise AssertionError(f"{name} has a negative coefficient: {values}")


def first_example():
    p = scale([24, 0, 2, 0, 6, 0, 1, 3], 36)
    q = scale([24, 0, 0, 5, 0, 4, 0, 3], 36)
    quotient = quotient_by_grid_divisor(subtract(p, q), Fraction(2))
    expected = scale([0, 0, 1, -1, 1], 36)
    if quotient != expected:
        raise AssertionError(f"unexpected first quotient: {quotient}")
    for n in range(1, 8):
        h_n = quotient_by_grid_divisor(
            subtract(power(p, n), power(q, n)), Fraction(2)
        )
        expected_degree_three = -Fraction(n, 36) * Fraction(24, 36) ** (n - 1)
        if h_n[3] != expected_degree_three:
            raise AssertionError("the first obstruction coefficient changed")
    print("first example: F = x^2(1-x+x^2)/36 and [x^3]H_n < 0 for n=1,...,7")


def second_example():
    p = scale([8, 12, 0, 20, 0, 3, 1], 44)
    q = scale([8, 4, 20, 0, 10, 1, 1], 44)
    h_2 = quotient_by_grid_divisor(
        subtract(power(p, 2), power(q, 2)), Fraction(2)
    )
    h_3 = quotient_by_grid_divisor(
        subtract(power(p, 3), power(q, 3)), Fraction(2)
    )
    h_4 = quotient_by_grid_divisor(
        subtract(power(p, 4), power(q, 4)), Fraction(2)
    )
    assert_nonnegative(h_2, "H_2")
    if h_3[8] >= 0:
        raise AssertionError("the degree-eight obstruction in H_3 disappeared")
    assert_nonnegative(h_4, "H_4")
    h_5 = quotient_by_grid_divisor(
        subtract(power(p, 5), power(q, 5)), Fraction(2)
    )
    assert_nonnegative(h_5, "H_5")
    print("second example: H_2, H_4 and H_5 are coefficientwise nonnegative, while [x^8]H_3 < 0")


if __name__ == "__main__":
    first_example()
    second_example()
