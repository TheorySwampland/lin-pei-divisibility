# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Necessary Casimir MLDE checks; no VOA existence assertion."""

from sympy import Poly, Rational, cancel, diff, factor, prod, symbols


c = 48
p3 = -Rational(
    (5 * c + 22) * (3 * c + 46) * (2 * c - 1) * (5 * c + 3) * (7 * c + 68),
    5 * c**4 - 703 * c**3 + 32992 * c**2 - 517172 * c + 3984,
)
assert p3 == 42987519 == 3**2 * 19**2 * 101 * 131
assert p3 + 1 == 42987520

# Tuite--Van use G4=E4/720 and G6=-E6/30240.
a4 = 578 * c - 7
a2 = -Rational(5, 2) * (168 * c**3 + 2979 * c**2 + 15884 * c - 4936) / 720
a1 = Rational(35, 2) * (25 * c**4 + 661 * c**3 + 4368 * c**2 + 10852 * c + 1144) / 30240
a0 = -Rational(75, 16) * c * (14 * c**4 + 425 * c**3 + 3672 * c**2 + 5568 * c + 9216) / 720**2
assert (a4, a2, a1, a0) == (
    27737, -Rational(3275071, 36), Rational(27049703, 216), -56448
)

x = symbols("x")
falling = lambda m: prod(x - Rational(r, 6) for r in range(m))
indicial = a4 * falling(4) + a2 * falling(2) + a1 * falling(1) + a0
cubic = 27737 * x**3 - 83211 * x**2 + 83923 * x - 28224
assert cancel(indicial - (x + 2) * cubic) == 0
assert Poly(cubic, x, modulus=11).is_irreducible
assert all((r**3 - 3 * r**2 - 3 * r + 4) % 11 for r in range(11))
assert Poly(cubic, x).is_irreducible

e2, e4, e6 = symbols("E2 E4 E6")
delta = (e4**3 - e6**2) / 1728
j = e4**3 / delta
f = cancel((j - 744)**2 - 393767)


def dq(expression):
    return cancel(
        diff(expression, e2) * (e2**2 - e4) / 12
        + diff(expression, e4) * (e2 * e4 - e6) / 3
        + diff(expression, e6) * (e2 * e6 - e4**2) / 2
    )


jets = [f]
for r in range(4):
    jets.append(cancel(dq(jets[-1]) - Rational(r, 6) * e2 * jets[-1]))
assert all(not jet.has(e2) for jet in jets)
residual = cancel(a4 * jets[4] + a2 * e4 * jets[2] + a1 * e6 * jets[1] + a0 * e4**2 * f)
assert residual == 0

print("Primary dimension: 42987519; full grade-three dimension: 42987520.")
print("Indicial factorization:", factor(indicial))
print("Cubic irreducibility certificate modulo 11 passed.")
print("Extremal character satisfies the Casimir MLDE exactly.")
