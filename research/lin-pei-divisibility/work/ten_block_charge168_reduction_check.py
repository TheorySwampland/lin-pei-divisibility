"""Exact support, integral-symbol, and odd-sum checks for ten U16 blocks.

No divisibility verdict for the remaining VOA case is computed here.
"""

from itertools import combinations, product
from math import comb, prod
from random import Random


def add_term(poly, key, coefficient, modulus=0):
    value = poly.get(key, 0) + coefficient
    if modulus:
        value %= modulus
    if value:
        poly[key] = value
    else:
        poly.pop(key, None)


def multiply(left, right, modulus=0):
    """Multiply in Z[t,X]/(t^2-2, X_i^2-t X_i), optionally modulo m."""
    answer = {}
    for (a, i), first in left.items():
        for (b, j), second in right.items():
            t_power = a + b + (i & j).bit_count()
            add_term(answer, (t_power % 2, i | j),
                     first * second * (1 << (t_power // 2)), modulus)
    return answer


def reduce_coefficients(poly, modulus):
    return {key: value % modulus for key, value in poly.items() if value % modulus}


def parity_image(mask, modulus=0):
    indices = [i for i in range(mask.bit_length()) if mask >> i & 1]
    answer = {}
    for size in range(1, len(indices) + 1):
        coefficient = (-1) ** (size - 1) * (1 << ((size - 1) // 2))
        for subset in combinations(indices, size):
            add_term(answer, ((size - 1) % 2, sum(1 << i for i in subset)),
                     coefficient, modulus)
    return answer


def pullback(poly, images, modulus=0):
    answer = {}
    for (epsilon, mask), coefficient in poly.items():
        term = {(epsilon, 0): coefficient}
        for i, image in enumerate(images):
            if mask >> i & 1:
                term = multiply(term, image, modulus)
        for key, value in term.items():
            add_term(answer, key, value, modulus)
    return answer


def boolean_coefficients(values):
    answer = values.copy()
    dimension = (len(values) - 1).bit_length()
    for i in range(dimension):
        for mask in range(len(answer)):
            if mask >> i & 1:
                answer[mask] -= answer[mask ^ (1 << i)]
    return answer


def integral_symbol(values, modulus=0):
    answer = {}
    for mask, coefficient in enumerate(boolean_coefficients(values)):
        degree = mask.bit_count()
        normalizer = 1 << ((degree + 1) // 2)
        assert coefficient % normalizer == 0
        add_term(answer, (degree % 2, mask), coefficient // normalizer, modulus)
    return answer


def basis_values(dimension, mask):
    coefficient = 1 << ((mask.bit_count() + 1) // 2)
    return [coefficient * int(x & mask == mask) for x in range(1 << dimension)]


def multiplication_and_pullback_check():
    dimension = 5
    values = [basis_values(dimension, mask) for mask in range(1 << dimension)]
    for i, first in enumerate(values):
        for j, second in enumerate(values):
            model = multiply({(i.bit_count() % 2, i): 1}, {(j.bit_count() % 2, j): 1})
            actual = integral_symbol([a * b for a, b in zip(first, second)])
            assert model == actual

    random = Random(168_10)
    source_dimension = 4
    target_dimension = 5
    maps = [[0, 0, 0, 0], [3, 6, 12, 24], [1, 1, 1, 1], [31, 15, 7, 3]]
    maps += [[random.randrange(1 << target_dimension) for _ in range(source_dimension)]
             for _ in range(4)]
    for linear_map in maps:
        labels = [sum(((x & row).bit_count() % 2) << i for i, row in enumerate(linear_map))
                  for x in range(1 << target_dimension)]
        for mask in range(1 << source_dimension):
            source_values = basis_values(source_dimension, mask)
            actual_values = [source_values[label] for label in labels]
            for modulus in (0, 2, 4):
                actual = integral_symbol(actual_values, modulus)
                model = pullback({(mask.bit_count() % 2, mask): 1},
                                 [parity_image(row, modulus) for row in linear_map], modulus)
                assert actual == model
    print("PASS: exact integral algebra multiplication on all 1024 basis pairs and 384 integral/mod-2/mod-4 XOR pullbacks")


def normalized_trace_check():
    count = 0
    for dimension in range(1, 8):
        omega = {(0, 0): 1}
        for i in range(dimension):
            omega = multiply(omega, {(0, 0): 1, (1, 1 << i): -1})
        all_mask = (1 << dimension) - 1
        for mask in range(1 << dimension):
            degree = mask.bit_count()
            normalized_sum = sum(basis_values(dimension, mask)) // (1 << ((dimension + 1) // 2))
            formula = 1 << (dimension // 2 - degree // 2)
            model = multiply({(degree % 2, mask): 1}, omega)
            extracted = (-1) ** dimension * model.get((dimension % 2, all_mask), 0)
            assert normalized_sum == formula == extracted
            for modulus in (2, 4):
                reduced = multiply({(degree % 2, mask): 1}, reduce_coefficients(omega, modulus), modulus)
                assert ((-1) ** dimension * reduced.get((dimension % 2, all_mask), 0)) % modulus == formula % modulus
            count += 1
    assert [d for d in range(60) if 59 // 2 - d // 2 == 0] == [58, 59]
    assert [d for d in range(60) if 59 // 2 - d // 2 == 1] == [56, 57]
    assert [d for d in range(61) if 60 // 2 - d // 2 == 0] == [60]
    assert [d for d in range(61) if 60 // 2 - d // 2 == 1] == [58, 59]
    print(f"PASS: exact normalized-sum identity and integral trace kernel on {count} basis elements; both boundary dimensions")


def local_values(weight):
    half_weight = (weight + 1) // 2
    h = half_weight ** 2 - 8 * half_weight + 15
    b = int(weight in (1, 2, 13, 14))
    return 2 * h, 32 * b, 2 * (-1) ** half_weight * h


def local_symbol_check():
    expected = (({2, 4}, {1}), ({10, 12}, {9}), ({2, 4, 10, 12}, {1, 9}))
    for index in range(3):
        coefficients = [sum((-1) ** (degree - r) * comb(degree, r) * local_values(r)[index]
                            for r in range(degree + 1)) for degree in range(15)]
        symbols = [set(), set()]
        for degree, coefficient in enumerate(coefficients):
            normalizer = 1 << ((degree + 1) // 2)
            assert coefficient % normalizer == 0
            if (coefficient // normalizer) % 2:
                symbols[degree % 2].add(degree)
        assert tuple(symbols) == expected[index]
    delta_symbols = [set(), set()]
    for degree in range(11):
        coefficient = 32 * (-1) ** degree
        normalizer = 1 << ((degree + 1) // 2)
        assert coefficient % normalizer == 0
        if (coefficient // normalizer) % 2:
            delta_symbols[degree % 2].add(degree)
    assert delta_symbols == [{10}, {9}]

    q = lambda label: ((label.bit_count() + 1) // 2) % 2
    a = 31
    assert q(a) == 1
    transvection = lambda label: label ^ (a if q(label ^ a) ^ q(label) ^ q(a) else 0)
    assert all(q(transvection(label)) == q(label) for label in range(1 << 14))
    mask = 227
    indices = [i for i in range(14) if mask >> i & 1]
    coefficient = 0
    for bits in range(1 << len(indices)):
        label = sum(1 << index for j, index in enumerate(indices) if bits >> j & 1)
        difference = local_values(transvection(label).bit_count())[0] - local_values(label.bit_count())[0]
        coefficient += (-1) ** (len(indices) - bits.bit_count()) * difference
    assert coefficient == 56 and (coefficient // 8) % 2 == 1
    print("PASS: complete even/odd local symbols and explicit quadratic-isometry change of the odd symbol")


def pattern_check():
    patterns = {(a, b, c, 10 - a - b)
                for a in range(11) for b in range(11 - a) for c in range(2)
                if 2 * a + b + c == 14}
    assert patterns == {(4, 6, 0, 0), (5, 4, 0, 1), (6, 2, 0, 2), (7, 0, 0, 3),
                        (3, 7, 1, 0), (4, 5, 1, 1), (5, 3, 1, 2), (6, 1, 1, 3)}
    for a, b, c, p in patterns:
        for k in range(1, a + 1):
            scalar_loss = 5 * (1 - c) + c + 9 * p + 4 * b + k - 10
            support = 95 - 18 - 2 * (10 - p - k)
            loss = 10 - p - k
            assert (support + 1) // 2 - loss - scalar_loss == p + k
        if p:
            support = 95 - 18 * p - 2 * (10 - p) - 10 * (1 - c)
            comparison = 75 - 14 * p - 10 * (1 - c)
            loss = 5 * b + c + a - 1
            assert (support + 1) // 2 - loss == p
            assert comparison == support + 2 * p
            assert (comparison + 1) // 2 - loss == 2 * p
    assert 95 - 18 - 18 == 59
    assert 9 - 5 - 4 * 6 - 9 == -29
    assert 5 + 4 * 5 + 4 == 29
    assert (59 + 1) // 2 == (60 + 1) // 2 == 30
    assert (61 + 1) // 2 == 31
    print("PASS: all eight ground patterns, generic/comparison bounds, and common denominator 2^29")


def toggle(poly, value):
    if value in poly:
        poly.remove(value)
    else:
        poly.add(value)


def even_boundary_check():
    first = set()
    first_compact = set()
    for triple in combinations(range(9), 3):
        options = [(1, 2, 5, 6) if i in triple else (1, 2) for i in range(9)]
        for row in product(*options):
            if sum(row) == 30:
                toggle(first, row)
        toggle(first_compact, tuple(6 if i in triple else 2 for i in range(9)))
    assert first == first_compact
    beta = set()
    beta_compact = set()
    for chosen in combinations(range(9), 4):
        omitted = min(set(range(9)) - set(chosen))
        options = [(5, 6) if i in chosen else (0,) if i == omitted else (1, 2, 5, 6)
                   for i in range(9)]
        for row in product(*options):
            if sum(row) == 25:
                toggle(beta, row)
        for single_y in range(9):
            if single_y == omitted:
                continue
            row = tuple((4 if i in chosen else 0) + (0 if i == omitted else 2 if i == single_y else 1)
                        for i in range(9))
            toggle(beta_compact, row)
    assert beta == beta_compact
    assert [comb(9 - k, 3 - k) % 2 for k in range(4)] == [0, 0, 1, 1]
    symmetric_beta = set()
    for chosen in combinations(range(9), 4):
        for omitted in set(range(9)) - set(chosen):
            for single_y in set(range(9)) - {omitted}:
                row = tuple((4 if i in chosen else 0) + (0 if i == omitted else 2 if i == single_y else 1)
                            for i in range(9))
                toggle(symmetric_beta, row)
    assert len(symmetric_beta) == 5040
    assert {tuple(sorted(row)) for row in symmetric_beta} == {
        (0, 1, 1, 1, 1, 5, 5, 5, 6), (0, 1, 1, 1, 2, 5, 5, 5, 5)}
    for charges in product((0, 1), repeat=5):
        if sum(charges) % 2:
            continue
        values = [-1 if charge == 0 else -8 for charge in charges]
        original = prod(values)
        removed = [prod(values[:i] + values[i + 1:]) for i in range(5)]
        assert all((original + value) % 4 == 0 for value in removed)
        assert (original + sum(removed)) % 4 == 0
    print(f"PASS: compact even-boundary form ({len(first)} T terms, {len(beta)} least-index terms, 5040 symmetric terms) and five-choice congruence")


def main():
    pattern_check()
    normalized_trace_check()
    multiplication_and_pullback_check()
    local_symbol_check()
    even_boundary_check()


if __name__ == "__main__":
    main()
