# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Nonzero harmonic quartic invariant forced by reviewed OPE projections."""

from itertools import combinations, permutations

from sympy import Matrix, Rational, eye, kronecker_product, simplify


d = 42987519
d4 = 40448921875
d5 = 8463511703277
remaining = d*(d-1)//2-d-d5
k = Rational(-104725, 4)
g = Rational(75, 2096)
wedge_square = d*Rational(8375, 8)**2+d5*Rational(325, 8)**2+remaining*Rational(3, 8)**2
symmetric_square = k*k*d-wedge_square
assert symmetric_square == Rational(980619381258676875, 64)
phi_square = 1593**2*d4-symmetric_square+g*g*d*d
assert phi_square == Rational(22355290718576173125, 256)
scalar = (k+g*d)/(d+2)
assert scalar == Rational(24192275, 687800336)
scalar_square = 3*d*(d+2)*scalar**2
harmonic_square = phi_square-scalar_square
assert harmonic_square == Rational(7507211342219776311328125, 85975042)
assert harmonic_square != 0

# Independent finite tensor checks: no claim that this test tensor is a VOA.
size = 4
tensor = {}
for triple in combinations(range(size), 3):
    value = 1+sum((i+1)*(j+2) for i, j in enumerate(triple))
    for order in permutations(triple):
        inversions = sum(order[i] > order[j] for i in range(3) for j in range(i+1, 3))
        tensor[order] = (-1)**inversions*value
psi = [Matrix(size, size, lambda row, col: tensor.get((i, col, row), 0))
       for i in range(size)]
t = sum((kronecker_product(a, a) for a in psi), Matrix.zeros(size*size))
swap = Matrix(size*size, size*size, lambda row, col:
              1 if row//size == col%size and row%size == col//size else 0)
assert t*swap == swap*t
plus, minus = (eye(size*size)+swap)/2, (eye(size*size)-swap)/2
assert (t*t).trace() == sum((a*b).trace()**2 for a in psi for b in psi)
assert (t*t*plus).trace()+(t*t*minus).trace() == (t*t).trace()

# Rank-one fourth tensors span Sym^4; contraction against T vanishes.
for vector in (Matrix([1, 2, 3, 4]), Matrix([2, -1, 0, 3])):
    square = kronecker_product(vector, vector)
    phi = square*square.T
    assert phi*minus == Matrix.zeros(size*size)
    assert (phi*t).trace() == 0

identity_vector = Matrix([int(i == j) for i in range(size) for j in range(size)])
r = identity_vector*identity_vector.T
assert r*r == size*r
scalar_operator = r+2*plus
assert (scalar_operator*scalar_operator).trace() == 3*size*(size+2)

print("Symmetric tensor-Casimir square trace:", symmetric_square)
print("Full quartic tensor square trace:", phi_square)
print("Forced harmonic square trace:", harmonic_square)
print("Independent tensor normalization and orthogonality checks passed.")
print("The self-OPE norm cannot be a fixed multiple of the primary norm squared.")
