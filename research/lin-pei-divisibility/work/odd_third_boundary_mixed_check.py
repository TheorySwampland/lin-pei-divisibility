"""Replay the general odd third-boundary reduction; no odd vanishing claim."""

from itertools import combinations
from math import comb


def add(*polynomials):
    result = set()
    for polynomial in polynomials:
        result.symmetric_difference_update(polynomial)
    return result


def mul(*polynomials):
    result = {0}
    for polynomial in polynomials:
        updated = set()
        for first in result:
            for second in polynomial:
                if first & second:
                    continue
                term = first | second
                updated.symmetric_difference_update({term})
        result = updated
    return result


def elementary(generators, degree):
    if not 0 <= degree <= len(generators):
        return set()
    return add(*(mul(*chosen) for chosen in combinations(generators, degree)))


def check_actual_bridge():
    count = 0
    for m in range(1, 32, 2):
        n, blocks, s, dimension = m + 6, m + 9, m + 8, 14 * m + 81
        exponent, support_minimum = 6 * m + 23, 12 * m + 47
        assert 3 * n - 2 * blocks == m
        for c in range(m + 1):
            for p in range(blocks + 1):
                a, b = m + 3 + p - c, 6 + c - 2 * p
                if b < 0:
                    continue
                assert a + b + p == blocks and 2 * a + b + c == 2 * n
                assert a >= p + 3
                for k in range(1, a + 1):
                    scalar = 5 * (m - c) + c + 9 * p + 4 * b + k - 10
                    support = dimension - 18 - 2 * (blocks - p - k)
                    assert (support + 1) // 2 - (blocks - p - k) - scalar == p + k
                if p:
                    support = dimension - 18 * p - 2 * (blocks - p) - 10 * (m - c)
                    assert (support + 1) // 2 - (5 * b + c + a - 1) == p
                count += 1
        for c in range(0, m, 2):
            assert 5 * (m - c) + c + 4 * (c + 6) - 9 + s == exponent
            assert (m + 2 - c) % 2 == 1
            assert 5 * (c + 4) + s - (c + 4) - 1 + c + 5 * (m - c) == exponent
            assert 2 * (c + 6) + 6 * (s - c - 6) + 4 * c == exponent + 1
            assert 5 * (c + 4) + s - c - 5 + c + 5 * (m - c) == exponent
        assert dimension - 18 - 2 * s == support_minimum == 2 * exponent + 1
    print(f"PASS: {count} patterns, both valuations, both negative signs, and normalization 2^(6m+23)")


def check_polar_extraction(m):
    s = m + 8
    z = [{1 << i} for i in range(s)]
    d = [{1 << (s + j)} for j in range(m)]
    ee = [elementary(z, k) for k in range(s + 1)]
    dd = [elementary(d, k) for k in range(m + 1)]

    def e(k):
        return ee[k] if 0 <= k <= s else set()

    def f(k):
        return add(*(mul(e(k - j), dd[j]) for j in range(0, m + 1, 2)))

    high = add(*(mul(e(m + 2 - c), dd[c]) for c in range(0, m, 2)))
    decrement = add(*(mul(e(m + 2 - c), dd[c - 1]) for c in range(2, m, 2)))
    low = add(*(mul(e(c + 4), dd[m - c]) for c in range(0, m, 2)))
    assert high == mul(e(1), f(m + 1))
    assert low == mul(dd[1], f(m + 3))
    # The extra middle term is annihilated by T because b_j*d_j=0.
    assert add(decrement, mul(e(1), dd[1], f(m - 1))) == mul(e(1), dd[m])


def replay_low_coefficient(m):
    s, number_u, number_v = m + 8, 2 * m + 7, 2 * m + 6
    u = [{1 << i} for i in range(number_u)]
    v = [{1 << (number_u + i)} for i in range(number_v)]
    x, y = u[:s], v[:s]
    a = u[s:] + [add(*u)]
    b = [set()] + v[s:] + [add(*v, elementary(u, 2))]
    assert len(a) == len(b) == m
    assert not add(*x, *a)
    assert not add(*y, *b, elementary(x + a, 2))
    assert not mul(a[-1], a[-1]) and not mul(b[-1], b[-1])
    p = mul(*x[:-1])
    big_x = add(*(mul(x[i], *(y[k] for k in range(s) if k != i)) for i in range(s)))
    big_y = mul(*y)
    yt = add(*(mul(big_y, a[j], b[j]) for j in range(m)))
    ap = mul(p, *a)
    assert ap == {(1 << number_u) - 1}

    def top_coefficient(base, degree):
        answer = 0
        for monomial in base:
            needed_u = number_u - (monomial & ((1 << number_u) - 1)).bit_count()
            needed_v = number_v - (monomial >> number_u).bit_count()
            assert needed_u + 2 * needed_v == degree
            direct = int(needed_u % 4 == 0 and needed_v % 2 == 0)
            correction = 0
            if needed_u >= 2 and needed_v >= 1:
                correction = int((needed_u - 2) % 4 == 0 and (needed_v - 1) % 2 == 0) \
                    * (comb(needed_u, 2) * needed_v % 2)
            answer ^= direct ^ correction
        return answer

    coefficients = (top_coefficient(big_x, 4 * m + 4),
                    top_coefficient(yt, 4 * m),
                    top_coefficient(ap, 4 * m + 12))
    assert coefficients == (1, 0, 1)
    assert comb(2 * m + 7, 3) % 2 == 0
    assert 3 * (2 * m + 7) == 6 * m + 21 < 6 * m + 23
    assert number_u + 2 * number_v == 6 * m + 19 < 6 * m + 20


def check_hyperbolic_symbol():
    def symbol_from_values(values):
        result = set()
        for mask in range(4):
            degree = mask.bit_count()
            difference = sum((-1) ** (degree - part.bit_count()) * values[part]
                             for part in range(4) if part & mask == part)
            normalization = 2 ** ((degree + 1) // 2)
            assert difference % normalization == 0
            if difference // normalization % 2:
                result.add((degree % 2, mask))
        return result

    assert symbol_from_values((1, 1, 1, -1)) == {(0, 0), (0, 3)}
    assert symbol_from_values((2, 0, 0, 0)) == {(0, 3), (1, 1), (1, 2)}

    def rees_product(left, right):
        result = set()
        for first_t, first_mask in left:
            for second_t, second_mask in right:
                power = first_t + second_t + (first_mask & second_mask).bit_count()
                if power < 2:
                    result.symmetric_difference_update({(power, first_mask | second_mask)})
        return result

    vacuum = {(0, 0)}
    for j in range(5):
        first, second = 1 << (2 * j), 1 << (2 * j + 1)
        vacuum = rees_product(vacuum, {(0, first | second), (1, first), (1, second)})
    full = (1 << 10) - 1
    assert vacuum == {(0, full)} | {(1, full ^ (1 << i)) for i in range(10)}
    assert 2 ** 5 == 32
    assert sum(comb(10, k) * (-1) ** ((k + 1) // 2) for k in range(11)) == -32


def main():
    check_actual_bridge()
    for m in (1, 3, 5):
        check_polar_extraction(m)
    print("PASS: exact extraction of both polar targets for m=1,3,5")
    values = (3, 5, 7, 9, 11, 15, 25)
    for m in values:
        replay_low_coefficient(m)
    print(f"PASS: exact low substitutions give 1+0+1=0 for m={values}; all degree bounds hold")
    check_hyperbolic_symbol()
    print("PASS: actual plus-type U8 hyperbolic phase and vacuum symbols")


if __name__ == "__main__":
    main()
