# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Exact scalar checks for the charge-48 mixed primary Casimir formula."""

from math import comb

from sympy import Matrix, Rational, bernoulli, factorial, simplify, solve, symbols


def ward_coefficient(s):
    """Coefficient of G_(s+4) Z(a[s]u), after the bracket Ward reduction."""
    coefficient = -60 * comb(s + 3, s + 1) * (8 if s == 0 else 6 * (s + 1))
    for m in range(1, s + 1):
        action = 8 - m if s == m else 6 * (s - m + 1) - m
        coefficient -= (
            12 * (-1) ** m * (m + 2) ** 2 * (m + 1)
            * comb(s + 3, s - m + 1) * action
        )
    return coefficient


assert [ward_coefficient(s) for s in (0, 2, 4, 6, 8)] == [
    -1440, -4320, -20160, -60480, -142560
]
g6 = -bernoulli(6) / factorial(6)
g8 = -bernoulli(8) / factorial(8)
assert ward_coefficient(2) * g6 == Rational(1, 7)
assert ward_coefficient(4) * g8 == -Rational(1, 60)

k4, k6, eta = symbols("k4 k6 eta")
relations = solve([
    -k4 / 60 - 7 * eta / 12,
    k6 / 7 - 5 * eta / 12,
], (k4, k6))
assert relations == {k4: -35 * eta, k6: Rational(35, 12) * eta}

# Finite coefficient arithmetic for holomorphic E4, E6, Delta and their derivative.
ORDER = 5


def sigma(n, power):
    return sum(d**power for d in range(1, n + 1) if n % d == 0)


def multiply(a, b):
    return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(ORDER + 1)]


e2 = [1] + [-24 * sigma(n, 1) for n in range(1, ORDER + 1)]
e4 = [1] + [240 * sigma(n, 3) for n in range(1, ORDER + 1)]
e6 = [1] + [-504 * sigma(n, 5) for n in range(1, ORDER + 1)]
e4cube = multiply(multiply(e4, e4), e4)
e6square = multiply(e6, e6)
delta = [(a - b) / Rational(1728) for a, b in zip(e4cube, e6square)]
abase = [a - 720 * b for a, b in zip(e4cube, delta)]
assert abase[:3] == [1, 0, 196560]
assert abase == [Rational(7, 12) * a + Rational(5, 12) * b for a, b in zip(e4cube, e6square)]
trace = [(a - b) / Rational(12) for a, b in zip(multiply(e2, abase), multiply(multiply(e4, e4), e6))]
assert trace[:3] == [0, 0, 32760]
assert trace == [Rational(k, 12) * coefficient for k, coefficient in enumerate(abase)]

# Delta^-1 starts q^-1 + 24; this is enough for the holomorphic residue.
assert e2[1] + 24 == 0
assert e4cube[1] == 720

c, N, d, casimir = symbols("c N d casimir", nonzero=True)
gram = Matrix([[5 * c, 3 * c], [3 * c, c * (c + 8) / 2]])
vacuum_coefficients = gram.inv() * Matrix([6 * N, 8 * N])
B = 44 * N / (c * (5 * c + 22))
assert simplify(vacuum_coefficients[1] - B) == 0

# f=q^-2+d+O(q), so CT(E2 Df)=144 and CT(E4 f)=d+2160.
assert (-2) * e2[2] == 144
assert e4[2] == 2160
moment = (
    B * (-Rational(144, 6) + c * (d + 2160) / 1440)
    + N * 144 / (3 * c) - N * (d + 2160) / 720 + casimir
).subs(c, 48)
assert simplify(moment + (d + 1440) * N / 786 - casimir) == 0
m = simplify(-moment / (24 * N) + d / 144)
assert simplify(m - (11 * d + 120) / 1572 + casimir / (24 * N)) == 0

# Charge-24 consistency: f=J, CT(E2 DJ)=24, CT(E4 J)=240;
# all primary-four traces have constant coefficient zero at this charge.
charge24_moment = (
    B * (-Rational(24, 6) + c * 240 / 1440)
    + N * 24 / (3 * c) - N * 240 / 720
).subs(c, 24)
assert simplify(charge24_moment) == 0

print("Ward coefficients and mixed eta relation: exact check passed.")
print("Mixed trace starts 32760 eta q^2; residue check passed.")
print("Level-four Gram coefficient and charge-48 Casimir moment: exact check passed.")
