"""Exact coefficient certificate for charged-positive-level-reciprocity.md.

The inputs are free 2-by-2 matrix coefficients, not a scan of VOA families.
Run with: uv run python research/lin-pei-divisibility-2/work/charged-positive-level-reciprocity.py
"""

from math import comb


ZERO = (0, 0, 0, 0)


def binomial(n, k):
    if k < 0:
        return 0
    if n >= 0:
        return comb(n, k) if k <= n else 0
    return (-1) ** k * comb(k - n - 1, k)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def scale(c, x):
    return tuple(c * a for a in x)


def product(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a * e + b * g, a * f + b * h,
            c * e + d * g, c * f + d * h)


def coefficient(family, n, a, i):
    if i < 0:
        return ZERO
    result = ZERO
    for k, matrix in enumerate(family[a]):
        degree = i - a + k
        if degree >= 0:
            weight = (-1) ** degree * binomial(2 * k - n, degree)
            result = add(result, scale(weight, matrix))
    return result


reciprocity_checks = 0
convolution_checks = 0
for n in range(2, 14, 2):
    first = [[(a + 1, k - a, k + 2, a * k + 1)
              for k in range(a + 1)] for a in range(n + 1)]
    second = [[(k + 3, a * k - 1, a + k, 2 * a - k)
               for k in range(a + 1)] for a in range(n + 1)]

    for family in (first, second):
        for a in range(n + 1):
            reflected = 2 * a - n

            def difference(i):
                return add(coefficient(family, n, a, i),
                           scale(-1, coefficient(family, n, a, reflected - i)))

            values = [difference(a - n + 1 + p) for p in range(n)]
            singular = []
            for ell in range(n):
                value = ZERO
                for p in range(ell + 1):
                    value = add(value, scale((-1) ** (ell - p) * comb(ell, p),
                                             values[p]))
                singular.append(value)
            for i in range(-n, 2 * n + 1):
                predicted = ZERO
                for ell, value in enumerate(singular):
                    predicted = add(predicted,
                                    scale(binomial(n - a + i - 1, ell), value))
                assert predicted == difference(i)
                reciprocity_checks += 1

    direct = ZERO
    reduced = ZERO
    for a in range(n + 1):
        b = n - a
        for i in range(n + 1):
            direct = add(direct, product(coefficient(first, n, a, i),
                                         coefficient(second, n, b, n - i)))
        for k in range(a + 1):
            for ell in range(b + 1):
                degree = k + ell
                weight = binomial(2 * n - degree - 1, degree) if degree < n else 0
                reduced = add(reduced, scale(weight, product(first[a][k], second[b][ell])))
    assert direct == reduced
    convolution_checks += 1

fibonacci_checks = 0
for n in range(1, 65):
    previous, current = [0], [1]
    for _ in range(1, 2 * n):
        following = current + [0]
        for degree, value in enumerate(previous):
            following[degree + 1] += value
        while len(following) > 1 and following[-1] == 0:
            following.pop()
        previous, current = current, following
    expected = [comb(2 * n - d - 1, d) for d in range(n)]
    assert current == expected
    two_power = 2 * (n & -n)
    assert all(value % 2 == 0 for d, value in enumerate(current) if d % two_power)
    fibonacci_checks += 1

print(f"Passed {reciprocity_checks} matrix reciprocity comparisons, "
      f"{convolution_checks} complete matrix convolutions, and "
      f"{fibonacci_checks} Fibonacci/parity comparisons.")
