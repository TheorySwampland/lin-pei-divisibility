# /// script
# dependencies = ["sympy"]
# ///
"""Universal coordinate-chart and state-polynomial calculation in weight eight.

Run with: uv run research/lin-pei-divisibility-2/work/weight-eight-coordinate-glue.py

This is a symbolic calculation at arbitrary central charge c=2*kappa.
It does not enumerate target VOAs or specialize a family of characters.
"""

from pathlib import Path
import runpy

import sympy as sp


base = runpy.run_path(
    Path(__file__).with_name("stress-block-norm-obstruction.py")
)
kappa, highest_weight = sp.symbols("kappa x")
central_charge = base["central_charge"]

# Every flow coefficient needed through total coordinate weight eight is
# integral at three. The coefficient of its first parameter is one.
for mode in range(2, 9):
    assert sp.binomial(sp.Rational(1, mode), 1) * mode == 1
    for power in range(1, 8 // mode + 1):
        coefficient = sp.binomial(sp.Rational(1, mode), power) * mode**power
        assert int(sp.denom(coefficient)) % 3 != 0

basis = base["partition"](8)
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
assert tuple(state) == basis


def positive_action(mode, vector):
    output = {}
    for word, coefficient in vector.items():
        for target, value in base["action"](mode, word).items():
            output[target] = output.get(target, 0) + coefficient * value.subs(
                central_charge, 2 * kappa
            )
    return {
        word: sp.factor(value)
        for word, value in output.items()
        if sp.factor(value) != 0
    }


def zhu_polynomial(vector):
    return sp.factor(
        sum(
            coefficient * base["highest_weight_value"](word, highest_weight)
            for word, coefficient in vector.items()
        )
    )


for row in basis[:-1]:
    pairing = sum(
        coefficient * base["pairing"](row, word).subs(
            central_charge, 2 * kappa
        )
        for word, coefficient in state.items()
    )
    assert sp.factor(pairing) == 0
for mode in (1, 3, 4, 5, 6, 7, 8):
    assert positive_action(mode, state) == {}

coefficient_a = 5040 * kappa**2 - 996 * kappa + 918
coefficient_b = 2424 * kappa**2 - 1402 * kappa - 829
coefficient_c = 432 * kappa**2 + 156 * kappa - 6
x = highest_weight
polynomial_p = x * (
    polynomial_r * x**3 + coefficient_a * x**2
    + coefficient_b * x + coefficient_c
) / (24 * polynomial_r)
assert sp.factor(zhu_polynomial(state) - polynomial_p) == 0

polynomial_l2 = zhu_polynomial(positive_action(2, state))
polynomial_l22 = zhu_polynomial(
    positive_action(2, positive_action(2, state))
)
expected_l2 = x * (3 * kappa + 23) * (10 * kappa + 3) * (
    140 * kappa * x**2 + 84 * kappa * x + 16 * kappa
    + 29 * x**2 - 57 * x - 2
) / (6 * polynomial_r)
expected_l22 = x * (
    (3 * kappa + 23) * (4 * kappa - 1)
    * (7 * kappa + 34) * (10 * kappa + 3) * (5 * x + 1)
) / (2 * polynomial_r)
assert sp.factor(polynomial_l2 - expected_l2) == 0
assert sp.factor(polynomial_l22 - expected_l22) == 0

trace1 = sp.cancel((1 + 28 / x) * polynomial_p)
verma_gram = sp.Matrix(
    [[4 * x + kappa, 6 * x], [6 * x, 4 * x * (2 * x + 1)]]
)
return_matrix = sp.Matrix(
    [
        [
            (4 * x + kappa + 224) * polynomial_p
            + 26 * polynomial_l2 + polynomial_l22,
            (6 * x + 1008) * polynomial_p + 42 * polynomial_l2,
        ],
        [
            (6 * x + 1008) * polynomial_p + 42 * polynomial_l2,
            (8 * x**2 + 452 * x + 3248) * polynomial_p,
        ],
    ]
)
trace2 = sp.cancel(sp.trace(verma_gram.inv() * return_matrix))
sp.Poly(trace1, x)
sp.Poly(trace2, x)
assert sp.factor(trace1.subs(x, 0) - polynomial_p.subs(x, 1)) == 0
assert sp.factor(trace2.subs(x, 0) - trace1.subs(x, 1)) == 0

polynomial_d = sp.cancel(trace1 - polynomial_p - polynomial_p.subs(x, 1))
normalized2 = sp.cancel(trace2 - trace1 - polynomial_p)
polynomial_g = sp.cancel(normalized2 - normalized2.subs(x, 0))
expected_d = 7 * x * (
    polynomial_r * x**2 + coefficient_a * x + coefficient_b
) / (6 * polynomial_r)
coefficient_j = (
    4200 * kappa**3 + 146050 * kappa**2 + 98673 * kappa + 8126
)
coefficient_k = (
    840 * kappa**3 + 98498 * kappa**2 - 42689 * kappa - 14893
)
expected_g = x * (
    7 * polynomial_r * x**2 + coefficient_j * x + coefficient_k
) / (2 * polynomial_r)
assert sp.factor(polynomial_d - expected_d) == 0
assert sp.factor(polynomial_g - expected_g) == 0

evaluation1 = 7 * (72 * kappa**2 + 26 * kappa - 1) / polynomial_r
assert sp.factor(polynomial_p.subs(x, 1) - evaluation1) == 0
assert sp.factor(polynomial_d.subs(x, 1) - 27 * evaluation1) == 0
assert sp.factor(
    polynomial_p.subs(x, 2) - 82 * kappa * (60 * kappa + 47) / polynomial_r
) == 0
assert evaluation1.subs(kappa, 0) == sp.Rational(7, 251)
unit8 = (
    (3 * kappa + 23) * (7 * kappa + 34)
    * (4 * kappa - 1) * (5 * kappa + 11)
) / (8 * polynomial_r)
resonance = (10 * kappa + 3) / 3
lowered = positive_action(
    2, positive_action(2, positive_action(2, state))
)
assert set(lowered) == {(2,)}
assert sp.factor(lowered[(2,)] / 6 - 4 * resonance * unit8) == 0

print("The integral coordinate-flow coefficients through weight eight passed.")
print("The orthogonal state, positive modes, and P, D, G identities passed.")
print("E(z)=0, P_z(1) is a 3-adic unit, and D_z(1)=27 P_z(1).")
print("The positive divided identity L_2^[3] z = 4(40n+1)u_8 omega passed.")
