# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Necessary primary-mode identities for the hypothetical extremal c=48 VOA."""

from sympy import Matrix, Rational, divisors, simplify, sinh, symbols


q, z, x, norm = symbols("q z X N")
t = 2 * sinh(z / 2)


# Write the two Laurent coefficients through regular power series.
vacuum = ((z / t) ** 6).series(z, 0, 6).removeO().coeff(z, 4)
fourth = ((z / t) ** 4).series(z, 0, 4).removeO().coeff(z, 2)
second = ((z / t) ** 2).series(z, 0, 2).removeO().coeff(z, 0)
assert vacuum == Rational(1, 30)
assert -(vacuum + fourth / 4 + 3 * second / 8) == Rational(-11, 30)


def eisenstein(weight, precision=9):
    multiplier = {2: -24, 4: 240, 6: -504}[weight]
    return 1 + multiplier * sum(
        sum(d ** (weight - 1) for d in divisors(n)) * q**n
        for n in range(1, precision)
    )


e2, e4, e6 = (eisenstein(weight) for weight in (2, 4, 6))
delta = ((e4**3 - e6**2) / 1728).series(q, 0, 8).removeO()
j = (e4**3 / delta).series(q, 0, 6).removeO()
polynomial4 = j**2 - 1728 * j + 393779
polynomial6 = j**2 - 1008 * j + 61139
a = (-e4 * polynomial4 / 30).series(q, 0, 3).removeO().expand()
moment = ((e6 * polynomial6 - e2 * e4 * polynomial4) / 360)
moment = moment.series(q, 0, 3).removeO().expand()
assert [a.coeff(q, degree) for degree in (-2, -1, 0)] == [
    Rational(-1, 30), 0, Rational(-11, 30)
]
assert all(moment.coeff(q, degree) == 0 for degree in (-2, -1, 0))
assert moment.coeff(q, 1) == -26182
assert moment.coeff(q, 2) == -158525172
assert -26182 + Rational(3, 4) == Rational(-104725, 4)

block = Matrix([[0, -norm / 16], [6, 0]])
gram = Matrix.diag(96, norm)
assert block.T * gram + gram * block == Matrix.zeros(2)
assert simplify(block.charpoly(x).as_expr() - (x**2 + 3 * norm / 8)) == 0
assert (block**2).trace() == -3 * norm / 4
assert 13091 * 8 - 34909 * 3 == 1
assert simplify(13091 * norm - 34909 * 3 * norm / 8 - norm / 8) == 0

print("Vacuum/conformal-line bracket-one coefficients: -1/30 and -11/30.")
print("Primary moment divided by the norm:", moment)
print("Forced grade-three block factor: X^2 + 3*N/8.")
print("Integral characteristic polynomial necessarily implies N in 8Z.")
print("All exact extremal primary-moment checks passed.")
