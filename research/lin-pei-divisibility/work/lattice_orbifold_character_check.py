"""Exact n=3 cyclic-character diagnostic; no VOA realization is asserted."""

from modular_check import colored_partition, divisor_sum, multiply, power
from lattice_order_four_check import dilate


def main():
    precision = 4
    e4 = [1] + [240 * value for value in divisor_sum(precision, 3)[1:]]
    j_bar = multiply(power(e4, 3, precision), colored_partition(24, precision), precision)
    leech_bar = j_bar.copy()
    leech_bar[1] -= 720
    seed = power(leech_bar, 3, precision)

    numerator = colored_partition(-24, precision)
    first = multiply(numerator, dilate(colored_partition(24, precision), 4, precision), precision)
    square = multiply(dilate(power(e4, 3, precision), 2, precision), numerator, precision)
    square = multiply(square, dilate(colored_partition(48, precision), 2, precision), precision)

    z, a, b = seed[3], first[3], square[3]
    minus_rank = gaussian_pair_rank = 24
    assert 2 * minus_rank + 3 * gaussian_pair_rank > 32 * 3
    assert gaussian_pair_rank == 8 * 3
    c = 2 ** ((2 * gaussian_pair_rank - minus_rank) // 2)
    inserted = (-16) ** 3
    assert (z, a, b) == (92846400, -1472, -19904)
    numerator = z + 2 * a + b
    assert numerator % 4 == 0
    untwisted = numerator // 4
    canonical_square = (c + inserted) // 2
    assert canonical_square == 0
    baseline = untwisted + canonical_square
    intermediate = (z + b) // 2 + c
    assert baseline == 23205888 and baseline % 24 == 0
    assert intermediate == 46417344 and intermediate % 24 == 0
    modified = baseline + 6
    assert modified == 23205894 and modified % 4 == 2
    assert (z + 24) % 24 == 0
    assert ((-720) ** 3 + 24) % 48 == 24

    print("CT Z, G1, G2, H2, T21:", z, a, b, c, inserted)
    print("Actual baseline W3:", baseline)
    print("Formal modified W constant:", modified, "(2 modulo 4)")
    print("This is a character-level obstruction, not an actual VOA counterexample.")


if __name__ == "__main__":
    main()
