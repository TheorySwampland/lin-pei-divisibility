# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Necessary next-grade arithmetic for the intrinsic rank-two zero mode."""

from sympy import Matrix, Rational, simplify, symbols


norm = symbols("N")
gram0 = Matrix([[240, 144], [144, 1344]])
v0 = Matrix([Rational(-25, 131), Rational(-2, 131)])
w4 = Matrix([Rational(-69, 2096), Rational(-1, 131)])
assert gram0*v0 == Matrix([-48, -48])
assert (w4.T*gram0*w4)[0] == Rational(861, 2096)

# Independent normal-order sums on L(-4)1 and L(-2)^2 1.
assert 33+32+25+12+240 == 342
assert 39+32+15+112+144 == 342
assert Rational(342-6*8, 18) == Rational(49, 3)
assert Rational(49, 3)/8 == Rational(49, 24)

# Normal-order action on a primary-three derivative.
ordinary_vacuum = 20*w4-Matrix([Rational(15, 2), Rational(1, 2)])
mixed_vacuum = (ordinary_vacuum-6*v0)/18
assert mixed_vacuum == Rational(49, 24)*v0
assert Rational(20-6*2, 18) == Rational(4, 9)
assert Rational(4, 9)/2 == Rational(2, 9)

# On a primary-four vector, L(-1)a_3p+7Q_ap gives the stated cross block.
assert (-1-7*Rational(1, 3)+6*Rational(1, 3))/18 == Rational(-2, 27)
assert Rational(-2, 27)/Rational(-1, 3) == Rational(2, 9)
assert Rational(7-6, 18) == Rational(1, 18)

# Global canonical commutator and descendant correction have equal zero modes.
assert Rational(4, 75)*Rational(-21, 4) == Rational(-7, 25)
assert Rational(25, 24)*Rational(4, 75) == Rational(1, 18)

d = 42987519
k = Rational(-104725, 4)
s_partial = Rational(3, 2)*k+Rational(75, 2096)*(d-1)
assert s_partial == Rational(196359375, 131)
vacuum_cross = 2*8*sum(v0)
primary_diagonal = 4*k
s_cross = -Rational(4, 3)*s_partial
a_diagonal = -158525172-vacuum_cross-primary_diagonal-s_cross
assert vacuum_cross == Rational(-432, 131)
assert primary_diagonal == -104725
assert s_cross == Rational(-261812500, 131)
assert a_diagonal == -156421875
mixed_trace = (Rational(49, 24)**2*vacuum_cross
               +Rational(2, 9)**2*(primary_diagonal+s_cross)
               +Rational(1, 18)**2*a_diagonal)
assert mixed_trace == Rational(-1759991, 3)
assert mixed_trace*Rational(8, 3) == Rational(-14079928, 9)
assert mixed_trace*24 == -14079928
assert simplify(5*Rational(1759991, 6)*norm-3911091*Rational(3, 8)*norm-norm/24) == 0

print("Grade-four Virasoro, derivative, and primary block constants passed.")
print("Squared trace per primary norm:", mixed_trace)
print("At norm 8/3:", mixed_trace*Rational(8, 3))
print("Integral characteristic polynomials on grades 3 and 4 require norm in 24Z.")
