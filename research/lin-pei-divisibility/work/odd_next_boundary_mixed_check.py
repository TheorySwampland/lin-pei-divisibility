"""Check the actual reduction and replay the uniform coefficient cancellation."""

from itertools import combinations
from math import comb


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


def check_actual_reduction():
    count = 0
    for m in range(3, 32, 2):
        n, blocks, active, dimension = m + 4, m + 6, m + 5, 14 * m + 54
        assert 3 * n - 2 * blocks == m
        for c in range(m + 1):
            for p in range(blocks + 1):
                a, b = m + 2 + p - c, 4 + c - 2 * p
                if b < 0:
                    continue
                assert a + b + p == blocks and 2 * a + b + c == 2 * n
                assert a >= p + 2
                for k in range(1, a + 1):
                    scalar = 5 * (m - c) + c + 9 * p + 4 * b + k - 10
                    support = dimension - 18 - 2 * (blocks - p - k)
                    assert (support + 1) // 2 - (blocks - p - k) - scalar == p + k
                if p:
                    support = dimension - 18 * p - 2 * (blocks - p) - 10 * (m - c)
                    assert (support + 1) // 2 - (5 * b + c + a - 1) == p
                count += 1
        for c in range(0, m, 2):
            assert 5 * (m - c) + c + 4 * (c + 4) - 9 == 5 * m + 7
            assert 5 * m + 7 + active == 6 * m + 12
            assert 5 * (c + 2) + active - (c + 2) - 1 + c + 5 * (m - c) == 6 * m + 12
            assert 2 * (c + 4) + 6 * (active - c - 4) + 4 * c == 6 * m + 14
            assert 5 * (c + 2) + active - c - 3 + c + 5 * (m - c) == 6 * m + 12
        assert dimension - 18 - 2 * active == 12 * m + 26
    print(f"PASS: {count} ground patterns, both correction bounds, and the general normalization")


def replay_coefficients(m):
    s, number_u, number_v = m + 5, 2 * m + 4, 2 * m + 3
    u = [{1 << i} for i in range(number_u)]
    v = [{1 << (number_u + i)} for i in range(number_v)]
    x, y = u[:s], v[:s]
    a = u[s:] + [add(*u)]
    b = [set()] + v[s:] + [add(*v, elementary(u, 2))]
    assert len(a) == len(b) == m
    assert not add(*x, *a)
    assert not add(*y, *b, elementary(x + a, 2))
    assert not mul(a[-1], a[-1]) and not mul(b[-1], b[-1])

    omit = s - 1
    p = mul(*(x[i] for i in range(s) if i != omit))
    q = add(*(mul(y[k], *(x[i] for i in range(s) if i not in (omit, k)))
              for k in range(s) if k != omit))
    r = add(mul(mul(*a), q),
            *(mul(p, b[j], *(a[k] for k in range(m) if k != j)) for j in range(m)))
    big_x = add(*(mul(x[i], *(y[k] for k in range(s) if k != i)) for i in range(s)))
    big_y = mul(*y)
    yt = add(*(mul(big_y, a[j], b[j]) for j in range(m)))

    def multiply_by_low_coefficient(base, degree):
        # Equation (11) is an elementary-series formula. A complementary
        # monomial is unique, so no full low-algebra enumeration is needed.
        result = set()
        for monomial in base:
            u_part = monomial & ((1 << number_u) - 1)
            r_needed = number_u - 1 - u_part.bit_count()
            t_needed = number_v - (monomial >> number_u).bit_count()
            if r_needed < 0 or t_needed < 0:
                continue
            assert r_needed + 2 * t_needed == degree
            coefficient = int(r_needed % 4 == 0 and t_needed % 2 == 0)
            if r_needed >= 2 and t_needed >= 1:
                coefficient ^= int((r_needed - 2) % 4 == 0 and (t_needed - 1) % 2 == 0) \
                    * (comb(r_needed, 2) * t_needed % 2)
            assert coefficient == int(r_needed % 2 == 0)
            if coefficient:
                for omitted in range(number_u):
                    if not u_part & (1 << omitted):
                        result.symmetric_difference_update({omitted})
        return result

    first = multiply_by_low_coefficient(r, 4 * m + 4)
    second = multiply_by_low_coefficient(big_x, 4 * m)
    third = multiply_by_low_coefficient(yt, 4 * m - 4)
    missing_x = set(range(s))
    missing_other_a = set(range(s + 1, number_u))
    assert first == missing_x | missing_other_a
    assert second == missing_x
    assert third == missing_other_a
    assert not first ^ second ^ third
    assert [len(first), len(second), len(third)] == [2 * m + 3, m + 5, m - 2]
    assert comb(2 * m + 3, 3) % 2 == 0
    assert (2 * m + 4) * 3 == 6 * m + 12 < 6 * m + 13
    assert number_u + 2 * number_v == 6 * m + 10


def main():
    check_actual_reduction()
    values = (3, 5, 7, 9, 11, 15, 25)
    for m in values:
        replay_coefficients(m)
    print(f"PASS: exact sparse substitution and complementary coefficients for m={values}")
    print("PASS: the three supports have sizes 2m+3, m+5, m-2 and cancel; both degree bounds hold")


if __name__ == "__main__":
    main()
