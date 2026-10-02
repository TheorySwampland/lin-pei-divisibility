"""Exact character check for the shifted defect-one odd-neighbor family.

Run: uv run python research/lin-pei-divisibility/work/order_eight_odd_neighbor_check.py

The actual lattice construction and canonical phase are proved in
order-eight-odd-neighbor.md.  All arithmetic here is integral or rational;
the rational-function identity is also checked beyond the necessary pole data.
"""

from fractions import Fraction
from math import comb, isqrt

from order_eight_polynomial_check import inverse, modular_series, multiply, power


def euler(step, exponent, cutoff):
    result = [1] + [0] * cutoff
    for index in range(step, cutoff+1, step):
        factor = [0] * (cutoff+1)
        for count in range(cutoff // index+1):
            if exponent >= 0:
                coefficient = ((-1)**count * comb(exponent, count)
                               if count <= exponent else 0)
            else:
                coefficient = comb(-exponent+count-1, count)
            factor[count*index] = coefficient
        result = multiply(result, factor, cutoff)
    return result


def d12_coset_series(cutoff):
    """Use variable x with a vector of norm a contributing x^a."""
    integer = [0] * (cutoff+1)
    for coordinate in range(-isqrt(cutoff), isqrt(cutoff)+1):
        integer[coordinate**2] += 1
    integer = power(integer, 12, cutoff)
    half_unit = [0] * (cutoff+1)
    for index in range(isqrt(cutoff)+1):
        if index*(index+1) <= cutoff:
            half_unit[index*(index+1)] = 1
    half_unit = power(half_unit, 12, cutoff)
    spinor = [0]*3 + [2048*value for value in half_unit[:-3]]
    even_integer = [value if degree % 2 == 0 else 0
                    for degree, value in enumerate(integer)]
    odd_integer = [value if degree % 2 else 0
                   for degree, value in enumerate(integer)]
    p = [a+b for a, b in zip(even_integer, spinor)]
    p_sign = [a-b for a, b in zip(even_integer, spinor)]
    shadow = [a+b for a, b in zip(odd_integer, spinor)]
    shadow_sign = [a-b for a, b in zip(odd_integer, spinor)]
    return p, p_sign, shadow, shadow_sign


def main():
    cutoff = 12
    norm_cutoff = 2*cutoff
    p, p_sign, shadow, shadow_sign = d12_coset_series(norm_cutoff)
    assert p[:6] == [1, 0, 264, 2048, 7944, 24576]
    assert shadow[:6] == [0, 24, 0, 3808, 0, 50448]
    numerator = [a+b+c-d for a, b, c, d in zip(
        power(p, 8, norm_cutoff), power(p_sign, 8, norm_cutoff),
        power(shadow, 8, norm_cutoff), power(shadow_sign, 8, norm_cutoff))]
    assert all(value % 2 == 0 for value in numerator)
    neighbor_norm = [value//2 for value in numerator]
    assert all(neighbor_norm[degree] == 0
               for degree in range(1, norm_cutoff+1, 2))
    neighbor = [neighbor_norm[2*degree] for degree in range(cutoff+1)]
    assert neighbor[0:2] == [1, 2112]

    _, e4, delta, _ = modular_series(cutoff)
    e4_cube = power(e4, 3, cutoff)
    theta_fixed = [0] * (cutoff+1)
    for norm in range(cutoff//2+1):
        theta_fixed[2*norm] = p_sign[norm]
    square_unit = multiply(power(theta_fixed, 2, cutoff),
        multiply(euler(1, 24, cutoff),
            multiply(euler(2, -24, cutoff), euler(4, -24, cutoff), cutoff),
            cutoff), cutoff)
    assert square_unit[5] == -62400

    # t = q^{-1} A(q), R(t) = q^{-5} A^2 B^2/(A+16q).
    eta_unit = multiply(euler(1, 8, cutoff), euler(4, -8, cutoff), cutoff)
    assert eta_unit[:3] == [1, -8, 20]
    b_unit = power(eta_unit, 2, cutoff)
    for degree in range(1, cutoff+1):
        b_unit[degree] += 16*eta_unit[degree-1]
    b_unit[2] += 24
    denominator = eta_unit.copy()
    denominator[1] += 16
    rational_unit = multiply(power(eta_unit, 2, cutoff),
        multiply(power(b_unit, 2, cutoff), inverse(denominator, cutoff), cutoff),
        cutoff)
    assert rational_unit == square_unit
    assert rational_unit[0] == 1

    # Polynomial part plus 147456/(t+16); exact numerator certificate.
    polynomial_part = [-9216, 576, 0, 48, 16, 1]
    rational_numerator = [0]*7
    for degree, coefficient in enumerate(polynomial_part):
        rational_numerator[degree] += 16*coefficient
        rational_numerator[degree+1] += coefficient
    rational_numerator[0] += 147456
    assert rational_numerator == [0, 0, 576, 768, 304, 32, 1]
    assert polynomial_part[0] + 147456//16 == 0  # Holomorphic, zero cusp 0.
    inserted_top = Fraction(147456, 256)
    inserted_constant = (sum(coefficient*(-16)**degree
                             for degree, coefficient in enumerate(polynomial_part))
                         + Fraction(147456, 32))
    assert inserted_top == 576
    assert inserted_constant == -210432

    # G1 = q^{-5} R(q) [A(q)^2+16q^2 A(q)+24q^4], where
    # s=q^{-2} A(q), r=q^{-1} R(q), and both units have only even powers.
    s_unit = [eta_unit[degree//2] if degree % 2 == 0 else 0
              for degree in range(cutoff+1)]
    r_unit = multiply(euler(2, 12, cutoff), euler(4, -12, cutoff), cutoff)
    s_polynomial = power(s_unit, 2, cutoff)
    for degree in range(2, cutoff+1):
        s_polynomial[degree] += 16*s_unit[degree-2]
    s_polynomial[4] += 24
    first_rational = multiply(r_unit, s_polynomial, cutoff)
    first_theta = [0]*(cutoff+1)
    for norm in range(cutoff//4+1):
        first_theta[4*norm] = p_sign[norm]
    first_unit = multiply(first_theta,
        multiply(r_unit, euler(8, -12, cutoff), cutoff), cutoff)
    assert first_unit == first_rational
    assert first_unit[5] == 0
    assert all(first_unit[degree] == 0 for degree in range(1, cutoff+1, 2))

    # The transformed T_g(4,1) is q^{-1} times an even-power unit.
    odd_insert_numerator = [24*value for value in power(s_unit, 2, cutoff)]
    for degree in range(2, cutoff+1):
        odd_insert_numerator[degree] -= 3328*s_unit[degree-2]
    odd_insert_numerator[4] += 6144
    odd_insert_denominator = s_unit.copy()
    odd_insert_denominator[2] += 16
    odd_insert_unit = [-value for value in multiply(r_unit,
        multiply(odd_insert_numerator,
                 power(inverse(odd_insert_denominator, cutoff), 2, cutoff),
                 cutoff), cutoff)]
    assert odd_insert_unit[0] == -24
    assert odd_insert_unit[1] == 0
    assert all(odd_insert_unit[degree] == 0
               for degree in range(1, cutoff+1, 2))

    neighbor_constant = multiply(neighbor, euler(1, -96, cutoff), cutoff)[4]
    fourth_neighbor_constant = multiply(power(p_sign[:cutoff+1], 4, cutoff),
                                        euler(2, -48, cutoff), cutoff)[4]
    assert neighbor_constant == 756044698728
    assert fourth_neighbor_constant == 501864
    slope = Fraction(neighbor_constant+fourth_neighbor_constant, 4) + 24**4//2
    assert slope == 189011466036
    assert slope.denominator == 1 and slope % 24 == 12
    final_slope = slope/2
    assert final_slope == 94505733018 and final_slope % 24 == 18

    results = {}
    final_results = {}
    for roots in (0, 72, 720):
        theta_b = [a+(roots-720)*b for a, b in zip(e4_cube, delta)]
        seed_unit = multiply(multiply(neighbor, theta_b, cutoff),
                             euler(1, -120, cutoff), cutoff)
        fourth_unit = multiply(power(p_sign[:cutoff+1], 4, cutoff),
            multiply(theta_b, multiply(euler(1, -24, cutoff),
                                       euler(2, -48, cutoff), cutoff), cutoff), cutoff)
        # For the fourth twist use x=q^{1/4}; eta powers begin at x^{-8}.
        quarter_cutoff = 12
        theta_b_quarter = [0]*(quarter_cutoff+1)
        for degree in range(quarter_cutoff//4+1):
            theta_b_quarter[4*degree] = theta_b[degree]
        fourth_twist = multiply(power(shadow[:quarter_cutoff+1], 4, quarter_cutoff),
            multiply(theta_b_quarter,
                multiply(euler(4, -24, quarter_cutoff),
                         euler(2, -48, quarter_cutoff), quarter_cutoff),
                quarter_cutoff), quarter_cutoff)
        assert fourth_twist[4] == 24**4
        d_seed, g2, g4, h4 = seed_unit[5], square_unit[5], fourth_unit[5], fourth_twist[8]
        invariant = Fraction(d_seed+2*g2+g4, 4)
        selected = (h4+inserted_constant)/2
        d_u = invariant+selected
        assert invariant.denominator == selected.denominator == d_u.denominator == 1
        assert d_u == 323081970281088 + (roots-720)*slope
        assert d_u % 24 == 0
        results[roots] = int(d_u)
        d_w = Fraction(d_seed+2*g2+g4+2*h4+2*inserted_constant, 8)
        assert d_w == d_u/2
        assert d_w == 161540985140544 + (roots-720)*final_slope
        assert d_w.denominator == 1 and d_w % 24 == 0
        final_results[roots] = int(d_w)
        if roots == 720:
            assert (d_seed, g4, h4) == (1292157823733568, 42728500800, 63664717824)

    assert results == {0: 186993714735168, 72: 200602540289760, 720: 323081970281088}
    assert final_results == {0: 93496857367584, 72: 100301270144880,
                             720: 161540985140544}
    print("PASS: exact odd-neighbor theta, all displayed constant terms, and Hauptmodul identity")
    print(f"PASS: canonical inserted constant {inserted_constant}; affine slope {slope}")
    print(f"PASS: intermediate constants for root counts 0, 72, 720: {results}")
    print(f"PASS: odd insertion constant zero; final constants: {final_results}")


if __name__ == "__main__":
    main()
