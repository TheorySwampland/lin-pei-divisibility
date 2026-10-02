"""Exact sparse reconstruction of the next obstruction; no vanishing claim."""

from itertools import combinations


def toggle(result, monomial):
    if monomial in result:
        result.remove(monomial)
    else:
        result.add(monomial)


def product_at_weight(options, weight):
    answer = set()
    minimum = [0] * (len(options) + 1)
    maximum = minimum.copy()
    for i in range(len(options) - 1, -1, -1):
        minimum[i] = minimum[i + 1] + min(options[i])
        maximum[i] = maximum[i + 1] + max(options[i])

    def visit(index, remaining, prefix):
        if not minimum[index] <= remaining <= maximum[index]:
            return
        if index == len(options):
            answer.add(tuple(prefix))
            return
        for value in options[index]:
            visit(index + 1, remaining - value, prefix + [value])

    visit(0, weight, [])
    return answer


def check_omission_identity():
    # One bit per square-zero generator. The p-block relation b*d=0 is rank 10.
    x = [{1 << (3 * i)} for i in range(8)]
    y = [{1 << (3 * i + 1)} for i in range(8)]
    a = [{1 << (24 + 3 * j)} for j in range(3)]
    b = [{1 << (25 + 3 * j)} for j in range(3)]
    d = [{1 << (26 + 3 * j)} for j in range(3)]
    forbidden = [(1 << (25 + 3 * j)) | (1 << (26 + 3 * j)) for j in range(3)]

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
                    joined = first | second
                    if first & second or any(joined & mask == mask for mask in forbidden):
                        continue
                    toggle(updated, joined)
            answer = updated
        return answer

    alpha_q, alpha_p = add(*x), add(*a)
    beta_q = add(*y, *(mul(x[i], x[j]) for i, j in combinations(range(8), 2)))
    beta_p = add(*b, *(mul(a[i], a[j]) for i, j in combinations(range(3), 2)))
    g1, g2 = add(alpha_q, alpha_p), add(beta_q, beta_p)
    all_x, all_a, c = mul(*x), mul(*a), add(*d)
    big_d = mul(all_a, *d)
    r7 = mul(all_a, c)
    r8 = mul(c, add(*(mul(b[j], *(a[k] for k in range(3) if k != j)) for j in range(3))))
    assert not mul(big_d, alpha_p) and not mul(big_d, beta_p)
    assert not mul(r7, alpha_p)
    assert mul(r8, alpha_p) == mul(r7, beta_p)
    jd, j7 = mul(a[0], a[1], *d, all_x), mul(a[0], a[1], c, all_x)
    assert mul(big_d, all_x) == mul(g1, jd)
    assert mul(r7, all_x) == mul(g1, j7)

    def p(omit):
        return mul(*(x[i] for i in range(8) if i != omit))

    def q(omit):
        return add(*(mul(y[k], *(x[i] for i in range(8) if i not in (omit, k)))
                     for k in range(8) if k != omit))

    for m, n in combinations(range(8), 2):
        z = mul(*(x[i] for i in range(8) if i not in (m, n)))
        r = add(*(mul(y[k], *(x[i] for i in range(8) if i not in (m, n, k)))
                  for k in range(8) if k not in (m, n)))
        p_difference, q_difference = add(p(m), p(n)), add(q(m), q(n))
        assert p_difference == mul(alpha_q, z)
        assert q_difference == add(mul(beta_q, z), all_x, mul(alpha_q, r))
        # Exact certificates in (g1,g2), without solving an ideal problem.
        assert mul(big_d, q_difference) == add(mul(big_d, g2, z),
                                                mul(g1, add(mul(big_d, r), jd)))
        assert add(mul(r7, q_difference), mul(r8, p_difference)) == add(
            mul(r7, g2, z), mul(g1, add(mul(r7, r), mul(r8, z), j7)))
    print("PASS: omission independence, with exact rank-ideal certificates for all 28 pairs")


