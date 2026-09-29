"""Exact constant-term and lattice-parity checks for the order-eight reductions.

Run: uv run python research/lin-pei-divisibility/work/order_eight_polynomial_check.py

The all-degree proofs are in order-eight-content-four.md and
order-eight-content-eight.md.  The actual lattice samples test polynomial
identities only; no order-eight action on those samples is inferred.
"""

from math import comb

from seed_theta_check import EXPECTED, polynomial, theta_coefficients


def multiply(left, right, cutoff):
    return [
        sum(left[k] * right[degree - k] for k in range(degree + 1))
        for degree in range(cutoff + 1)
    ]


def power(series, exponent, cutoff):
    result = [1] + [0] * cutoff
    for _ in range(exponent):
        result = multiply(result, series, cutoff)
    return result


def inverse(series, cutoff):
    assert series[0] == 1
    result = [1]
    for degree in range(1, cutoff + 1):
        result.append(-sum(series[k] * result[degree-k]
                           for k in range(1, degree+1)))
    return result


def modular_series(cutoff):
    e4 = [1] + [240 * sum(d**3 for d in range(1, degree+1)
                          if degree % d == 0)
                for degree in range(1, cutoff+1)]
    e2 = [1] + [-24 * sum(d for d in range(1, degree+1)
                         if degree % d == 0)
                for degree in range(1, cutoff+1)]
    delta_unit = [1] + [0] * cutoff
    for index in range(1, cutoff+1):
        factor = [0] * (cutoff+1)
        for count in range(min(24, cutoff // index)+1):
            factor[count*index] = (-1)**count * comb(24, count)
        delta_unit = multiply(delta_unit, factor, cutoff)
    delta = [0] + delta_unit[:-1]
    j_unit = multiply(power(e4, 3, cutoff),
                      inverse(delta_unit, cutoff), cutoff)
    return e2, e4, delta, j_unit


def main():
    cutoff = 32
    e2, e4, delta, j_unit = modular_series(cutoff)
    # j = q^{-1} j_unit.  The coefficient at degree k is therefore CT(j^k).
    j_power = [1] + [0] * cutoff
    constants = []
    for degree in range(cutoff+1):
        if degree:
            j_power = multiply(j_power, j_unit, cutoff)
        weighted_constant = multiply(e2, j_power, cutoff)[degree]
        constants.append(weighted_constant)
        expected = 1 if degree == 0 else 48 if degree == 1 else 0
        assert weighted_constant % 96 == expected
        if degree:
            assert j_power[degree] % 24 == 0
    assert constants[1] == 720
    assert constants[1] % 96 == 48  # The general linear correction is needed.
    for degree in range(1, cutoff+1):
        assert ((degree * e4[degree] // 240) - delta[degree]) % 2 == 0
    print("PASS: exact CT(E2*j^k) congruence for k=0,...,32; linear term is 720")

    sample_count = 0
    for n in range(1, 13):
        _, e4_n, delta_n, _ = modular_series(n)
        e8_triple = power(e4_n, 3, n)
        leech = [a - 720*b for a, b in zip(e8_triple, delta_n)]
        for first_count in range(n+1):
            theta = multiply(power(e8_triple, first_count, n),
                             power(leech, n-first_count, n), n)
            coefficients = polynomial(theta)
            assert coefficients[0] == 1
            assert all(value % 2 == 0 for value in coefficients[1:])
            weighted = sum(coefficient * constants[n-index]
                           for index, coefficient in enumerate(coefficients))
            linear = coefficients[-2] if n else 0
            assert (weighted - coefficients[-1] - 48*linear) % 96 == 0
            if n > 1:
                assert (weighted - coefficients[-1]) % 96 == 0
            sample_count += 1

    for m, (expected_theta, expected_polynomial) in EXPECTED.items():
        _, theta = theta_coefficients(m)
        coefficients = polynomial(theta)
        assert theta == expected_theta
        assert coefficients == expected_polynomial
        assert all(value % 2 == 0 for value in coefficients[1:])
        n = len(coefficients)-1
        weighted = sum(coefficient * constants[n-index]
                       for index, coefficient in enumerate(coefficients))
        assert (weighted - coefficients[-1] - 48*coefficients[-2]) % 96 == 0
        if n > 1:
            assert (weighted - coefficients[-1]) % 96 == 0
        sample_count += 1
    print(f"PASS: actual-lattice polynomial parity and weighted congruence for {sample_count} samples")


if __name__ == "__main__":
    main()
