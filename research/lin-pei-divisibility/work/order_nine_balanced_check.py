#!/usr/bin/env python3
"""Exact coefficient checks for order-nine-balanced-quadratic.md.

Uses only integer arithmetic and the standard library. Finite checks supplement
the all-degree proofs in the note; the boundary test series are not asserted to
be realized by lattices with the required action.
"""

from __future__ import annotations


def sigma(power: int, limit: int) -> list[int]:
    values = [0] * (limit + 1)
    for divisor in range(1, limit + 1):
        for multiple in range(divisor, limit + 1, divisor):
            values[multiple] += divisor**power
    return values


def multiply(left: list[int], right: list[int], limit: int) -> list[int]:
    product = [0] * (limit + 1)
    for i, x in enumerate(left[: limit + 1]):
        if x:
            for j, y in enumerate(right[: limit + 1 - i]):
                product[i + j] += x * y
    return product


def power(series: list[int], exponent: int, limit: int) -> list[int]:
    assert exponent >= 0
    result = [1] + [0] * limit
    factor = series[: limit + 1]
    while exponent:
        if exponent & 1:
            result = multiply(result, factor, limit)
        exponent >>= 1
        if exponent:
            factor = multiply(factor, factor, limit)
    return result


def dilate(series: list[int], factor: int, limit: int) -> list[int]:
    result = [0] * (limit + 1)
    for index in range(limit // factor + 1):
        result[index * factor] = series[index]
    return result


def euler(exponent: int, limit: int) -> list[int]:
    """Return P(q)^exponent, P=product(1-q^m)^(-1), by log derivative."""
    divisor_sum = sigma(1, limit)
    result = [1] + [0] * limit
    for degree in range(1, limit + 1):
        numerator = exponent * sum(
            divisor_sum[k] * result[degree - k]
            for k in range(1, degree + 1)
        )
        assert numerator % degree == 0
        result[degree] = numerator // degree
    return result


def eisenstein(weight: int, limit: int) -> list[int]:
    coefficient = {2: -24, 4: 240}[weight]
    return [1] + [coefficient * x for x in sigma(weight - 1, limit)[1:]]


def j_moment(degree: int, inserted: bool = True) -> int:
    """CT(E2*j^degree), or CT(j^degree), using j=E4^3/Delta."""
    result = multiply(
        power(eisenstein(4, degree), 3 * degree, degree),
        euler(24 * degree, degree),
        degree,
    )
    if inserted:
        result = multiply(eisenstein(2, degree), result, degree)
    return result[degree]


def check_moment() -> list[int]:
    moments = [j_moment(degree) for degree in range(21)]
    assert moments[:2] == [1, 720]
    assert all(value % 27 == 0 for value in moments[2:])
    # Independent q-product verification of the tau congruence used in the proof.
    limit = 80
    tau = [0] + euler(-24, limit - 1)
    divisor_sum = sigma(1, limit)
    assert all((tau[n] - n * divisor_sum[n]) % 3 == 0 for n in range(1, limit + 1))
    print("PASS: Atkin moments 0..20 and tau congruence through q^80")
    return moments


def check_actual_example(moments: list[int]) -> None:
    # P_L=j^3(j^2-1440*j+155520)^2 for the independently built n=7 lattice.
    polynomial = {
        7: 1,
        6: -2880,
        5: 1440**2 + 2 * 155520,
        4: -2 * 1440 * 155520,
        3: 155520**2,
    }
    weighted = sum(coefficient * moments[degree] for degree, coefficient in polynomial.items())
    seed = sum(coefficient * j_moment(degree, inserted=False) for degree, coefficient in polynomial.items())
    limit = 7
    cube = multiply(
        power(dilate(eisenstein(4, limit), 3, limit), 3, limit),
        multiply(euler(-48, limit), dilate(euler(72, limit), 3, limit), limit),
        limit,
    )[7]
    assert weighted == 261965431524896870400
    assert seed == 273763040247727612416
    assert cube == 86387040
    assert (seed + 2 * cube) % 9 == 0
    orbifold = (seed + 2 * cube) // 9
    assert orbifold == 30418115583100042944
    assert orbifold % 24 == 0
    assert weighted % 108 == 0
    assert (9 * orbifold - weighted) % 27 == 0
    # The formal change preserves the derived congruence but changes its residue.
    assert (9 * (orbifold + 8) - (weighted + 72)) % 27 == 0
    assert (weighted + 72) % 27 == 18
    assert (orbifold + 8) % 3 == 2
    print(f"PASS: actual n=7 weighted coefficient {weighted}")
    print(f"PASS: actual n=7 orbifold dimension {orbifold}")
    print("PASS: formal constant change preserves the reduction and changes the residue")


def boundary_series(z: int, cube: bool) -> tuple[list[int], int]:
    # Formal integral choices Theta_J=E4^(3z+1), Theta_B=E4^(9z+3).
    # No compatible order-nine lattice realization is assumed for these tests.
    limit = 3 * z if cube else z
    theta_exponent = 9 * z + 3 if cube else 3 * z + 1
    denominator_exponent = 72 * z + 36 if cube else 24 * z + 12
    numerator_exponent = -12 if cube else -4
    series = multiply(
        power(eisenstein(4, limit), theta_exponent, limit),
        multiply(
            dilate(euler(numerator_exponent, limit), 3, limit),
            euler(denominator_exponent, limit),
            limit,
        ),
        limit,
    )
    return series, limit


def check_boundary() -> None:
    for z in range(9):
        primitive, limit = boundary_series(z, cube=False)
        divisor_sum = sigma(1, limit)
        correction = [
            3 * divisor_sum[k] - (9 * divisor_sum[k // 3] if k % 3 == 0 else 0)
            for k in range(limit + 1)
        ]
        correction[0] = 1
        d = multiply(primitive, correction, limit)[limit]
        correction[0] = 7
        b = multiply(primitive, correction, limit)[limit]
        assert b - d == 6 * primitive[limit]
        cube_series, cube_limit = boundary_series(z, cube=True)
        cube_sigma = sigma(1, cube_limit)
        cube_correction = [
            3 * cube_sigma[k] - (9 * cube_sigma[k // 3] if k % 3 == 0 else 0)
            for k in range(cube_limit + 1)
        ]
        cube_correction[0] = 1
        full_cube = 243 * multiply(cube_series, cube_correction, cube_limit)[cube_limit]
        selected_cube = full_cube // 3 - d
        total = 2 * b + 2 * selected_cube
        assert total == 12 * primitive[limit] + 2 * full_cube // 3
        assert total % 3 == 0
        if z == 0:
            assert (2 * b, 2 * selected_cube, total) == (14, 160, 174)
    print("PASS: smallest-defect cancellation on integral test series z=0..8")


def main() -> None:
    moments = check_moment()
    check_actual_example(moments)
    check_boundary()
    print("All balanced order-nine exact series checks passed.")


if __name__ == "__main__":
    main()
