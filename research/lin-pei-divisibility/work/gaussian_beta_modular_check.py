"""Check the rank-48 Gaussian anisotropic-coset modular relation exactly.

Run with ``uv run gaussian_beta_modular_check.py``. No dependency is needed.
The q-series variable is t = q**(1/2); all arithmetic is integral or rational.
"""

from fractions import Fraction
from math import comb, isqrt


DEGREE = 5


def multiply(left, right):
    result = [0] * (DEGREE + 1)
    for i, value in enumerate(left):
        for j, other in enumerate(right[: DEGREE + 1 - i]):
            result[i + j] += value * other
    return result


def power(series, exponent):
    result = [1] + [0] * DEGREE
    for _ in range(exponent):
        result = multiply(result, series)
    return result


def add(left, right, factor=1):
    return [a + factor * b for a, b in zip(left, right)]


theta3 = [0] * (DEGREE + 1)
for value in range(-isqrt(DEGREE), isqrt(DEGREE) + 1):
    theta3[value * value] += 1
X = power(theta3, 4)
Y = [(-1) ** index * value for index, value in enumerate(X)]


def basis(index):
    # (x-y) (x+y)**(11-2*index) (x*y)**index.
    result = {}
    degree = 11 - 2 * index
    for exponent in range(degree + 1):
        coefficient = comb(degree, exponent)
        i, j = degree - exponent + index, exponent + index
        result[i + 1, j] = result.get((i + 1, j), 0) + coefficient
        result[i, j + 1] = result.get((i, j + 1), 0) - coefficient
    return result


def transform_s(polynomial):
    # Weight 24 means the common minus sign in x|S=-x, y|S=-(x-y)
    # disappears. Thus substitute x -> x and y -> x-y.
    result = {}
    for (i, j), coefficient in polynomial.items():
        for exponent in range(j + 1):
            key = i + j - exponent, exponent
            result[key] = result.get(key, 0) + (
                coefficient * (-1) ** exponent * comb(j, exponent)
            )
    return result


def evaluate(polynomial):
    result = [0] * (DEGREE + 1)
    for (i, j), coefficient in polynomial.items():
        result = add(result, multiply(power(X, i), power(Y, j)), coefficient)
    return result


def check_relation(series, transformed):
    expected = (
        -450 * series[1]
        - 28 * series[3]
        + 786432 * transformed[0]
        + 92160 * transformed[1]
        + 8192 * transformed[2]
        + 512 * transformed[3]
    )
    assert series[5] == expected, (series[5], expected)


def main():
    print("j | a1 | a3 | a5 | b0 | b1 | b2 | b3")
    for index in range(6):
        polynomial = basis(index)
        series = evaluate(polynomial)
        transformed = evaluate(transform_s(polynomial))
        check_relation(series, transformed)
        row = [index, series[1], series[3], series[5], *transformed[:4]]
        print(" | ".join(map(str, row)))

    # Independent actual-lattice family: the 12-fold orthogonal sum D4**12.
    # D4 has theta0=(X+Y)/2 and three identical nonzero coset thetas
    # theta1=(X-Y)/2. An anisotropic discriminant element has an odd number
    # k of nonzero coordinates. Under S the rank-48 vector has factor 2**-12.
    theta0 = [Fraction(value, 2) for value in add(X, Y)]
    theta1 = [Fraction(value, 2) for value in add(X, Y, -1)]
    for count in range(1, 13, 2):
        series = multiply(power(theta0, 12 - count), power(theta1, count))
        fourier = multiply(
            power(add(theta0, theta1, 3), 12 - count),
            power(add(theta0, theta1, -1), count),
        )
        transformed = [value / 4096 for value in fourier]
        check_relation(series, transformed)
        beta = [value / 4 for value in series]
        hat_beta = [value / 4 for value in fourier]
        assert beta[5] == (
            48
            - 450 * beta[1]
            - 28 * beta[3]
            + Fraction(45, 2) * hat_beta[1]
            + 2 * hat_beta[2]
            + Fraction(1, 8) * hat_beta[3]
        )
    print("PASS: six modular-basis identities and six actual D4**12 coset checks")


if __name__ == "__main__":
    main()
