"""Exact Virasoro coefficients for the finite higher-Zhu descendant filter."""

from collections import defaultdict
from fractions import Fraction
from math import comb


def higher_zhu_omega(cutoff):
    result = defaultdict(Fraction)
    for m in range(cutoff + 1):
        for i in range(cutoff + 3):
            result[i - m - cutoff - 2] += (
                (-1) ** m * comb(cutoff + m, cutoff) * comb(cutoff + 2, i)
            )
    return {index: value for index, value in result.items() if value}


def conjugate_phi(operator):
    result = defaultdict(Fraction)
    for index, value in operator.items():
        assert index <= 0
        if index == 0:
            result[0] += value
            result[1] += value
        else:
            m = -index
            for r in range(m + 2):
                result[r - m] += (-1) ** m * comb(m + 1, r) * value
    return {index: value for index, value in result.items() if value}


h4 = higher_zhu_omega(4)
expected = {-10: 70, -9: 385, -8: 855, -7: 960, -6: 546, -5: 126, -1: 1, 0: 1}
assert h4 == expected
assert conjugate_phi(h4) == {index: value for index, value in expected.items() if index < -1}
d4 = dict(h4)
d4[-1] -= Fraction(1, 2)
d4[0] -= Fraction(1, 2)
assert conjugate_phi(d4) == d4
assert conjugate_phi({-1: Fraction(1), 0: Fraction(1)}) == {-1: -1, 0: -1}

print("Higher-Zhu cutoff-four Virasoro expansion passed:", dict(sorted(h4.items())))
print("Transpose conjugation and exact skew-preserving filter passed.")
