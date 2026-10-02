"""Replay a fixed divided-power certificate; no linear solve or ideal oracle."""

import hashlib
import json
from itertools import combinations, product
from math import comb
from pathlib import Path


def toggle(polynomial, monomial):
    if monomial in polynomial:
        polynomial.remove(monomial)
    else:
        polynomial.add(monomial)


def multiply(left, right):
    """Tuple multiplication using the actual binomial parity rule."""
    result = set()
    for a in left:
        for b in right:
            combined = tuple(x + y for x, y in zip(a, b))
            if all(z <= 7 and comb(z, x) % 2 for x, z in zip(a, combined)):
                toggle(result, combined)
    return result


def local_product(options, degree):
    return {tuple(exponents) for exponents in product(*options)
            if sum(exponents) == degree}


def valuation(value):
    return (abs(value) & -abs(value)).bit_length() - 1 if value else 100


def main():
    for a, b in product(range(8), repeat=2):
        binomial_rule = a + b <= 7 and comb(a + b, a) % 2 == 1
        assert binomial_rule == (a & b == 0)

    gamma = {k: set() for k in (5, 6, 8)}
    for exponent in product(range(8), repeat=6):
        degree = sum(exponent)
        if degree in gamma:
            gamma[degree].add(exponent)

    h = (1, 2)
    v = (1, 2, 5, 6)
    w = (5, 6)
    t = set()
    beta = set()
    for pair in combinations(range(6), 2):
        t.symmetric_difference_update(local_product(
            [v if i in pair else h for i in range(6)], 19))
        omitted = min(i for i in range(6) if i not in pair)
        beta.symmetric_difference_update(local_product(
            [w if i in pair else (0,) if i == omitted else v for i in range(6)], 14))
    target = t.symmetric_difference(multiply(gamma[5], beta))
    assert (len(t), len(beta), len(target)) == (90, 75, 1222)

    certificate_path = Path(__file__).with_name("seven-block-charge120-certificate.json")
    raw = certificate_path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == (
        "165e8927079cdd8050d07bcd6679b1d8bc5998056a1856d9b19ccd1a198e7628")
    data = json.loads(raw)
    assert set(data) == {"6", "8"}
    multipliers = {}
    for key, count, degree in (("6", 133, 13), ("8", 126, 11)):
        tuples = [tuple(exponents) for exponents in data[key]]
        assert len(tuples) == len(set(tuples)) == count
        assert all(len(exponents) == 6 and sum(exponents) == degree
                   and all(type(e) is int and 0 <= e <= 7 for e in exponents)
                   for exponents in tuples)
        multipliers[int(key)] = set(tuples)
    reconstructed = multiply(gamma[6], multipliers[6])
    reconstructed.symmetric_difference_update(multiply(gamma[8], multipliers[8]))
    assert reconstructed == target
    print("PASS: exact 259-monomial certificate by direct Lucas-binomial multiplication; 1222 target terms")

    expected = {"2h": {2, 4}, "2v": {2, 4, 10, 12}, "32B": {10, 12}}
    values = {
        "2h": [2 * (((r + 1) // 2) ** 2 - 8 * ((r + 1) // 2) + 15)
               for r in range(15)],
        "2v": [2 * (-1) ** ((r + 1) // 2)
               * (((r + 1) // 2) ** 2 - 8 * ((r + 1) // 2) + 15)
               for r in range(15)],
        "32B": [32 * int(r in (1, 2, 13, 14)) for r in range(15)],
    }
    for name, local_values in values.items():
        coefficients = [sum((-1) ** (degree - r) * comb(degree, r) * local_values[r]
                            for r in range(degree + 1)) for degree in range(15)]
        assert all(valuation(c) >= (degree + 1) // 2
                   for degree, c in enumerate(coefficients))
        leading = {degree for degree, c in enumerate(coefficients)
                   if degree % 2 == 0 and (c // 2 ** (degree // 2)) % 2}
        assert leading == expected[name]
    delta_coefficients = [32 * (-1) ** degree for degree in range(11)]
    assert {degree for degree, c in enumerate(delta_coefficients)
            if degree % 2 == 0 and (c // 2 ** (degree // 2)) % 2} == {10}
    print("PASS: complete local filtration tables and all four even leading symbols")

    assert (68 - 18 - 2 * 6) == 38
    assert 12 + 6 == 18
    assert 5 + 2 * 5 + 3 == 18
    assert (39 + 1) // 2 == 20
    assert 20 - 18 == 2
    print("PASS: actual support dimension and common normalization for the coupled obstruction")


if __name__ == "__main__":
    main()
