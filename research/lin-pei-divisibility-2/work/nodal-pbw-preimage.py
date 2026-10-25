# /// script
# dependencies = ["sympy"]
# ///
"""Finite nodal PBW preimage of the specified divided-string witness.

Run with: uv run research/lin-pei-divisibility-2/work/nodal-pbw-preimage.py

The calculation follows only the given state and its reduction. It imports
pure negative-mode and pairing functions, without running an old certificate.
"""

from fractions import Fraction as Q
from functools import cache
from math import factorial
from collections import Counter
from pathlib import Path
import runpy

import sympy as sp


base = runpy.run_path(Path(__file__).with_name("stress-block-norm-obstruction.py"))
kappa, n, x = sp.symbols("kappa n x")
polynomial_r = 4200 * kappa**2 + 6610 * kappa - 251
state_r = {
    (8,): -(2520 * kappa**2 + 4630 * kappa - 543) / 4,
    (6, 2): -(600 * kappa**2 + 1138 * kappa + 67),
    (5, 3): -(252 * kappa - 487) / 2,
    (4, 4): 9 * (168 * kappa**2 + 530 * kappa - 167) / 8,
    (4, 2, 2): -(2520 * kappa**2 + 6942 * kappa - 557) / 4,
    (3, 3, 2): (930 * kappa - 127) / 2,
    (2, 2, 2, 2): polynomial_r / 24,
}


def add(target, source, scalar=Q(1)):
    for word, coefficient in source.items():
        target[word] = target.get(word, 0) + scalar * coefficient
        if not target[word]:
            del target[word]
    return target


@cache
def ordered(word):
    return {target: Q(int(value)) for target, value in base["negative_word"](word).items()}


def negative(mode, vector):
    result = {}
    for word, coefficient in vector.items():
        add(result, ordered((mode,) + word), coefficient)
    return result


def h_action(vector):
    result = negative(1, vector)
    add(result, {word: sum(word) * value for word, value in vector.items()})
    return result


def circle(mode, vector):
    result = negative(mode, vector)
    add(result, negative(mode - 1, vector), 2)
    add(result, negative(mode - 2, vector))
    return result


def b_action(vector):
    return add(circle(5, vector), circle(4, vector))


def add_triple(target, source, scalar=Q(1)):
    for index in range(3):
        add(target[index], source[index], scalar)
    return target


def circle_preimage(mode, vector):
    output = ({}, {}, {})
    for word, coefficient in vector.items():
        add_triple(output, circle_word_preimage(mode, word), coefficient)
    return output


@cache
def circle_word_preimage(mode, word):
    unit = {word: Q(1)}
    if mode == 3:
        return unit, {}, {}
    if mode == 5:
        return add_triple(({}, unit, {}), circle_word_preimage(4, word), -1)
    if mode % 3 != 2:
        shifted = add(h_action(unit), unit, mode - 3)
        previous = circle_preimage(mode - 1, shifted)
        output = add_triple(({}, {}, {}), previous, Q(-1, mode - 2))
        add(output[2], circle(mode - 1, unit), Q(1, mode - 2))
        return output
    previous = circle_preimage(mode - 3, circle(3, unit))
    output = add_triple(({}, {}, {}), previous, Q(-1, mode - 6))
    add(output[0], circle(mode - 3, unit), Q(1, mode - 6))
    add_triple(output, circle_word_preimage(mode - 1, word), -2)
    add_triple(output, circle_word_preimage(mode - 2, word), -1)
    return output


@cache
def reduce_word(word):
    if not word or word[0] == 2:
        return {}, {}, {}, {word: Q(1)}
    mode, tail = word[0], word[1:]
    inputs = add_triple(({}, {}, {}), circle_word_preimage(mode, tail))
    normal = {}
    for shift, coefficient in ((1, -2), (2, -1)):
        for lower, multiplicity in ordered((mode - shift,) + tail).items():
            reduced = reduce_word(lower)
            add_triple(inputs, reduced[:3], coefficient * multiplicity)
            add(normal, reduced[3], coefficient * multiplicity)
    return *inputs, normal


def target_numerator():
    result = {}
    for power in (3, 6):
        for word, coefficient in state_r.items():
            for target, multiplicity in ordered((2,) * power + word).items():
                add(result, {target: coefficient}, sp.Rational(multiplicity.numerator, multiplicity.denominator) / factorial(power))
    polynomial = sp.Poly(sp.expand(sum(
        coefficient * base["highest_weight_value"](word, x)
        for word, coefficient in result.items()
    )), x)
    for degree in range(polynomial.degree(), 0, -1):
        coefficient = polynomial.nth(degree)
        word = (2,) * degree
        add(result, {word: -coefficient})
        polynomial -= sp.Poly(coefficient * base["highest_weight_value"](word, x), x)
    assert polynomial.is_zero
    return {word: sp.Poly(sp.expand(value), kappa) for word, value in result.items() if sp.expand(value)}


