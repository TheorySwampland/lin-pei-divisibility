# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Exact modular and scalar checks for the charge-48 pole-one system."""

from pathlib import Path
from runpy import run_path

from sympy import Matrix, Rational, expand, simplify, sinh, symbols


data = run_path(str(Path(__file__).with_name("redistribution_check.py")))
multiply, add, scale = (data[key] for key in ("multiply", "add", "scale"))
j, J, e2, delta, inverse = (
    data[key] for key in ("j", "J", "e2", "delta", "delta_inverse")
)
e4 = dict(enumerate(data["e4"]))
e4_square = multiply(e4, e4)
j_square = multiply(j, j)
j_cube = multiply(j_square, j)

five_basis = [
    multiply(e4_square, add(j_square, scale(j, -1968))),
    e4_square,
]
seven_basis = [
    multiply(delta, add(j_cube, scale(j_square, -2208))),
    multiply(delta, j),
    delta,
]
assert all(form.get(-1, 0) == 0 for form in five_basis + seven_basis)
assert five_basis[0][-2] == 1 and seven_basis[0][-2] == 1
assert multiply(e4, inverse)[0] == 264 and inverse[0] == 24

constants = [multiply(e2, power)[0] for power in (j, j_square, j_cube)]
assert constants == [720, 911520, 1301011200]
assert (constants[2] - 1968 * constants[1]) // 12 == -41071680
assert (constants[2] - 2208 * constants[1]) // 12 == -59302080

normalization = Matrix(
    [[1, 0, 1, 0, 0], [-1968, 0, -2208, 0, 0],
     [0, 1, 0, 1, 0], [0, 0, 0, 0, 1]]
)
assert normalization.rank() == 4
assert normalization.nullspace() == [Matrix([0, -1, 0, 1, 0])]
d, g, r5, r7 = symbols("d g r5 r7")
normal = Matrix([Rational(1, 60), g, Rational(-1, 60), -5952 - g, 639072 + 4*d])
assert normalization * normal == Matrix([0, 4, -5952, 639072 + 4*d])
s5 = -41071680 * normal[0] + 60 * normal[1] - 264*r5
s7 = -59302080 * normal[2] + 60 * normal[3] + normal[4]/12 - 24*r7
assert expand(264*r5 + 24*r7 + s5 + s7) == (d - 72)/3

# Each independent holomorphic trace correction adds one parameter.
joint_normalization = normalization.row_join(Matrix.zeros(4, 2))
assert len(joint_normalization.nullspace()) == 3
profile = Matrix([
    [0, 0, 0, 0, 0, 264, 24],
    [-41071680, 60, -59302080, 60, Rational(1, 12), -264, -24],
])
kernel_profiles = Matrix.hstack(*[
    profile * vector for vector in joint_normalization.nullspace()
])
assert kernel_profiles.rank() == 1
assert Matrix([[1, 1]]) * kernel_profiles == Matrix.zeros(1, 3)

# Character and Virasoro-primary dimensions, including the whole allowed range.
f = add(multiply(J, J), {0: d - 393768})
character = {power + 2: coefficient for power, coefficient in f.items()}
euler = {0: 1}
for degree in range(1, 8):
    euler = multiply(euler, {0: 1, degree: -1})
primary = multiply(character, euler)
assert expand(primary[3]) == 42987520 - d
assert expand(primary[7]) == d + 44323300777781249
dimension3 = 42987520
margin = expand(primary[7] - d*(d - 1) - dimension3*(dimension3 - 1))
assert margin == -d*d + 2*d + 42475373945018369
assert margin.subs(d, 1) == 42475373945018370
assert margin.subs(d, dimension3) == 40627447155243009

# The universal leading coefficient from the weight-five quasiprimary.
z = symbols("z")
vacuum_coefficient = ((z/(2*sinh(z/2)))**10).series(z, 0, 10).expand().coeff(z, 8)
assert vacuum_coefficient == Rational(1, 630)
c, norm = symbols("c norm", nonzero=True)
alpha5 = -4*c*norm*vacuum_coefficient
t = -16*c*norm
assert simplify(t/alpha5) == 2520

# Actual-family formulas assuming the separately proved grade-three action.
m, a7, g7, lam = symbols("m a7 g7 lam")
g5_over_t = m/60 + Rational(29047, 105)
assert simplify(g5_over_t - (684528/Rational(2520) + (300+m)/60)) == 0
xg5 = 42*g5_over_t
zt = (d - 37872 - 126*m)/(3*(m + 3300))
assert simplify(42*(300+m) + zt*(3300+m) - (d - 72)/3) == 0
beta2 = 11088 + 384*zt
assert simplify(beta2 - (-5040 + 128*(d + 377928)/(m + 3300))) == 0
assert simplify(((d-72)/3 - 42*(300+m)).subs(m, -3300)) == (d+377928)/3

kernel_direction = Matrix([0, 1, -720])
kernel_residue = Matrix([[-59302080, 60, Rational(1, 12)]])
assert kernel_residue * kernel_direction == Matrix([0])
a0, g0 = symbols("a0 g0")
primary_direction = Matrix([a0, g0, 711624960*a0 - 720*g0])
assert kernel_residue * primary_direction == Matrix([0])
assert Matrix.hstack(primary_direction, kernel_direction)[:2, :].det() == a0

print("Charge-48 normalization map: rank 4, contraction kernel dimension 1.")
print("Joint formal trace kernel: dimension 3, profile rank 1.")
print("Primary-kernel dimension margin is positive on the complete allowed interval.")
print("Actual-family multiplier, scalar profile, and residual-direction identities pass.")
print("All exact charge-48 pole-one checks passed.")
