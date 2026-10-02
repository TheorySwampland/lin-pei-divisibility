"""Independent arithmetic and leading-symbol checks at (n, M, N)=(5, 1, 7).

This program does not import the discovery solver or its certificate replay.
All polynomial products below use six exponent tuples and binomial coefficients.
"""

from functools import cache
from itertools import combinations, product
import json
from math import comb
from pathlib import Path
from random import Random


ZERO = (0,) * 6


def toggle(polynomial, monomial):
    if monomial in polynomial:
        polynomial.remove(monomial)
    else:
        polynomial.add(monomial)


def multiply(left, right):
    answer = set()
    for a in left:
        for b in right:
            powers = tuple(x + y for x, y in zip(a, b))
            if any(power > 7 for power in powers):
                continue
            coefficient = 1
            for power, x in zip(powers, a):
                coefficient *= comb(power, x)
            if coefficient % 2:
                toggle(answer, powers)
    return answer


def local_polynomial(index, powers):
    answer = set()
    for exponent in powers:
        entry = list(ZERO)
        entry[index] = exponent
        answer.add(tuple(entry))
    return answer


def homogeneous(polynomial, degree):
    return {entry for entry in polynomial if sum(entry) == degree}


def gamma_of_sum(degree):
    return {entry for entry in product(range(8), repeat=6) if sum(entry) == degree}


def certificate_check():
    # Reconstruct the target from the actual two correction formulas.
    first = set()
    second = set()
    for pair in combinations(range(6), 2):
        omit = min(set(range(6)) - set(pair))
        term_t = {ZERO}
        term_w = {ZERO}
        for index in range(6):
            term_t = multiply(term_t, local_polynomial(
                index, (1, 2, 5, 6) if index in pair else (1, 2)))
            term_w = multiply(term_w, local_polynomial(
                index, (5, 6) if index in pair else (0,) if index == omit
                else (1, 2, 5, 6)))
        first.symmetric_difference_update(term_t)
        second.symmetric_difference_update(term_w)
    target = homogeneous(first, 19)
    target.symmetric_difference_update(multiply(gamma_of_sum(5), homogeneous(second, 14)))

    path = Path(__file__).with_name("seven-block-charge120-certificate.json")
    certificate = json.loads(path.read_text())
    assert set(certificate) == {"6", "8"}
    result = set()
    for degree, term_count in ((6, 133), (8, 126)):
        rows = certificate[str(degree)]
        multiplier = {tuple(row) for row in rows}
        assert len(multiplier) == len(rows) == term_count
        assert all(len(row) == 6 and all(type(e) is int and 0 <= e <= 7 for e in row)
                   and sum(row) == 19 - degree for row in rows)
        result.symmetric_difference_update(multiply(gamma_of_sum(degree), multiplier))
    assert result == target
    print(f"PASS: independent direct certificate multiplication ({len(target)} target monomials; 133+126 witness monomials)")


def valuation(integer):
    return (abs(integer) & -abs(integer)).bit_length() - 1 if integer else 100


def difference_coefficients(values):
    return [sum((-1) ** (degree - r) * comb(degree, r) * values[r]
                for r in range(degree + 1)) for degree in range(len(values))]


def local_values(weight):
    half_weight = (weight + 1) // 2
    h = half_weight ** 2 - 8 * half_weight + 15
    b = int(weight in (1, 2, 13, 14))
    return 2 * h, 32 * b, 2 * (-1) ** half_weight * h


