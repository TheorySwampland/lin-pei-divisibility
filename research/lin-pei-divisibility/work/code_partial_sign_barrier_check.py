"""Check the doubled-Golay partial-sign barrier by exact finite arithmetic.

Run with ``uv run code_partial_sign_barrier_check.py``.
No solver, floating-point arithmetic, or proposed VOA realization is used.
"""

from collections import Counter
from itertools import permutations
from math import comb

from code_triangle_sector_counterexample_check import double, rank, span


def multiply(left, right):
    result = Counter()
    for (a, b), x in left.items():
        for (c, d), y in right.items():
            result[a + c, b + d] += x * y
    return {monomial: value for monomial, value in result.items() if value}


def power(poly, exponent):
    result = {(0, 0): 1}
    for _ in range(exponent):
        result = multiply(result, poly)
    return result


def substitute_x(poly):
    result = Counter()
    for (a, b, c), value in poly.items():
        for j in range(a + 1):
            result[j + b, a - j + c] += value * comb(a, j)
    return dict(result)


def main():
    generator = sum(1 << index for index in (0, 1, 5, 6, 7, 9, 11))
    rows = [generator << index for index in range(12)]
    rows = [word | ((word.bit_count() & 1) << 23) for word in rows]
    golay = span(rows)
    assert rank(rows) == 12
    assert all((x & y).bit_count() % 2 == 0 for x in rows for y in rows)
    assert Counter(word.bit_count() for word in golay) == {
        0: 1, 8: 759, 12: 2576, 16: 759, 24: 1
    }
    alternate = sum(1 << (2 * index) for index in range(24))
    d_rows = [double(word) for word in rows] + [alternate]
    support_code = span(d_rows)
    counts = Counter(word.bit_count() for word in support_code)
    assert rank(d_rows) == 13 and (1 << 48) - 1 in support_code
    assert counts == {0: 1, 16: 759, 24: 6672, 32: 759, 48: 1}
    columns = [sum(((word >> index) & 1) << position
                   for position, word in enumerate(d_rows))
               for index in range(48)]
    assert len(set(columns)) == 48
    print("PASS: Golay and doubled-code data; distinct columns exclude code weight two.")

    for octad in (word for word in golay if word.bit_count() == 8):
        kernel = [word for word in golay if word & octad == 0]
        assert Counter(word.bit_count() for word in kernel) == {0: 1, 8: 30, 16: 1}
        assert rank([word & double(octad) for word in d_rows]) == 8
    # Other nonzero kernels are forced by the weight set and the complement.
    for weight in (24, 32):
        outside = 48 - weight
        possible = [j for j in counts if 0 < j <= outside and weight + j in counts]
        assert possible == [outside]
    kernel_dimension = {0: 13, 16: 5, 24: 1, 32: 1, 48: 0}
    multiplicity = {w: 2 ** (w // 2 - 13 + k)
                    for w, k in kernel_dimension.items()}
    assert multiplicity == {0: 1, 16: 1, 24: 1, 32: 16, 48: 2048}
    assert {w: (w // 8) % 2 for w in counts} == {0: 0, 16: 0, 24: 1, 32: 0, 48: 0}
    print("PASS: every octad kernel, all kernel types, multiplicity, and complement signs.")

    kernels = {
        0: dict(counts), 16: {0: 1, 16: 30, 32: 1},
        24: {0: 1, 24: 1}, 32: {0: 1, 16: 1}, 48: {0: 1}
    }
    polynomial = Counter()
    for beta_weight, number in counts.items():
        for delta_weight, kernel_number in kernels[beta_weight].items():
            sign = -1 if beta_weight == delta_weight == 24 else 1
            exponent = ((48 - beta_weight - delta_weight) // 8,
                        delta_weight // 8, beta_weight // 8)
            polynomial[exponent] += sign * number * kernel_number
    claimed = Counter({(6, 0, 0): 1, (0, 6, 0): 1, (0, 0, 6): 1,
                       (2, 2, 2): 22770, (3, 3, 0): 6672,
                       (3, 0, 3): 6672, (0, 3, 3): -6672})
    for monomial in permutations((4, 2, 0)):
        claimed[monomial] = 759
    assert polynomial == claimed
    assert {(a, c, b): value for (a, b, c), value in polynomial.items()} == polynomial
    assert {(b, a, c): value * (-1) ** c
            for (a, b, c), value in polynomial.items()} == polynomial
    expanded = substitute_x(polynomial)
    rhs = {m: 8192 * value for m, value in power({(2, 0): 1, (1, 1): 1, (0, 2): 1}, 3).items()}
    for m, value in multiply(power({(1, 0): 1, (0, 1): 1}, 2), {(2, 2): 1}).items():
        rhs[m] = rhs.get(m, 0) + 480 * value
    assert expanded == rhs
    assert 480 * 16 ** 2 == 8192 * 15
    assert 744 + 15 == counts[16] == 759
    print("PASS: exact signed polynomial, S/T symmetries, and character identity j + 15.")


if __name__ == "__main__":
    main()