def main():
    raw = set()
    compact = set()
    counts = []
    for c in (0, 2):
        t_part = set()
        for chosen in combinations(range(8), c + 4):
            for eight in combinations(range(3), c):
                options = [(1, 2) if i in chosen else (1, 2, 5, 6) for i in range(8)]
                options += [(0, 1, 2, 3, 4) if j in eight else (0,) for j in range(3)]
                t_part.symmetric_difference_update(product_at_weight(options, 31))
        raw.symmetric_difference_update(t_part)
        counts.append(len(t_part))
        w_part = set()
        for chosen in combinations(range(8), c + 2):
            omit = min(set(range(8)) - set(chosen))
            for eight in combinations(range(3), c):
                options = [(5, 6) if i in chosen else (0,) if i == omit
                           else (1, 2, 5, 6) for i in range(8)]
                options += [(1, 2, 3, 4, 5) if j in eight else (5,) for j in range(3)]
                w_part.symmetric_difference_update(product_at_weight(options, 31))
        raw.symmetric_difference_update(w_part)
        counts.append(len(w_part))

    compact_counts = []
    # X E4, X E2 S8, and Y E2 S7.
    for kind in range(3):
        part = set()
        for z_set in combinations(range(8), 4 if kind == 0 else 2):
            for x_index in range(8) if kind < 2 else (None,):
                local = [1 if i == x_index else 2 for i in range(8)]
                local = [value + 4 * (i in z_set) for i, value in enumerate(local)]
                for eight in combinations(range(3), 0 if kind == 0 else 2):
                    if kind < 2:
                        toggle(part, tuple(local + [4 * (j in eight) for j in range(3)]))
                    else:
                        for lower in eight:
                            toggle(part, tuple(local + [3 if j == lower else 4 if j in eight else 0
                                                        for j in range(3)]))
        compact.symmetric_difference_update(part)
        compact_counts.append(len(part))
    # D Q2, R7 Q4, and R8 P4.
    for kind in range(3):
        part = set()
        for z_set in combinations(range(8), 2 if kind == 0 else 4):
            omit = min(set(range(8)) - set(z_set))
            for y_index in (i for i in range(8) if i != omit) if kind < 2 else (None,):
                local = [0 if i == omit else 2 if i == y_index else 1 for i in range(8)]
                local = [value + 4 * (i in z_set) for i, value in enumerate(local)]
                for eight in combinations(range(3), 0 if kind == 0 else 2):
                    if kind < 2:
                        toggle(part, tuple(local + [1 if j in eight else 5 for j in range(3)]))
                    else:
                        for higher in eight:
                            toggle(part, tuple(local + [2 if j == higher else 1 if j in eight else 5
                                                        for j in range(3)]))
        compact.symmetric_difference_update(part)
        compact_counts.append(len(part))
    assert counts == [560, 196, 840, 1890]
    assert compact_counts == [560, 672, 168, 196, 1470, 420]
    assert raw == compact and len(raw) == 3486
    assert all(sum(monomial) == 31 for monomial in raw)
    print("PASS: raw and compact weight-31 obstruction agree exactly (3486 monomials)")

    patterns = [(a, b, c, 9 - a - b) for a in range(10)
                for b in range(10 - a) for c in range(4) if 2 * a + b + c == 14]
    assert len(patterns) == 14
    for a, b, c, p in patterns:
        for k in range(1, a + 1):
            scalar = 5 * (3 - c) + c + 9 * p + 4 * b + k - 10
            support = 96 - 18 - 2 * (9 - p - k)
            assert (support + 1) // 2 - (9 - p - k) - scalar == p + k
        if p:
            support = 96 - 18 * p - 2 * (9 - p) - 10 * (3 - c)
            assert (support + 1) // 2 - (5 * b + c + a - 1) == p
    for c in (0, 2):
        assert 5 * (3 - c) + c + 4 * (c + 4) - 9 == 22
        assert 5 * (c + 2) + 8 - (c + 2) - 1 + c + 5 * (3 - c) == 30
    assert 96 - 18 - 16 == 62 and 22 + 8 == 30
    print("PASS: all 14 critical patterns, correction valuations, and common 2^-30 normalization")
    check_omission_identity()


if __name__ == "__main__":
    main()
