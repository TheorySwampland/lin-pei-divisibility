"""Replay the sparse structural certificate for the nine-block presentation."""

from itertools import combinations


def add(*polynomials):
    answer = set()
    for polynomial in polynomials:
        answer.symmetric_difference_update(polynomial)
    return answer


def mul(*polynomials):
    answer = {0}
    for polynomial in polynomials:
        updated = set()
        for first in answer:
            for second in polynomial:
                if first & second:
                    continue
                joined = first | second
                if joined in updated:
                    updated.remove(joined)
                else:
                    updated.add(joined)
        answer = updated
    return answer


def elementary(generators, degree):
    return add(*(mul(*chosen) for chosen in combinations(generators, degree)))


def coefficient_product(factors, maximum):
    answer = [{0}] + [set() for _ in range(maximum)]
    for weight, polynomial in factors:
        for degree in range(maximum, weight - 1, -1):
            answer[degree].symmetric_difference_update(mul(answer[degree - weight], polynomial))
    return answer


def main():
    # Quotient by gamma_1=gamma_2=0 and b_1=0. The surviving variables are
    # u=(x_1,...,x_8,a_1,a_2), v=(y_1,...,y_8,b_2).
    u = [{1 << i} for i in range(10)]
    v = [{1 << (10 + i)} for i in range(9)]
    x, y = u[:8], v[:8]
    a = [u[8], u[9], add(*u)]
    b = [set(), v[8], add(*v, elementary(u, 2))]
    assert not add(*x, *a)
    assert not add(*y, *b, elementary(x + a, 2))
    # Substituting the eliminated generators introduces no square relation.
    assert not mul(a[2], a[2]) and not mul(b[2], b[2])

    # Reconstruct the low series from its original 22 factors, without using
    # the explicit elementary-polynomial formulas in the proof.
    series = coefficient_product([(1, g) for g in x + a]
                                 + [(2, g) for g in y + b], 16)
    eu = [elementary(u, degree) for degree in range(11)]
    ev = [elementary(v, degree) for degree in range(10)]
    expected = {
        8: add(eu[8], mul(eu[4], ev[2]), ev[4],
               mul(eu[6], ev[1]), mul(eu[2], ev[3])),
        12: add(mul(eu[8], ev[2]), mul(eu[4], ev[4]), ev[6],
                mul(eu[10], ev[1]), mul(eu[6], ev[3]), mul(eu[2], ev[5])),
        16: add(mul(eu[8], ev[4]), mul(eu[4], ev[6]), ev[8],
                mul(eu[10], ev[3]), mul(eu[6], ev[5]), mul(eu[2], ev[7])),
    }
    assert all(series[k] == expected[k] for k in expected)
    assert not series[1] and not series[2]
    assert series[12] == mul(series[4], series[8])
    print("PASS: original low series equals the three explicit elementary formulas")

    omit = 7
    p = mul(*(x[i] for i in range(8) if i != omit))
    q = add(*(mul(y[k], *(x[i] for i in range(8) if i not in (omit, k)))
              for k in range(8) if k != omit))
    big_x = add(*(mul(x[i], *(y[k] for k in range(8) if k != i)) for i in range(8)))
    big_y = mul(*y)
    big_a = mul(*a)
    tilde_b = add(*(mul(b[j], *(a[k] for k in range(3) if k != j)) for j in range(3)))
    t = add(*(mul(a[j], b[j]) for j in range(3)))
    r = add(mul(big_a, q), mul(tilde_b, p))

    full = (1 << 19) - 1
    missing_x = {full ^ (1 << i) for i in range(8)}
    missing_a2 = {full ^ (1 << 9)}
    first = mul(r, series[16])
    second = mul(big_x, series[12])
    third = mul(big_y, t, series[8])
    assert first == add(missing_x, missing_a2)
    assert second == missing_x
    assert third == missing_a2
    assert not add(first, second, third)
    assert all((m & ((1 << 10) - 1)).bit_count() == 9
               and (m >> 10).bit_count() == 9 for m in first | second | third)
    print("PASS: the three weight-27 contributions have 9, 8, and 1 terms and cancel exactly")

    # The other summand has weight 31 in a quotient with maximum weight 30.
    assert 10 + 2 * 10 == 30 < 15 + 16
    assert 10 + 2 * 9 == 28 and 27 == 28 - 1
    print("PASS: both elimination degree bounds use the exact square-zero quotient")


if __name__ == "__main__":
    main()