def valuation_three(value):
    value = Q(value)
    if not value:
        return 10**6
    numerator, denominator = abs(value.numerator), value.denominator
    order = 0
    while numerator % 3 == 0:
        numerator //= 3
        order += 1
    while denominator % 3 == 0:
        denominator //= 3
        order -= 1
    return order


def parameter_order(vector):
    return min(
        valuation_three(Q(coefficient) * 12**degree)
        for polynomial in vector.values()
        for (degree,), coefficient in sp.Poly(polynomial, kappa).terms()
    )


def reduced_parameter(polynomial):
    numerator, denominator = sp.cancel(polynomial.subs(kappa, 12 * n)).as_numer_denom()
    assert int(denominator) % 3
    return sp.Poly(numerator * pow(int(denominator), -1, 3), n, modulus=3).as_expr()


def construct():
    target = target_numerator()
    outputs = [{}, {}, {}]
    remainder = {}
    for word, polynomial in target.items():
        reduced = reduce_word(word)
        for index in range(3):
            for output, coefficient in reduced[index].items():
                add(outputs[index], {output: polynomial.as_expr()}, sp.Rational(coefficient.numerator, coefficient.denominator))
        for output, coefficient in reduced[3].items():
            add(remainder, {output: polynomial.as_expr()}, sp.Rational(coefficient.numerator, coefficient.denominator))
    outputs = [{word: sp.expand(value) for word, value in vector.items() if sp.expand(value)} for vector in outputs]
    assert all(sp.expand(value) == 0 for value in remainder.values())
    reconstructed = circle(3, outputs[0])
    add(reconstructed, b_action(outputs[1]))
    add(reconstructed, h_action(outputs[2]))
    add(reconstructed, {word: polynomial.as_expr() for word, polynomial in target.items()}, -1)
    assert all(sp.expand(value) == 0 for value in reconstructed.values())
    return target, outputs


@cache
def distribution(mode, power):
    if mode == 2:
        return {(2,) * power: Q(1, factorial(power))}
    if power == 0:
        return {(): Q(1)}
    result = {}
    for index in range(power):
        add(result, negative((index + 1) * mode, distribution(mode, power - 1 - index)), Q(-(mode - 1)**index, power))
    return result


@cache
def coordinate_word(word):
    result = {(): Q(1)}
    for mode, power in sorted(Counter(word).items()):
        updated = {}
        sign = 1 if mode == 2 else (-1)**power
        for left, coefficient in distribution(mode, power).items():
            for right, value in result.items():
                add(updated, ordered(left + right), sign * coefficient * value)
        result = updated
    return result


def coordinate_expansion(vector):
    pending = vector.copy()
    result = {}
    while pending:
        word = max(pending, key=lambda key: (len(key), key))
        coefficient = sp.expand(pending[word] * sp.prod(factorial(count) for count in Counter(word).values()))
        result[word] = coefficient
        for output, value in coordinate_word(word).items():
            updated = sp.expand(pending.get(output, 0) - coefficient * sp.Rational(value.numerator, value.denominator))
            if updated:
                pending[output] = updated
            elif output in pending:
                del pending[output]
    return result


def main():
    target, outputs = construct()
    print("Exact R*pi^s*v = A*a_R+B*b_R+H*t_R passed.", flush=True)
    assert max(map(sum, target)) == 20
    assert parameter_order({w:p.as_expr() for w,p in target.items()}) == -2
    residues = []
    for label, vector in zip(("a", "b", "t"), outputs):
        assert parameter_order(vector) == -2
        coordinate = coordinate_expansion(vector)
        assert parameter_order(coordinate) == 0
        pairing6 = sp.factor(sum(
            value * base["pairing"]((2, 2, 2), word).subs(base["central_charge"], 2 * kappa) / 6
            for word, value in vector.items() if sum(word) == 6
        ))
        residue = reduced_parameter(pairing6)
        residues.append(residue)
        print(label, "max weight", max(map(sum, vector)), "coordinate coefficient order 0; w3 row residue", residue, flush=True)
    assert residues == [-n, n, 0]
    assert [max(map(sum, vector)) for vector in outputs] == [17, 15, 19]
    print("All three numerator inputs lie in the actual coordinate lattice.")
    print("The first two divided inputs have exact joint U-conductor pi^s, detected by w3.")


if __name__ == "__main__":
    main()
