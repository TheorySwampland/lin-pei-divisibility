# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Exact conformal-line Ward coefficient and charge-48 kernel split."""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path

from sympy import Rational, diff, expand, factor, simplify, sinh, symbols


x, y, z, c, n, htrace = symbols("x y z c N H")
for weight in (2, 3, 7):
    f = (x-y)**(-2*weight)

    def ward(mode, value):
        return (x**(mode+1)*diff(value, x)+y**(mode+1)*diff(value, y)
                +(mode+1)*weight*(x**mode+y**mode)*value)

    ratio = simplify(ward(2, ward(-2, f))/f)
    t_squared = (x-y)**2/(x*y)
    assert factor(ratio + weight*t_squared*(weight*t_squared+2)) == 0

laurent = {}
for weight in (5, 6, 7):
    laurent[weight] = ((z/(2*sinh(z/2)))**(2*weight)).series(
        z, 0, 2*weight).removeO().coeff(z, 2*weight-2)
assert laurent == {5: Rational(1, 630), 6: Rational(-1, 2772), 7: Rational(1, 12012)}
omega_trace = -(laurent[7]+Rational(28,48)*laurent[6]+Rational(98,48)*laurent[5])
assert omega_trace == Rational(-17, 5460)

with redirect_stdout(StringIO()):
    data = run_path(str(Path(__file__).with_name("redistribution_check.py")))
j, delta = data["j"], data["delta"]
multiply, add, scale = (data[key] for key in ("multiply", "add", "scale"))
base = multiply(delta, add(multiply(multiply(j,j),j), scale(multiply(j,j),-2208)))
assert base[0] == -1034568
alpha = -n/12012
gamma = omega_trace*n+htrace-alpha*base[0]
assert simplify(gamma - (-Rational(5173027,60060)*n+htrace)) == 0
constant = 711624960*alpha-720*gamma
assert simplify(constant-(Rational(33290928,12012)*n-720*htrace)) == 0

g25, g34 = Rational(-59723,693), Rational(-99454,1155)
vacuum_gamma = Rational(-5173027,60060)
assert g25-vacuum_gamma == Rational(-809,16380)
assert g34-vacuum_gamma == Rational(43,1820)
assert g25-g34 == Rational(-23,315)
print("Conformal-line contraction trace: -17/5460 times the primary norm.")
print("Kernel split: norm times gap polynomial plus H times Delta(j-720).")
print("Tensor H values: -809/16380 and 43/1820.")
print("All exact kernel-primary trace checks passed.")
