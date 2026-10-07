"""Verify the two finite Fibonacci row certificates in the companion note.

Run with uv run research/lin-pei-divisibility/msg/2026-10-07-nonpointed-transfer-check.py.
No external package is needed. Tuples are coefficients of 1,z,z^2,z^3,
where z^4+z^3+z^2+z+1=0 over F_p, for p=2 or p=3.
"""

from itertools import product


def check(prime):
    zero = (0, 0, 0, 0)
    one = (1, 0, 0, 0)
    z = (0, 1, 0, 0)

    def add(a, b):
        return tuple((x + y) % prime for x, y in zip(a, b))

    def neg(a):
        return tuple(-x % prime for x in a)

    def subtract(a, b):
        return add(a, neg(b))

    def multiply(a, b):
        coefficients = [0] * 7
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                coefficients[i + j] += x * y
        for i in range(6, 3, -1):
            for j in range(1, 5):
                coefficients[i - j] -= coefficients[i]
        return tuple(x % prime for x in coefficients[:4])

    def power(a, exponent):
        result = one
        while exponent:
            if exponent % 2:
                result = multiply(result, a)
            a = multiply(a, a)
            exponent //= 2
        return result

    def inverse(a):
        assert a != zero
        result = power(a, prime**4 - 2)
        assert multiply(a, result) == one
        return result

    def total(values):
        result = zero
        for value in values:
            result = add(result, value)
        return result

    phi = add(add(one, z), power(z, 4))
    delta = add(phi, add(one, one))
    block = ((one, phi), (phi, neg(one)))
    labels = list(product(range(2), repeat=4))
    s_matrix = []
    twist = []
    for label in labels:
        row = []
        for other in labels:
            value = inverse(multiply(delta, delta))
            for i, j in zip(label, other):
                value = multiply(value, block[i][j])
            row.append(value)
        s_matrix.append(row)
        i, j, k, l = label
        twist.append(power(z, (2 * (i + j - k - l)) % 5))
    a = [one if i == k and j == l else zero for i, j, k, l in labels]
    b = [one if i == l and j == k else zero for i, j, k, l in labels]

    if prime == 3:
        certificate = [
            (1, 2, 1, 1), (1, 0, 0, 2), (1, 0, 0, 2), (1, 0, 1, 2),
            (2, 0, 1, 0), (0, 0, 1, 2), (2, 1, 2, 2), (2, 2, 1, 1),
            (2, 2, 2, 1), (2, 1, 1, 0),
        ] + [zero] * 6
        matrix = [
            [subtract(multiply(s_matrix[i][j], twist[j]), one if i == j else zero)
             for j in range(16)] for i in range(16)
        ]
        target = [subtract(add(y, y), x) for x, y in zip(a, b)]
    else:
        assert prime == 2
        certificate = [zero] * 16
        for index in (0, 5):
            certificate[index] = one
        for index in (2, 7):
            certificate[index] = (1, 0, 1, 1)
        matrix = [
            [subtract(s_matrix[i][j], one if i == j else zero)
             for j in range(16)] for i in range(16)
        ]
        target = [neg(x) for x in a]

    actual = [
        total(multiply(certificate[i], matrix[i][j]) for i in range(16))
        for j in range(16)
    ]
    assert actual == target
    print(f"PASS modulo {prime}: all 16 row-certificate coordinates agree")


if __name__ == "__main__":
    check(3)
    check(2)
