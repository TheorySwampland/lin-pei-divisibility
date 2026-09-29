# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Exact Moonshine mixed-weight correction, using the prior series builder."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path

from sympy import Matrix, expand, symbols


data = run_path(str(Path(__file__).with_name("redistribution_check.py")))
multiply = data["multiply"]
j, e2 = data["j"], data["e2"]
S, W = data["S"], data["W"]

constants = []
j_power = {0: 1}
for degree in range(1, 4):
    j_power = multiply(j_power, j)
    constants.append(multiply(e2, j_power).get(0, 0))
assert constants == [720, 911520, 1301011200]
gamma = Fraction(1704 * constants[1] - constants[2], constants[0])
assert gamma == 350304

x, c = symbols("x c")
H = x**2 - 1464 * x + 142560
G = x**3 - 1704 * x**2 + 350304 * x
remainder = 34214400 - 143616 * x
assert expand(G - H * (x - 240) - remainder) == 0
P_alpha = -(x - 240)
P_t = 11968 * x - 2851200
assert expand(P_alpha * H + 12 * P_t + G) == 0

assert S[2] == 5765760
assert W[1] == 1 and W[2] == -48
eta2 = 11968 * 768 - 2851200
eta3 = -S[2] - 48 * 11968
assert eta2 == 6340224
assert eta3 == -eta2

gram = Matrix([[5 * c, 3 * c], [3 * c, c * (c + 8) / 2]])
K = Matrix([[36, 6 * (c + 8)], [-60, -36]])
assert (K.T * gram + gram * K).applyfunc(expand) == Matrix.zeros(2)
assert expand((K * K).trace() + 144 * (5 * c + 22)) == 0
Q9 = (12 * (2 * c - 1) * K).subs(c, 24)
assert Q9 != Matrix.zeros(2)
vacuum_trace = (Q9 * Q9).trace()
assert vacuum_trace < 0

print("Weight-nine anomaly polynomial: j^3 - 1704 j^2 + 350304 j")
print("Mixed correction profile / alpha: (6340224, -6340224)")
print(f"Raw weight-nine vacuum grade-four squared trace: {vacuum_trace}")
print("All exact mixed redistribution checks passed.")
