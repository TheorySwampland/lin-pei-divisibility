"""Exact F_2 exterior checks for ground-count-cancellation.md.

Run with uv run research/lin-pei-divisibility/work/ground_count_cancellation_check.py.
Monomials are bit masks; intersecting factors multiply to zero.
"""

from itertools import combinations
from math import comb


def add(*polynomials):
    result = set()
    for polynomial in polynomials:
        result.symmetric_difference_update(polynomial)
    return result


def multiply(left, right):
    result = set()
    for first in left:
        for second in right:
            if first & second:
                continue
            monomial = first | second
            if monomial in result:
                result.remove(monomial)
            else:
                result.add(monomial)
    return result


def elementary(indices, degree):
    if degree < 0:
        return set()
    return {sum(1 << index for index in subset)
            for subset in combinations(indices, degree)}


def monomial(indices):
    return {sum(1 << index for index in indices)}


def series_factor(series, variable, degree, cutoff):
    result = [set(coefficient) for coefficient in series]
    for index in range(cutoff - degree + 1):
        result[index + degree] = add(
            result[index + degree], multiply(series[index], {1 << variable})
        )
    return result


def main():
    pattern_count = 0
    for m in range(31):
        n, blocks = m + 4, m + 6
        dimension = 5 * m + 9 * blocks
        critical_types = set()
        for a in range(blocks + 1):
            for b in range(blocks - a + 1):
                c = 2 * n - 2 * a - b
                if not 0 <= c <= m:
                    continue
                pattern_count += 1
                degree = (10 * (m - c) + 18 * (blocks - a - b)
                          + 4 * a + 12 * b + 2 * c - 2)
                assert degree <= dimension
                if degree == dimension:
                    critical_types.add((a, b, c))
                else:
                    assert degree <= dimension - 2
        assert critical_types == {(m + 2 - c, 4 + c, c) for c in range(m + 1)}

        # With K=2M+6 square-zero variables in each alphabet, h(t)=B(t)C(t^2).
        # The identity e_{M+4}(C)=sum_{r<M+4} h_{2M+8-2r} e_r(C)
        # follows from C(t^2)^2=1 and deg B<=2M+6. Check its coefficients
        # in the elementary-symmetric basis exactly over F_2.
        k, target_degree = 2 * m + 6, m + 4
        coefficients = {}
        for r in range(target_degree):
            for j in range(k + 1):
                b_degree = 2 * target_degree - 2 * r - 2 * j
                c_degree = j + r
                if not (0 <= b_degree <= k and c_degree <= k):
                    continue
                key = b_degree, c_degree
                coefficients[key] = coefficients.get(key, 0) ^ (comb(c_degree, r) % 2)
        assert {key for key, value in coefficients.items() if value} == {(0, target_degree)}

    for m in (0, 1):
        k, target_degree = 2 * m + 6, m + 4
        eb_uniform = [elementary(range(k), degree) for degree in range(k + 3)]
        ec_uniform = [elementary(range(k, 2 * k), degree) for degree in range(k + 1)]
        rhs = set()
        for r in range(target_degree):
            h_degree = 2 * (target_degree - r)
            h_coefficient = add(*(multiply(eb_uniform[h_degree - 2 * j], ec_uniform[j])
                                  for j in range(h_degree // 2 + 1)
                                  if h_degree - 2 * j <= k))
            rhs = add(rhs, multiply(h_coefficient, ec_uniform[r]))
        assert rhs == ec_uniform[target_degree]

    critical = []
    other_degrees = []
    for a in range(8):
        for b in range(8 - a):
            for c in range(2):
                if 2 * a + b + c != 10:
                    continue
                degree = 10 * (1 - c) + 18 * (7 - a - b) + 4 * a + 12 * b + 2 * c - 2
                if degree == 68:
                    critical.append((a, b, c))
                else:
                    other_degrees.append(degree)
    assert set(critical) == {(3, 4, 0), (2, 5, 1)}
    assert max(other_degrees) == 66

    a_vars, b_vars, c_vars = range(7), range(7, 14), range(14, 21)
    eb = [elementary(b_vars, degree) for degree in range(11)]
    ec = [elementary(c_vars, degree) for degree in range(8)]
    h = [add(*(multiply(eb[degree - 2 * r], ec[r])
               for r in range(min(7, degree // 2) + 1)))
         for degree in range(11)]
    target = multiply(eb[2], ec[4])
    right = add(h[10], multiply(h[6], ec[2]),
                multiply(h[8], ec[1]), multiply(h[4], ec[3]))
    assert target == right

    gamma = [{0}] + [set() for _ in range(5)]
    for index in range(7):
        for variable, degree in ((a_vars[index], 1), (b_vars[index], 2),
                                 (c_vars[index], 4)):
            gamma = series_factor(gamma, variable, degree, 5)
    first_six = monomial(range(6))
    all_seven = monomial(a_vars)
    gamma_reduction = multiply(all_seven, add(eb[2], ec[1]))
    assert multiply(first_six, gamma[5]) == gamma_reduction
    omega_zero = multiply(multiply(first_six, gamma[5]), ec[4])
    omega_one = multiply(all_seven, ec[5])
    assert add(omega_zero, omega_one) == multiply(all_seven, target)

    print(f"PASS: {pattern_count} boundary type patterns for M=0..30")
    print("PASS: generating-series elimination for M=0..30 in the symmetric basis")
    print("PASS: full square-zero expansion of the uniform identity for M=0,1")
    print("PASS: M=1 critical-family divided-power reduction and rank-ten identity")
    print(f"Checked {len(target)} monomials in the M=1 intermediate expression")


if __name__ == "__main__":
    main()
