"""Exact rank-120 order-four example; run with uv run <this-file>."""

from fractions import Fraction

from modular_check import colored_partition, divisor_sum, multiply, power


def dilate(series: list[int], factor: int, precision: int) -> list[int]:
    return [series[i // factor] if i % factor == 0 else 0 for i in range(precision + 1)]


def inverse(series: list[int], precision: int) -> list[int]:
    assert series[0] == 1
    result = [1] + [0] * precision
    for degree in range(1, precision + 1):
        result[degree] = -sum(
            series[index] * result[degree - index]
            for index in range(1, degree + 1)
        )
    return result


def main() -> None:
    precision = 8
    e4 = [1] + [240 * value for value in divisor_sum(precision, 3)[1:]]
    j_bar = multiply(power(e4, 3, precision), colored_partition(24, precision), precision)
    assert j_bar[:4] == [1, 744, 196884, 21493760]

    # The source-backed glued rank-24 lattice is Leech: its character is j-720.
    # The total seed has character (j-720)j^4 and central charge 120.
    leech_bar = j_bar.copy()
    leech_bar[1] -= 720
    seed_bar = multiply(power(j_bar, 4, precision), leech_bar, precision)
    seed_constant = seed_bar[5]

    n, fixed_rank, minus_rank, gaussian_pair_rank = 5, 24, 32, 32
    fixed_discriminant_exponent = 2 * fixed_rank
    assert fixed_rank + minus_rank + 2 * gaussian_pair_rank == 24 * n
    defect_exponent = (
        minus_rank + gaussian_pair_rank - fixed_discriminant_exponent
    ) // 2
    assert 2 * defect_exponent == (
        minus_rank + gaussian_pair_rank - fixed_discriminant_exponent
    )
    defect = 2**defect_exponent
    rho = Fraction(2 * minus_rank + 3 * gaussian_pair_rank, 32)
    assert (defect, rho) == (256, n)

    # t=(eta(tau)/eta(4tau))^8 = q^-1 t_bar; G_g=t*j(4tau).
    phi_eight = colored_partition(-8, precision)
    t_bar = multiply(
        phi_eight, dilate(colored_partition(8, precision), 4, precision), precision
    )
    g_bar = multiply(t_bar, dilate(j_bar, 4, precision), precision)
    g_constant = g_bar[5]

    # G_(g^2)=j(2tau)^2 E4(2tau) eta(tau)^8/eta(2tau)^16.
    square_bar = multiply(
        dilate(power(j_bar, 2, precision), 2, precision),
        dilate(e4, 2, precision),
        precision,
    )
    square_bar = multiply(square_bar, phi_eight, precision)
    square_bar = multiply(
        square_bar, dilate(colored_partition(16, precision), 2, precision), precision
    )
    square_constant = square_bar[5]

    # H_(g^2)=16 q^-1 E4(tau/2)^7 phi(tau)^8/phi(tau/2)^64.
    # Use Q=q^(1/2), so the distinguished constant is the Q^2 coefficient.
    square_twist_bar = multiply(
        power(e4, 7, precision), dilate(phi_eight, 2, precision), precision
    )
    square_twist_bar = multiply(
        square_twist_bar, colored_partition(64, precision), precision
    )
    square_twist_constant = 16 * square_twist_bar[2]

    # Exact type-zero modular covariance gives T(2,1)=G_g|gamma, gamma=(1 0;2 1).
    # t|gamma=-16t/(t+16), and j(4gamma tau)=j(tau+1/2).
    denominator = t_bar.copy()
    denominator[1] += 16
    ratio = multiply(t_bar, inverse(denominator, precision), precision)
    ratio = [-16 * value for value in ratio]
    j_half_bar = [value if degree % 2 else -value for degree, value in enumerate(j_bar)]
    inserted_square_bar = multiply(ratio, j_half_bar, precision)
    inserted_square_constant = inserted_square_bar[1]

    assert (
        seed_constant,
        g_constant,
        square_constant,
        square_twist_constant,
        inserted_square_constant,
    ) == (1699013430846144, -5952, -10675008, 21350016, -12160)

    invariant_numerator = seed_constant + 2 * g_constant + square_constant
    assert invariant_numerator % 4 == 0
    untwisted = invariant_numerator // 4

    # Integer g^2 weights split between X20 and X22; the trace resolves the split.
    assert (square_twist_constant + inserted_square_constant) % 2 == 0
    canonical_square = (square_twist_constant + inserted_square_constant) // 2
    other_square = (square_twist_constant - inserted_square_constant) // 2
    odd_twist = 2 * defect
    result = untwisted + canonical_square + odd_twist
    intermediate = (seed_constant + square_constant) // 2 + square_twist_constant

    assert (untwisted, canonical_square, other_square, odd_twist) == (
        424753355039808, 10668928, 10681088, 512
    )
    assert result == 424753365709248
    assert intermediate == 849506731435584
    assert result % 24 == intermediate % 24 == 0

    print("rank 120, n=5, (r,t,s)=(24,32,32), rho_g=5, defect=256")
    print("CT(seed), CT(G_g), CT(G_g^2):", seed_constant, g_constant, square_constant)
    print("CT(H_g^2), CT(T(2,1)):", square_twist_constant, inserted_square_constant)
    print("untwisted, canonical square twist, odd twists:", untwisted, canonical_square, odd_twist)
    print("dim W_5:", result, "= 24 *", result // 24)
    print("dim U_5:", intermediate, "= 24 *", intermediate // 24)
    print("This verifies coefficients and sector projection; lattice existence uses the cited gluing construction.")


if __name__ == "__main__":
    main()
