"""Independent PBW certificate for the full current-coordinate identity.

Run with: uv run research/lin-pei-divisibility-2/work/current-coordinate-vacuum-return.py

The computation uses Virasoro commutators with a primary current. It does not
use the Faber-polynomial proof or enumerate any family of target VOAs.
"""

from fractions import Fraction
from functools import lru_cache
from math import factorial


def add(left, right, scalar=1):
    result = left.copy()
    for word, coefficient in right.items():
        result[word] = result.get(word, Fraction(0)) + scalar * coefficient
        if result[word] == 0:
            del result[word]
    return result


@lru_cache(None)
def normal_order(word, vacuum):
    for index in range(len(word) - 1):
        first, second = word[index : index + 2]
        if first < second:
            return add(
                normal_order(word[:index] + (second, first) + word[index + 2 :], vacuum),
                normal_order(word[:index] + (first + second,) + word[index + 2 :], vacuum),
                second - first,
            )
    if vacuum and word and word[-1] == 1:
        return {}
    return {word: Fraction(1)}


def prepend(mode, vector, vacuum):
    result = {}
    for word, coefficient in vector.items():
        result = add(result, normal_order((mode,) + word, vacuum), coefficient)
    return result


@lru_cache(None)
def coordinate_coefficient(power, word, vacuum):
    """[t^power] U(z+t/z) on a vacuum or highest-weight PBW word."""
    if power == 0:
        return {word: Fraction(1)}
    result = {}
    for index in range(power):
        term = coordinate_coefficient(power - index - 1, word, vacuum)
        result = add(result, prepend(2 * index + 2, term, vacuum), Fraction(-1, power))
    return result


def coordinate_on_vector(power, vector):
    result = {}
    for word, coefficient in vector.items():
        result = add(result, coordinate_coefficient(power, word, False), coefficient)
    return result


@lru_cache(None)
def current_on_word(mode, word):
    """a_mode acting on a vacuum Virasoro word; [a_s,L_-r]=s a_(s-r)."""
    if not word:
        if mode >= 0:
            return {}
        order = -mode - 1
        return {(1,) * order: Fraction(1, factorial(order))}
    first, tail = word[0], word[1:]
    return add(
        prepend(first, current_on_word(mode, tail), False),
        current_on_word(mode - first, tail),
        mode,
    )


def current_on_vector(mode, vector):
    result = {}
    for word, coefficient in vector.items():
        result = add(result, current_on_word(mode, word), coefficient)
    return result


@lru_cache(None)
def catalan(index):
    if index == 0:
        return 1
    return sum(catalan(left) * catalan(index - left - 1) for left in range(index))


@lru_cache(None)
def catalan_power(power, index):
    if power == 0:
        return int(index == 0)
    return sum(catalan(left) * catalan_power(power - 1, index - left)
               for left in range(index + 1))


def main():
    comparison_count = 0
    for mode in range(1, 7):
        for power in range(9):
            left = current_on_vector(mode, coordinate_coefficient(power, (), True))
            right = {}
            if power >= mode:
                for index in range(power - mode + 1):
                    order = mode + 2 * index - 1
                    translated = {(1,) * order: Fraction(1, factorial(order))}
                    right = add(
                        right,
                        coordinate_on_vector(power - mode - index, translated),
                        -catalan_power(mode, index),
                    )
            assert left == right, (mode, power, left, right)
            comparison_count += 1
    print(f"{comparison_count} exact PBW comparisons passed for the whole-series identity.")
    print("These include the vanishing a_m q_j=0 for j<m and every tested diagonal return.")


if __name__ == "__main__":
    main()
