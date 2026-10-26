"""Exact finite coefficient check for charged-cross-grade-singular-return.md.

Free matrix inputs check the convolution and its endpoint coefficients;
no VOA-family divisibility claim is tested.
"""

from math import comb


ZERO = (0, 0, 0, 0)
IDENTITY = (1, 0, 0, 1)


def choose(n, k):
    if k < 0:
        return 0
    if n >= 0:
        return comb(n, k) if k <= n else 0
    return (-1) ** k * comb(k - n - 1, k)


def plus(x, y):
    return tuple(a + b for a, b in zip(x, y))


def scale(c, x):
    return tuple(c * a for a in x)


def times(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a * e + b * g, a * f + b * h,
            c * e + d * g, c * f + d * h)


coefficient_checks = 0
convolution_checks = 0
for h in range(1, 9):
    n = 2 * h
    neutral = [(ell + 1, 2 - ell, ell * ell, 3 * ell + 1)
               for ell in range(n)]

    def p(a):
        value = ZERO
        for ell, matrix in enumerate(neutral):
            value = plus(value, scale(choose(a - 1, ell), matrix))
        return value

    def q(b):
        value = ZERO
        for degree in range(1, h, 2):
            matrix = (degree + 1, h - degree, degree * h, 1 - degree)
            value = plus(value, scale((b - h) ** degree, matrix))
        return value

    same_charge = []
    for t in range(h):
        value = ZERO
        for j in range(t + 1):
            value = plus(value, scale((-1) ** (t - j) * comb(t, j), q(j + 1)))
        same_charge.append(value)

    low = [IDENTITY] + [(b + 1, h - b, b * b, h + b)
                        for b in range(1, h + 1)]

    def reflected(b):
        if b < 0:
            return ZERO
        if b <= h:
            return low[b]
        if b <= n:
            return plus(low[n - b], q(b))
        return q(b)

    def regular(a):
        if a > h:
            return ZERO
        if a == 0:
            return plus(IDENTITY, scale(-1, p(0)))
        return (a + 2, a * h, 1 - a, 2 * h - a)

    direct = ZERO
    reduced = ZERO
    for a in range(2 * n + 1):
        b = 2 * n - a
        direct = plus(direct, times(plus(p(a), regular(a)), reflected(b)))
    for ell in range(n):
        for t in range(h):
            actual = sum(choose(a - 1, ell) * choose(2 * n - a - 1, t)
                         for a in range(2 * n + 1))
            weight = (choose(2 * n - 1, ell + t + 1)
                      + (-1) ** ell * choose(2 * n - 1, t)
                      + (-1) ** t * choose(2 * n - 1, ell))
            assert actual == weight
            reduced = plus(reduced, scale(weight, times(neutral[ell], same_charge[t])))
            coefficient_checks += 1
    for a in range(h + 1):
        reduced = plus(reduced, times(regular(a), q(2 * n - a)))
    for c in range(n + 1):
        reduced = plus(reduced, times(p(n + c), reflected(c)))
    assert direct == reduced
    convolution_checks += 1

print(f"Passed {coefficient_checks} endpoint-aware Vandermonde checks "
      f"and {convolution_checks} complete noncommuting matrix convolutions.")
