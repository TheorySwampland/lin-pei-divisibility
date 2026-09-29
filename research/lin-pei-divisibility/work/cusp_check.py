"""Independent finite eta-product checks for the internal-orbifold proof."""

from math import comb


def eta_quotient_power(prime: int, exponent: int, precision: int) -> list[int]:
    """Expand prod_{prime does not divide m}(1-q^m)^exponent directly."""
    result = [1] + [0] * precision
    for step in range(1, precision + 1):
        if step % prime == 0:
            continue
        updated = [0] * (precision + 1)
        for degree, value in enumerate(result):
            for count in range(min(exponent, (precision - degree) // step) + 1):
                updated[degree + step * count] += (
                    value * (-1) ** count * comb(exponent, count)
                )
        result = updated
    return result


def logarithmic_recurrence(prime: int, exponent: int, precision: int) -> list[int]:
    sigma = [0] * (precision + 1)
    for divisor in range(1, precision + 1):
        if divisor % prime:
            for multiple in range(divisor, precision + 1, divisor):
                sigma[multiple] += divisor
    result = [1] + [0] * precision
    for degree in range(1, precision + 1):
        numerator = -exponent * sum(
            sigma[index] * result[degree - index]
            for index in range(1, degree + 1)
        )
        assert numerator % degree == 0
        result[degree] = numerator // degree
    return result


def main() -> None:
    constants = {}
    for prime in (2, 3, 5, 7, 13):
        modulus = 24 // (prime - 1)
        values = []
        for pole in range(1, 25):
            direct = eta_quotient_power(prime, modulus * pole, pole)
            recurrence = logarithmic_recurrence(prime, modulus * pole, pole)
            assert direct == recurrence
            assert direct[pole] % modulus == 0
            values.append(direct[pole])
        constants[prime] = values
        print(f"p={prime}: 24 eta powers checked; first constants {values[:4]}.")
    assert constants[2][:4] == [-24, 1128, -59712, 3331176]

    # Genuine lattice inversion examples: Leech and Leech^2 have characters
    # J+24 and (J+24)^2. Their nontrivial twisted constant coefficients vanish.
    leech_constant = 24
    leech_square_constant = 24**2 + 2 * 196884
    orbifold_constants = [
        (leech_constant + constants[2][0]) // 2,
        (leech_square_constant + constants[2][1]) // 2,
    ]
    assert orbifold_constants == [0, 197736]
    assert all(value % 12 == 0 for value in orbifold_constants)
    print("Lattice inversion constants:", orbifold_constants)
    print("Finite checks verify coefficients; the two-cusp proof establishes all orders.")


if __name__ == "__main__":
    main()
