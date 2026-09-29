# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Exact tensor Griess moments and charge-48 pole-one scalar profiles."""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from pathlib import Path
from runpy import run_path

from sympy import Rational, simplify, symbols


with redirect_stdout(StringIO()):
    data = run_path(str(Path(__file__).with_name("redistribution_check.py")))
multiply, add, scale = (data[key] for key in ("multiply", "add", "scale"))
j, J, e2, Dj = (data[key] for key in ("j", "J", "e2", "Dj"))
e4 = dict(enumerate(data["e4"]))

first = multiply(e2, Dj)
second = multiply(e4, add(j, {0: -1008}))
assert [first[k] for k in (-1, 0, 1)] == [-1, 24, 196956]
assert [second[k] for k in (-1, 0, 1)] == [1, -24, 135684]
moment = scale(add(first, second), Fraction(1, 72))
assert moment.get(-1, 0) == 0 and moment.get(0, 0) == 0
assert moment[1] == 4620

character = multiply(J, J)
d = character[0]
assert d == 393768 and character[1] == 42987520
total = Rational(d - 72, 3)
assert total == 131232

primary_parameter = -Rational(4620, 24) + Rational(d, 144)
relative_parameter = -Rational(4*d, 24*24) + Rational(d, 144)
assert primary_parameter == 2542 and relative_parameter == 0


def profile(parameter):
    beta2 = -5040 + Rational(128)*(d + 377928)/(parameter + 3300)
    return beta2, total - beta2


assert profile(2542) == (Rational(1507248, 127), Rational(15159216, 127))
assert profile(0) == (Rational(6845424, 275), Rational(29243376, 275))
assert all(value.q > 1 for value in profile(2542) + profile(0))

D, R, N, m = symbols("D R N m")
tensor_ratio = -(4620*D + Rational(d, 6)*R)/(24*(D+R)) + Rational(d, 144)
assert simplify(tensor_ratio - 2542*D/(D+R)) == 0
chosen_D = m*N/2542
chosen_R = N*(1-m/2542)
assert simplify(chosen_D + chosen_R) == N
assert simplify(2542*chosen_D/(chosen_D+chosen_R)) == m

bad_D = Rational(-1650, 1271)
bad_a_square = Rational(2921, 30504)
assert bad_D + 24*bad_a_square == 1
assert 2542*bad_D == -3300
assert profile(Rational(570452, 35)) == (0, 131232)

factor_moment = scale(add(multiply(e2, J), Dj), Fraction(1, 6))
tensor_moment = scale(multiply(J, factor_moment), 2)
expected = scale(add(multiply(e2, character), multiply(J, Dj)), Fraction(1, 3))
assert all(tensor_moment.get(k, 0) == expected.get(k, 0) for k in range(-2, 11))
assert tensor_moment.get(-2, 0) == 0 and tensor_moment[-1] == -8
assert tensor_moment[0] == total
beta2 = 2*(264*21 - 24*25)
beta3 = total - beta2
assert (beta2, beta3) == (9888, 121344)
assert beta2 % 2 == 0 and beta3 % 2 == 0

print("Factor Griess trace / invariant norm: 4620.")
print("One-factor primary profile:", profile(2542))
print("Relative conformal profile:", profile(0))
print("Tuned actual primary profile:", profile(Rational(570452, 35)))
print("Factor-state pole-one profile:", (beta2, beta3))
print("All exact tensor Griess moment checks passed.")
