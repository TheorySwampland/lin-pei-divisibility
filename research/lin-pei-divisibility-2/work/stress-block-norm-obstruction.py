# /// script
# dependencies = ["sympy"]
# ///
"""Exact weight-eight certificate for the first Heisenberg stress coefficient.

Run with: uv run research/lin-pei-divisibility-2/work/stress-block-norm-obstruction.py

This computes one universal rational function of the central charge. It does
not enumerate VOAs or test the Lin--Pei congruence on any family.
"""

from functools import lru_cache

import sympy as sp


central_charge = sp.symbols("c")


def add(left, right, scalar=1):
    result = left.copy()
    for word, coefficient in right.items():
        result[word] = sp.expand(result.get(word, 0) + scalar * coefficient)
        if result[word] == 0:
            del result[word]
    return result


@lru_cache(None)
def partition(weight, bound=None):
    if weight == 0:
        return ((),)
    bound = weight if bound is None else min(weight, bound)
    return tuple(
        (mode,) + tail
        for mode in range(bound, 1, -1)
        for tail in partition(weight - mode, mode)
    )


@lru_cache(None)
def negative_word(word):
    """Put negative modes in PBW order and use L_{-1}1=0."""
    if not word:
        return {(): sp.Integer(1)}
    for index in range(len(word) - 1):
        if word[index] < word[index + 1]:
            first, second = word[index : index + 2]
            return add(
                negative_word(word[:index] + (second, first) + word[index + 2 :]),
                negative_word(word[:index] + (first + second,) + word[index + 2 :]),
                second - first,
            )
    return {} if word[-1] == 1 else {word: sp.Integer(1)}


@lru_cache(None)
def action(mode, word):
    if mode < 0:
        return negative_word((-mode,) + word)
    if mode == 0:
        return {word: sp.Integer(sum(word))} if word else {}
    if not word:
        return {}
    first, tail = word[0], word[1:]
    result = {}
    for output, coefficient in action(mode, tail).items():
        result = add(result, negative_word((first,) + output), coefficient)
    result = add(result, action(mode - first, tail), mode + first)
    if mode == first:
        result = add(result, {tail: central_charge * (mode**3 - mode) / 12})
    return result


def pairing(left, right):
    result = {right: sp.Integer(1)}
    for mode in left:
        following = {}
        for word, coefficient in result.items():
            following = add(following, action(mode, word), coefficient)
        result = following
    return result.get((), 0)


def highest_weight_value(word, highest_weight=1):
    """Zhu evaluation of an ordinary vacuum PBW word."""
    result, lower_weight = 1, 0
    for mode in reversed(word):
        result *= (-1) ** mode * ((mode - 1) * highest_weight + lower_weight)
        lower_weight += mode
    return result


def main():
    basis = partition(8)
    gram = sp.Matrix([[pairing(left, right) for right in basis] for left in basis])
    trace = sp.Matrix([central_charge * highest_weight_value(word) for word in basis])
    solution = gram.inv() * trace
    solution = solution.applyfunc(sp.factor)
    residual = (gram * solution - trace).applyfunc(sp.factor)
    assert residual == sp.zeros(len(basis), 1)

    norm = sp.factor((trace.T * solution)[0])
    expected = (
        49
        * central_charge
        * (
            25 * central_charge**5
            + 974 * central_charge**4
            + 12965 * central_charge**3
            + 60304 * central_charge**2
            + 2604 * central_charge
            - 17472
        )
        / (
            (2 * central_charge - 1)
            * (3 * central_charge + 46)
            * (5 * central_charge + 3)
            * (5 * central_charge + 22)
            * (7 * central_charge + 68)
        )
    )
    assert sp.factor(norm - expected) == 0

    parameter = sp.symbols("n")
    specialization = sp.factor(norm.subs(central_charge, 24 * parameter))
    numerator, denominator = specialization.as_numer_denom()
    unit_polynomial = sp.cancel(numerator / (2352 * parameter))
    other_denominator = sp.cancel(denominator / (40 * parameter + 1))
    assert sp.Poly(unit_polynomial, parameter, modulus=3).as_expr() == 1
    assert sp.Poly(other_denominator, parameter, modulus=3).as_expr() == 1

    print("PBW basis:", basis)
    print("Highest-weight-1 row:", list(trace / central_charge))
    print("Gram matrix divided by c:")
    print(gram / central_charge)
    print("Representing-vector coordinate:")
    for word, coefficient in zip(basis, solution):
        print(word, coefficient)
    print("Norm:", norm)
    print("Norm at c=24n:", specialization)
    print("For 3 not dividing n: v_3(norm)=1-v_3(40n+1).")
    print("The exact symbolic certificate passed.")


if __name__ == "__main__":
    main()
