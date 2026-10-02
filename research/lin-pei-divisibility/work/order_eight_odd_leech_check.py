"""Exact character calculation for the rank-216 odd-Leech neighbor.

Run: uv run python research/lin-pei-divisibility/work/order_eight_odd_leech_check.py

Only bounded theta and eta power series are used; no lattice-vector enumeration.
The actual construction and canonical trace labeling are proved in the note.
"""

from fractions import Fraction
from math import isqrt

from order_eight_odd_neighbor_check import euler
from order_eight_polynomial_check import inverse, modular_series, multiply, power


def add(*series):
    return [sum(values) for values in zip(*series)]


def scale(series, factor):
    return [factor*value for value in series]


def shift(series, amount, cutoff):
    return ([0]*amount+series)[:cutoff+1]


def odd_leech_coset_series(cutoff):
    """The variable x records norm, so x=q^(1/2)."""
    theta_three = [0]*(cutoff+1)
    for coordinate in range(-isqrt(cutoff), isqrt(cutoff)+1):
        theta_three[coordinate**2] += 1
    _, e4_q, delta_q, _ = modular_series(cutoff//2)
    e4 = [e4_q[index//2] if index % 2 == 0 else 0
          for index in range(cutoff+1)]
    delta = [delta_q[index//2] if index % 2 == 0 else 0
             for index in range(cutoff+1)]
    t8 = power(theta_three, 8, cutoff)
    delta_eight_numerator = add(t8, scale(e4, -1))
    assert all(value % 16 == 0 for value in delta_eight_numerator)
    delta_eight = [value//16 for value in delta_eight_numerator]
    p = add(power(t8, 3, cutoff),
            scale(multiply(power(t8, 2, cutoff), delta_eight, cutoff), -48),
            scale(multiply(t8, power(delta_eight, 2, cutoff), cutoff), 48))
    p_sign = [(-1)**degree*coefficient for degree, coefficient in enumerate(p)]

    half_unit = [0]*(cutoff+1)
    for index in range(isqrt(cutoff)+1):
        if index*(index+1) <= cutoff:
            half_unit[index*(index+1)] = 1
    theta_two_eight = scale(shift(power(half_unit, 8, cutoff), 2, cutoff), 256)
    shadow_numerator = add(
        scale(power(theta_two_eight, 3, cutoff), -29),
        scale(multiply(power(theta_two_eight, 2, cutoff), e4, cutoff), 42),
        scale(multiply(theta_two_eight, power(e4, 2, cutoff), cutoff), 3))
    assert all(value % 16 == 0 for value in shadow_numerator)
    shadow = [value//16 for value in shadow_numerator]
    shadow_sign = scale(delta, 48)
    assert p[:7] == [1, 0, 0, 4096, 98256, 1130496, 8384512]
    assert shadow[:7] == [0, 0, 48, 0, 195456, 0, 16789312]
    return p, p_sign, shadow, shadow_sign


def main():
    cutoff = 16
    norm_cutoff = 2*cutoff
    p, p_sign, shadow, shadow_sign = odd_leech_coset_series(norm_cutoff)
    neighbor_numerator = add(
        power(p, 8, norm_cutoff),
        power(p_sign, 8, norm_cutoff),
        power(shadow, 8, norm_cutoff),
        scale(power(shadow_sign, 8, norm_cutoff), -1))
    assert all(value % 2 == 0 for value in neighbor_numerator)
    neighbor_norm = [value//2 for value in neighbor_numerator]
    assert all(neighbor_norm[index] == 0 for index in range(1, norm_cutoff+1, 2))
    neighbor = [neighbor_norm[2*index] for index in range(cutoff+1)]
    assert neighbor[:3] == [1, 0, 786048]

    _, e4, delta, _ = modular_series(cutoff)
    theta_leech = add(power(e4, 3, cutoff), scale(delta, -720))
    assert theta_leech[:3] == [1, 0, 196560]
    seed_unit = multiply(multiply(neighbor, theta_leech, cutoff),
                         euler(1, -216, cutoff), cutoff)

    fixed_square = [p_sign[index//2] if index % 2 == 0 else 0
                    for index in range(cutoff+1)]
    square_unit = multiply(power(fixed_square, 2, cutoff),
        multiply(euler(1, 24, cutoff),
            multiply(euler(2, -24, cutoff), euler(4, -48, cutoff), cutoff),
            cutoff), cutoff)
    fourth_unit = multiply(power(p_sign[:cutoff+1], 4, cutoff),
        multiply(theta_leech,
            multiply(euler(1, -24, cutoff), euler(2, -96, cutoff), cutoff),
            cutoff), cutoff)

    # t=q^-1 A, F(t)=q^-4 B, G2=q^-9 A^2 B^2/(A+16q).
    eta_unit = multiply(euler(1, 8, cutoff), euler(4, -8, cutoff), cutoff)
    f_coefficients = [48, 768, 304, 32, 1]
    f_unit = [0]*(cutoff+1)
    for degree, coefficient in enumerate(f_coefficients):
        f_unit = add(f_unit, scale(
            shift(power(eta_unit, degree, cutoff), 4-degree, cutoff), coefficient))
    denominator = eta_unit.copy()
    denominator[1] += 16
    rational_unit = multiply(power(eta_unit, 2, cutoff),
        multiply(power(f_unit, 2, cutoff), inverse(denominator, cutoff), cutoff),
        cutoff)
    assert rational_unit == square_unit

    f_at_minus_sixteen = sum(coefficient*(-16)**degree
                             for degree, coefficient in enumerate(f_coefficients))
    f_derivative = sum(degree*coefficient*(-16)**(degree-1)
                       for degree, coefficient in enumerate(f_coefficients) if degree)
    assert (f_at_minus_sixteen, f_derivative) == (48, -768)
    inserted_top = f_at_minus_sixteen**2
    inserted_constant = (2*(-16)*f_at_minus_sixteen**2
        + 2*256*f_at_minus_sixteen*f_derivative
        + 8*inserted_top)
    assert (inserted_top, inserted_constant) == (2304, -18929664)

    # The first ordinary trace and T_g(4,1) have only odd integral q-powers.
    s_unit = [eta_unit[index//2] if index % 2 == 0 else 0
              for index in range(cutoff+1)]
    r_unit = multiply(euler(2, 12, cutoff), euler(4, -12, cutoff), cutoff)
    f_s_unit = [0]*(cutoff+1)
    for degree, coefficient in enumerate(f_coefficients):
        f_s_unit = add(f_s_unit, scale(
            shift(power(s_unit, degree, cutoff), 2*(4-degree), cutoff), coefficient))
    first_rational = multiply(r_unit, f_s_unit, cutoff)
    first_theta = [p_sign[index//4] if index % 4 == 0 else 0
                   for index in range(cutoff+1)]
    first_unit = multiply(first_theta,
        multiply(r_unit, euler(8, -24, cutoff), cutoff), cutoff)
    assert first_unit == first_rational
    assert all(first_unit[index] == 0 for index in range(1, cutoff+1, 2))
    assert first_unit[9] == 0
    transformed_denominator = s_unit.copy()
    transformed_denominator[2] += 16
    transformed_s = scale(multiply(s_unit,
                                  inverse(transformed_denominator, cutoff),
                                  cutoff), -16)
    transformed_f = [0]*(cutoff+1)
    for degree, coefficient in enumerate(f_coefficients):
        transformed_f = add(transformed_f,
                            scale(power(transformed_s, degree, cutoff), coefficient))
    inserted_odd_unit = scale(multiply(r_unit, transformed_f, cutoff), -1)
    assert inserted_odd_unit[:2] == [-48, 0]
    assert all(inserted_odd_unit[index] == 0 for index in range(1, cutoff+1, 2))

    # H4 uses x=q^(1/4), and its eta denominator begins at x^-12.
    quarter_cutoff = 20
    theta_leech_quarter = [theta_leech[index//4] if index % 4 == 0 else 0
                          for index in range(quarter_cutoff+1)]
    fourth_twist = multiply(power(shadow[:quarter_cutoff+1], 4, quarter_cutoff),
        multiply(theta_leech_quarter,
            multiply(euler(4, -24, quarter_cutoff),
                     euler(2, -96, quarter_cutoff), quarter_cutoff),
            quarter_cutoff), quarter_cutoff)
    assert fourth_twist[8] == 48**4
    d_seed, g2, g4, h4 = seed_unit[9], square_unit[9], fourth_unit[9], fourth_twist[12]
    d_u = Fraction(d_seed+2*g2+g4, 4) + Fraction(h4+inserted_constant, 2)
    d_w = Fraction(d_seed+2*g2+g4+2*h4+2*inserted_constant, 8)
    assert d_u.denominator == d_w.denominator == 1
    assert d_w == d_u/2
    assert (d_seed, g2, g4, h4, inserted_constant) == (
        105364082101630340494342080, 4298304, 747824842926528,
        543871836094464, -18929664)
    assert d_u == 26341020525866477245048704 and d_u % 48 == 0
    assert d_w == 13170510262933238622524352 and d_w % 24 == 0
    print(f"Constant terms: seed={d_seed}, G2={g2}, G4={g4}, H4={h4}, K21={inserted_constant}")
    print(f"Intermediate dimension: {d_u}; residues mod24/mod48: {d_u % 24}, {d_u % 48}")
    print(f"Final dimension: {d_w}; residues mod4/mod24: {d_w % 4}, {d_w % 24}")
    print("PASS: theta/shadow, exact Hauptmodul, inserted phase, and projection identities")


if __name__ == "__main__":
    main()
