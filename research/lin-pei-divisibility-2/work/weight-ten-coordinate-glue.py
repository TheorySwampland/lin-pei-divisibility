# /// script
# dependencies = ["sympy"]
# ///
"""One universal weight-ten coordinate-lattice calculation.

Run with: uv run research/lin-pei-divisibility-2/work/weight-ten-coordinate-glue.py
"""

from pathlib import Path
import runpy

import sympy as sp


base = runpy.run_path(Path(__file__).with_name("stress-block-norm-obstruction.py"))
kappa = sp.symbols("kappa")
c = base["central_charge"]
basis = base["partition"](10)
ordinary = tuple(word for word in basis if word not in ((4, 2, 2, 2), (2,) * 5))
coordinate = ordinary + ((4, 2, 2, 2), (2,) * 5)
scale = [1] * 10 + [sp.Rational(1, 6), sp.Rational(1, 120)]
gram = sp.Matrix([
    [sp.expand(scale[i] * scale[j] * base["pairing"](left, right).subs(c, 2 * kappa))
     for j, right in enumerate(coordinate)]
    for i, left in enumerate(coordinate)
])
scaled = (gram / kappa).applyfunc(sp.cancel)
ordinary_gram = scaled[:10, :10]
polynomial_r = 4200 * kappa**2 + 6610 * kappa - 251
polynomial_s = (
    38808000 * kappa**4 + 293008800 * kappa**3
    + 273418780 * kappa**2 + 41147948 * kappa - 508973
)
resonance = (10 * kappa + 3) / 3
unit8 = (
    (3 * kappa + 23) * (4 * kappa - 1)
    * (5 * kappa + 11) * (7 * kappa + 34)
) / (8 * polynomial_r)
norm8 = kappa * resonance * unit8
state8 = {
    (8,): -(2520 * kappa**2 + 4630 * kappa - 543) / (4 * polynomial_r),
    (6, 2): -(600 * kappa**2 + 1138 * kappa + 67) / polynomial_r,
    (5, 3): -(252 * kappa - 487) / (2 * polynomial_r),
    (4, 4): 9 * (168 * kappa**2 + 530 * kappa - 167) / (8 * polynomial_r),
    (4, 2, 2): -(2520 * kappa**2 + 6942 * kappa - 557) / (4 * polynomial_r),
    (3, 3, 2): (930 * kappa - 127) / (2 * polynomial_r),
    (2, 2, 2, 2): sp.Rational(1, 24),
}


def act(mode, vector):
    output = {}
    for word, coefficient in vector.items():
        for target, value in base["action"](mode, word).items():
            output[target] = output.get(target, 0) + coefficient * value.subs(c, 2 * kappa)
    return {word: sp.factor(value) for word, value in output.items() if sp.factor(value)}


def vector10(state):
    return sp.Matrix([state.get(word, 0) / scale[i] for i, word in enumerate(coordinate)])


def main():
    # These are new weight-ten checks. The imported module has no top-level
    # certificate, and its old weight-eight main is not executed.
    determinant_m = sp.factor(ordinary_gram.det(method="domain-ge"))
    expected_m = (
        10485760 * (4 * kappa - 1)**3 * (5 * kappa + 11)**6
        * (7 * kappa + 34)**2 * polynomial_s
    )
    assert sp.factor(determinant_m - expected_m) == 0
    assert int(determinant_m.subs(kappa, 0)) % 3 == 2

    determinant_b = sp.factor(scaled.det(method="domain-ge"))
    expected_b = (
        sp.Rational(262144, 9) * (3 * kappa + 23)**2 * (4 * kappa - 1)**5
        * (5 * kappa + 11)**8 * (7 * kappa + 34)**4
        * (10 * kappa + 3)**2 * (11 * kappa + 116)
    )
    assert sp.factor(determinant_b - expected_b) == 0

    descendant = vector10(act(-2, state8))
    translated = vector10({word: value / 2 for word, value in act(-1, act(-1, state8)).items()})
    assert sp.factor(descendant[-2] + 3 * (2520 * kappa**2 + 6942 * kappa - 557) / (2 * polynomial_r)) == 0
    assert descendant[-1] == 5
    assert translated[-2] == 1 and translated[-1] == 0
    assert (gram[:10, :] * descendant).applyfunc(sp.factor) == sp.zeros(10, 1)
    cross = sp.zeros(10, 1)
    cross[-1] = 384 * norm8
    assert (gram[:10, :] * translated - cross).applyfunc(sp.factor) == sp.zeros(10, 1)

    extra_return = (
        4 * (3 * kappa + 23) * (10 * kappa + 3) * (140 * kappa + 29)
        / polynomial_r
    )
    descendant_norm = sp.factor((descendant.T * gram * descendant)[0] / norm8)
    assert sp.factor(descendant_norm - kappa - 32 - extra_return) == 0
    assert sp.factor((descendant.T * gram * translated)[0] / norm8 - 24) == 0
    assert sp.factor((translated.T * gram * translated)[0] / norm8 - 136) == 0

    # The change from the last two coordinate basis vectors to d,t has
    # determinant -5. The ordinary block is unchanged by orthogonalization.
    determinant_residual = sp.factor(25 * determinant_b / (determinant_m * (norm8 / kappa)**2))
    expected_residual = 40 * polynomial_r**2 * (11 * kappa + 116) / polynomial_s
    assert sp.factor(determinant_residual - expected_residual) == 0
    residual_at_zero = determinant_residual.subs(kappa, 0)
    assert int(sp.numer(residual_at_zero)) * pow(int(sp.denom(residual_at_zero)), -1, 3) % 3 == 2

    # The only nonordinary chart states in this grade use the L_-2 flow.
    for power in range(1, 6):
        assert int(sp.denom(sp.binomial(sp.Rational(1, 2), power) * 2**power)) % 3

    print("The weight-ten ordinary block and full coordinate determinant passed.")
    print("The descendant basis, cross row, and nonzero lowering return passed.")
    print("The residual determinant is:", determinant_residual)
    print("Both residual elementary divisors are a=40n+1; actual membership uses the note's lowering argument.")


if __name__ == "__main__":
    main()
