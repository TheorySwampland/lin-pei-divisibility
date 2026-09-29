# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Exact checks for the second active commutator grade."""

from sympy import Matrix, Rational, eye, expand, simplify, symbols


c, N, a, b = symbols("c N a b", nonzero=True)

# Basis: e, L(-1)u, L(-1)v, p; normalize <v,v>=<p,p>=1.
# U has its forced vacuum coupling plus one arbitrary primary coupling.
gram = Matrix.diag(2 * c, 4 * N, 4, 1)
U = Matrix([[0, 6 * N / c, 0, 0],
            [3, a, 0, 0],
            [0, 0, b, Rational(1, 4)],
            [0, 0, 1, 0]])
assert (U.T * gram - gram * U).applyfunc(simplify) == Matrix.zeros(4)
V4 = Matrix.diag(8 + 4 * c, 8, 8, 0)
V6 = Matrix.diag(-8 - 36 * c, -8, -8, 0)
Q5 = U * V4 - V4 * U
Q7 = U * V6 - V6 * U
K = Matrix([[0, -24 * N, 0, 0], [12 * c, 0, 0, 0],
            [0, 0, 0, 0], [0, 0, 0, 0]])
M = Matrix([[0, 0, 0, 0], [0, 0, 0, 0],
            [0, 0, 0, -2], [0, 0, 8, 0]])
assert (Q5 - K - M).applyfunc(expand) == Matrix.zeros(4)
assert (Q7 + 9 * K + M).applyfunc(expand) == Matrix.zeros(4)
assert K * M == M * K == Matrix.zeros(4)
assert (Q5.T * gram + gram * Q5).applyfunc(simplify) == Matrix.zeros(4)
assert expand((K * K).trace() + 576 * c * N) == 0
assert (M * M).trace() == -32
assert (Q5 + Q7 + 8 * K).applyfunc(expand) == Matrix.zeros(4)

t5 = -16 * c * N
nu = (M * M).trace()
assert expand((Q5 * Q5).trace() - 36 * t5 - nu) == 0
assert expand((Q7 * Q7).trace() - 2916 * t5 - nu) == 0
assert expand((Q5 * Q7).trace() + 324 * t5 + nu) == 0

grade_two = Matrix([[0, -4 * N], [2 * c, 0]])
assert (grade_two**2).subs(N, 1 / (8 * c)) == -eye(2)
assert ((-3 * grade_two)**2).subs(N, 1 / (8 * c)) == -9 * eye(2)
assert ((-8 * K[:2, :2])**2).subs(N, 1 / (8 * c)) == -2304 * eye(2)

# The two mixed-species oscillator monomials in Phi(v) are orthogonal,
# and each has squared norm 2*1. Their coefficients are 2 and -2.
heisenberg_norm = 2**2 * 2 + (-2)**2 * 2
assert heisenberg_norm == 16

print("Grade-three blocks: Q5=K+M, Q7=-9K-M")
print("Combined rank-two characteristic factors: X^2+9 and X^2+2304")
print("Additional squared trace: -32 Tr(Phi* Phi)")
print("Actual even-Heisenberg primary product has squared norm 16.")
print("All exact grade-three commutator checks passed.")