def local_symbol_check():
    expected = ({2, 4}, {10, 12}, {2, 4, 10, 12})
    for index in range(3):
        coefficients = difference_coefficients([local_values(r)[index] for r in range(15)])
        assert all(valuation(a) >= (degree + 1) // 2
                   for degree, a in enumerate(coefficients))
        symbol = {degree for degree, a in enumerate(coefficients)
                  if degree % 2 == 0 and (a // (1 << (degree // 2))) % 2}
        assert symbol == expected[index]
    print("PASS: complete local filtration and exact H, B*, V leading symbols")


def pattern_and_scalar_check():
    patterns = {(a, b, c, 7 - a - b)
                for a in range(8) for b in range(8 - a) for c in range(2)
                if 2 * a + b + c == 10}
    assert patterns == {(2, 5, 1, 0), (3, 3, 1, 1), (3, 4, 0, 0),
                        (4, 1, 1, 2), (4, 2, 0, 1), (5, 0, 0, 2)}
    for a, b, c, p in patterns:
        for k in range(1, a + 1):
            scalar_loss = 5 * (1 - c) + c + 9 * p + 4 * b + k - 10
            support = 68 - 18 - 2 * (7 - p - k)
            filtration_loss = 7 - p - k
            assert (support + 1) // 2 - filtration_loss - scalar_loss == p + k
        if p:
            support = 68 - 18 * p - 2 * (7 - p) - 10 * (1 - c)
            loss = 5 * b + c + a - 1
            assert (support + 1) // 2 - loss == p
            comparison_support = 54 - 14 * p - 10 * (1 - c)
            assert comparison_support == support + 2 * p
            assert (comparison_support + 1) // 2 - loss == 2 * p >= 2
    assert 9 - 5 - 4 * 4 == -12
    assert -12 - 6 == -18
    assert 5 + 2 * 5 + 3 == 18
    assert 68 - 18 - 2 * 6 == 38
    assert all((degree + 1) // 2 + 38 - degree >= 20 for degree in range(38))
    assert (38 + 1) // 2 == 19 and (39 + 1) // 2 == 20
    for block_count in range(9):
        for n in range(1, 101, 2):
            if 3 * n >= 2 * block_count and block_count > n + 1:
                assert (n, block_count) == (5, 7)
    print("PASS: all six critical patterns, generic and comparison valuations, exact scalars, and N<=8 coverage")


def pullback_values(images):
    values = [0] * (1 << len(images))
    for vector in range(1, len(values)):
        low = vector & -vector
        values[vector] = values[vector ^ low] ^ images[low.bit_length() - 1]
    return values


def boolean_coefficients(values):
    result = values.copy()
    dimension = (len(values) - 1).bit_length()
    for index in range(dimension):
        bit = 1 << index
        for mask in range(len(result)):
            if mask & bit:
                result[mask] -= result[mask ^ bit]
    return result


def leading_symbol(values):
    coefficients = boolean_coefficients(values)
    answer = set()
    for mask, value in enumerate(coefficients):
        degree = mask.bit_count()
        assert valuation(value) >= (degree + 1) // 2
        if degree % 2 == 0 and (value // (1 << (degree // 2))) % 2:
            answer.add(mask)
    return answer


def pfaffian_symbol(images, quadratic, weights):
    dimension = len(images)
    polar = [[quadratic(a ^ b) ^ quadratic(a) ^ quadratic(b)
              for b in images] for a in images]

    @cache
    def pfaffian(mask):
        if mask == 0:
            return 1
        first = mask & -mask
        index = first.bit_length() - 1
        rest = mask ^ first
        answer = 0
        for j in range(dimension):
            if rest & (1 << j) and polar[index][j]:
                answer ^= pfaffian(rest ^ (1 << j))
        return answer

    return {mask for mask in range(1 << dimension)
            if mask.bit_count() in {2 * weight for weight in weights} and pfaffian(mask)}


def linear_pullback_check():
    random = Random(120_7)
    dimension = 12
    q_residual = lambda label: ((label.bit_count() + 1) // 2) % 2
    q_eight = lambda label: sum(((label >> (2 * i)) & 1)
                                * ((label >> (2 * i + 1)) & 1) for i in range(5)) % 2
    for trial in range(3):
        # The final trial has redundant images, explicitly testing a rank drop.
        residual_images = [random.randrange(1 << 14) for _ in range(dimension)]
        eight_images = [random.randrange(1 << 10) for _ in range(dimension)]
        if trial == 2:
            residual_images[6:] = residual_images[:6]
            eight_images[6:] = eight_images[:6]
        residual_labels = pullback_values(residual_images)
        eight_labels = pullback_values(eight_images)
        symbols = [leading_symbol([local_values(label.bit_count())[i]
                                   for label in residual_labels]) for i in range(3)]
        expected_h = pfaffian_symbol(residual_images, q_residual, (1, 2))
        expected_b = pfaffian_symbol(residual_images, q_residual, (5, 6))
        assert symbols == [expected_h, expected_b, expected_h ^ expected_b]
        assert leading_symbol([32 * int(label == 0) for label in eight_labels]) == pfaffian_symbol(
            eight_images, q_eight, (5,))
    print("PASS: exact Boolean/Pfaffian symbol pullbacks on three twelve-variable maps, including rank drop")


def main():
    certificate_check()
    local_symbol_check()
    pattern_and_scalar_check()
    linear_pullback_check()


if __name__ == "__main__":
    main()
