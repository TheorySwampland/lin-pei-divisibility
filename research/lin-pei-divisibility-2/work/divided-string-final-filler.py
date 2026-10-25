# /// script
# dependencies = ["sympy"]
# ///
"""Actual final-compensator certificate for (F_6+F_3)z and F_4z.

Run with: uv run research/lin-pei-divisibility-2/work/divided-string-final-filler.py

Only the indicated traces are computed. The imported modules contribute pure
PBW and state-mode functions; their certificate entry points are not executed.
"""

from math import comb, factorial
from pathlib import Path
import runpy

import sympy as sp


engine = runpy.run_path(Path(__file__).with_name("finite-secondary-kernel.py"))
kappa, n = sp.symbols("kappa n")
x, c = engine["x"], engine["c"]
polynomial_r = 4200 * kappa**2 + 6610 * kappa - 251
state = {
    (8,): -(2520 * kappa**2 + 4630 * kappa - 543) / (4 * polynomial_r),
    (6, 2): -(600 * kappa**2 + 1138 * kappa + 67) / polynomial_r,
    (5, 3): -(252 * kappa - 487) / (2 * polynomial_r),
    (4, 4): 9 * (168 * kappa**2 + 530 * kappa - 167) / (8 * polynomial_r),
    (4, 2, 2): -(2520 * kappa**2 + 6942 * kappa - 557) / (4 * polynomial_r),
    (3, 3, 2): (930 * kappa - 127) / (2 * polynomial_r),
    (2, 2, 2, 2): sp.Rational(1, 24),
}


def trace_string(power, level):
    return sp.cancel(sum(
        coefficient * engine["trace"]((2,) * power + word, level).subs(c, 2 * kappa)
        / factorial(power)
        for word, coefficient in state.items()
    ))


def newton(polynomial):
    cleared = sp.Poly(sp.cancel(polynomial_r * polynomial), x)
    values = [sp.cancel(cleared.eval(h).subs(kappa, 12 * n)) for h in range(cleared.degree() + 1)]
    coefficients = []
    for index in range(cleared.degree() + 1):
        coefficients.append(sp.factor(sum(
            (-1) ** (index - h) * comb(index, h) * values[h]
            for h in range(index + 1)
        )))
    return coefficients


def mod_three(polynomial):
    residue = {}
    for index, coefficient in enumerate(newton(polynomial)):
        numerator, denominator = coefficient.as_numer_denom()
        denominator = int(denominator)
        assert denominator % 3
        reduced = sp.Poly(numerator * pow(denominator, -1, 3), n, modulus=3).as_expr()
        if reduced:
            residue[index] = reduced
    return residue


def main():
    pz = sp.cancel(sum(
        coefficient * engine["vacuum"]["highest_weight_value"](word, x)
        for word, coefficient in state.items()
    ))
    strings = {
        j: sp.cancel(pz * sp.prod(x + 8 + 2 * i for i in range(j)) / factorial(j))
        for j in (3, 4, 6)
    }
    obstruction = 0
    for j in (3, 6):
        t1, t2 = trace_string(j, 1), trace_string(j, 2)
        raw = sp.cancel(t2 - t1 - strings[j])
        normalized = sp.cancel(raw - raw.subs(x, 0))
        obstruction += normalized
        print("Computed G F_" + str(j) + " z.", flush=True)
    raw_d = sp.cancel(trace_string(4, 1) - strings[4])
    obstruction = sp.cancel(obstruction + raw_d - raw_d.subs(x, 0))
    residue = {5: -1, 7: 1}
    assert mod_three(obstruction) == residue
    assert mod_three(strings[6]) == residue
    quotient = sp.cancel((obstruction - strings[6]) / 3)
    quotient_coefficients = newton(quotient)
    assert quotient_coefficients[0] == 0
    for coefficient in quotient_coefficients:
        numerator, denominator = coefficient.as_numer_denom()
        assert int(denominator) % 3
        assert sp.Poly(numerator, n).domain == sp.ZZ

    # Multiplying by R changes no residue: R(12n)=1 modulo three.
    assert sp.Poly(polynomial_r.subs(kappa, 12 * n), n, modulus=3).as_expr() == 1
    print("H = G((F_6+F_3)z)+D(F_4z) has Newton residue -b_5+b_7.")
    print("P(F_6z) has the same residue, uniformly in n.")
    print("Every Newton coefficient of R*(H-P(F_6z))/3 lies in Z_(3)[n].")
    print("The actual final-compensator polynomial certificate passed.")


if __name__ == "__main__":
    main()
