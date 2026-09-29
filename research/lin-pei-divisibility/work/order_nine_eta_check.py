"""Exact certificates for lattice-order-nine-leech.md; run with uv run.

Only integer arithmetic is used. The modular-form bounds making the finite
coefficient checks proofs are established in the accompanying note.
"""

from math import comb


BOUND = 12


def mul(a, b):
    out = [0] * (BOUND + 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b[: BOUND + 1 - i]):
            out[i + j] += ai * bj
    return out


def power(a, exponent):
    out = [1] + [0] * BOUND
    for _ in range(exponent):
        out = mul(out, a)
    return out


def add(*terms):
    return [sum(term[i] for term in terms) for i in range(BOUND + 1)]


def scale(a, coefficient):
    return [coefficient * ai for ai in a]


def eta(exponents):
    shift24 = sum(d * r for d, r in exponents.items())
    assert shift24 % 24 == 0
    shift = shift24 // 24
    out = [0] * (BOUND + 1)
    if shift > BOUND:
        return out
    out[shift] = 1
    for d, r in exponents.items():
        assert r >= 0
        for degree in range(d, BOUND + 1, d):
            factor = [0] * (BOUND + 1)
            for k in range(min(r, BOUND // degree) + 1):
                factor[k * degree] = (-1) ** k * comb(r, k)
            out = mul(out, factor)
    return out


def verify_eta_modularity(exponents, level, weight):
    assert all(level % d == 0 and r >= 0 for d, r in exponents.items())
    assert sum(exponents.values()) == 2 * weight
    assert sum(d * r for d, r in exponents.items()) % 24 == 0
    assert sum((level // d) * r for d, r in exponents.items()) % 24 == 0
    # Only odd levels 3 and 9 occur; even exponents of 3 give trivial character.
    assert sum((0 if d == 1 else 1 if d == 3 else 2) * r
               for d, r in exponents.items()) % 2 == 0
    assert weight % 2 == 0


def main():
    eta_identity = ({1: 12, 3: 12}, {1: 21, 9: 3},
                    {1: 18, 9: 6}, {1: 15, 9: 9})
    for exponents in eta_identity:
        verify_eta_modularity(exponents, 9, 12)
    assert 12 * 12 // 12 == BOUND  # weight * index / 12
    lhs = eta(eta_identity[0])
    rhs = add(eta(eta_identity[1]), scale(eta(eta_identity[2]), 9),
              scale(eta(eta_identity[3]), 27))
    expected = [0, 0, 1, -12, 54, -100, 45, -108, 692,
                -108, -2970, 1012, 4542]
    assert lhs == rhs == expected

    e4 = [1] + [240 * sum(d**3 for d in range(1, n + 1) if n % d == 0)
                for n in range(1, BOUND + 1)]
    verify_eta_modularity({1: 36, 3: 12}, 3, 24)
    j_lhs = mul(power(e4, 3), eta({1: 36, 3: 12}))
    j_rhs = [0] * (BOUND + 1)
    # Delta * (eta_1^12 + 27 eta_3^12)
    #       * (eta_1^12 + 243 eta_3^12)^3.
    for first in range(2):
        for second in range(4):
            k = first + second
            exponents = {1: 72 - 12 * k, 3: 12 * k}
            verify_eta_modularity(exponents, 3, 36)
            coefficient = 27**first * comb(3, second) * 243**second
            j_rhs = add(j_rhs, scale(eta(exponents), coefficient))
    assert 36 * 4 // 12 == BOUND
    assert j_lhs == j_rhs

    # Cubic coefficients from constant to leading term have valuations 8,7,5,0.
    # The internal points lie strictly above the line joining (0,8) and (3,0).
    valuations = [8, 7, 5, 0]
    assert all(3 * valuations[i] > 24 - 8 * i for i in (1, 2))
    print("PASS: eta identity, weight 12 on Gamma_0(9), through q^12")
    print("PASS: j identity, weight 36 on Gamma_0(3), through q^12")
    print("PASS: cubic Newton polygon has the single slope -8/3")


if __name__ == "__main__":
    main()
