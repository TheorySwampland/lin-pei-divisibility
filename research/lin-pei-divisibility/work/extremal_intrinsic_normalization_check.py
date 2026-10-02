# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Exact polynomial normalization test for the first extremal primary family."""

import sympy as s

j, q = s.symbols("j q")
p4 = j**2 - 1728 * j + 393779
p6 = j**2 - 984 * j + 55420
p8 = j**2 - 1968 * j + 685389
f = j**2 - 1488 * j + 159769
polynomials = (j * p4, (j - 1728) * p6, j * p8)


def coefficient_matrix(columns, degrees):
    return s.Matrix([
        [s.expand(polynomial).coeff(j, degree) for polynomial in columns]
        for degree in degrees
    ])


matrix1 = coefficient_matrix(polynomials, (3, 2, 1, 0))
target1 = coefficient_matrix((4 * f,), (3, 2, 1, 0))
left_null = s.Matrix([[2268867755040, 1616102620, 1330080, 2311]])
assert left_null * matrix1 == s.zeros(1, 3)
assert (left_null * target1)[0] == 24678956
assert matrix1[:3, :].det() == 39934080
assert matrix1.rank() == 3
assert matrix1.row_join(target1).rank() == 4

columns2 = tuple(term for polynomial in polynomials for term in (polynomial, j * polynomial))
matrix2 = coefficient_matrix(columns2, (4, 3, 2, 1, 0))
target2 = coefficient_matrix((4 * f,), (4, 3, 2, 1, 0))

# The quoted j coefficients determine every coefficient below through q^2.
jq = q**-1 + 744 + 196884*q + 21493760*q**2 + 864299970*q**3

def eisenstein(weight):
    multiplier = {2: -24, 4: 240, 6: -504}[weight]
    return 1 + multiplier * sum(s.divisor_sigma(n, weight - 1) * q**n for n in range(1, 5))


e2, e4, e6 = (eisenstein(weight) for weight in (2, 4, 6))
series_p4 = p4.subs(j, jq)
series_p6 = p6.subs(j, jq)
series_p8 = p8.subs(j, jq)
taa = (e6 * (jq**2 - 1008*jq + 61139) - e2*e4*series_p4) / 360
tad = s.Rational(5, 672) * (e2*e6*series_p6 - e4**2 * (jq**2 - 1992*jq + 714652))
tdd = s.Rational(65, 2688) * (e4*e6 * (jq**2 - 1248*jq + 179949) - e2*e4**2*series_p8)
traces = tuple(s.expand(trace) for trace in (taa, tad, tdd))
assert all(trace.coeff(q, degree) == 0 for trace in traces for degree in (-2, -1, 0))
assert tuple(trace.coeff(q, 1) for trace in traces) == (-26182, -19650, -s.Rational(119925, 8))
assert tuple(trace.coeff(q, 2) for trace in traces) == (-158525172, -283729050, -s.Rational(2106008775, 4))

# E4^2/Delta, E6/Delta, E4/Delta start q^-1+504, q^-1-480, q^-1+264.
# Multiplication by j adds q^-2+(1248,264,1008)q^-1, respectively.
row3 = s.Matrix([[
    -30*traces[0].coeff(q, 1), -30*1248*traces[0].coeff(q, 1),
    s.Rational(56, 5)*traces[1].coeff(q, 1), s.Rational(56, 5)*264*traces[1].coeff(q, 1),
    -s.Rational(224, 65)*traces[2].coeff(q, 1), -s.Rational(224, 65)*1008*traces[2].coeff(q, 1),
]])
row4 = s.Matrix([[
    0, -30*traces[0].coeff(q, 2),
    0, s.Rational(56, 5)*traces[1].coeff(q, 2),
    0, -s.Rational(224, 65)*traces[2].coeff(q, 2),
]])
assert row3 == s.Matrix([[785460, 980254080, -220080, -58101120, 51660, 52073280]])
assert row4 == s.Matrix([[0, 4755755160, 0, -3177765360, 0, 1814407560]])
full_matrix = matrix2.col_join(row3)
assert full_matrix.det() == 1970493745734637440675840000
row_identity = s.Matrix([[163170169200, 108417600, 75960, 60, s.Rational(1, 12)]])
assert row_identity * matrix2 == row3 + row4
assert (row_identity * target2)[0] == -s.Rational(71, 3)
for beta3 in (0, -s.Rational(71, 3), 2):
    solution = full_matrix.inv() * target2.col_join(s.Matrix([beta3]))
    assert matrix2 * solution == target2
    assert (row3 * solution)[0] == beta3
    assert (row4 * solution)[0] == -s.Rational(71, 3) - beta3

print("Pole-one exact polynomial obstruction passed.")
print("Pole-two normalization has rank five and every profile (t, -71/3-t).")
print("Low-grade moment coefficients and profile row certificate passed.")
