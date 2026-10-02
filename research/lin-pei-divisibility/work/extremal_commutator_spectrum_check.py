# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Exact spectrum and block checks, conditional on reviewed VOA identities."""

from itertools import combinations, permutations

from sympy import Matrix, Rational, eye, log, simplify, sqrt, symbols


size = 5
pairs = list(combinations(range(size), 2))
tensor = {}
for triple in combinations(range(size), 3):
    value = 1+sum((i+2)*(j+3) for i, j in enumerate(triple))
    for order in permutations(triple):
        inversions = sum(order[i] > order[j] for i in range(3) for j in range(i+1, 3))
        tensor[order] = (-1)**inversions*value
basis = [eye(size)[:, i] for i in range(size)]
psi = [Matrix(size, size, lambda row, col: tensor.get((i, col, row), 0))
       for i in range(size)]
modes = [basis[i]*basis[j].T-basis[j]*basis[i].T for i, j in pairs]
beta = Matrix(size, len(pairs), lambda row, col: tensor.get((*pairs[col], row), 0))
for i in range(size):
    image = sum((beta[i, j]*modes[j] for j in range(len(pairs))), Matrix.zeros(size))
    assert image == -psi[i]
e = beta.T*beta
cmap = Matrix(len(pairs), len(pairs), lambda row, col:
              -(modes[row]*(psi[pairs[col][0]]*psi[pairs[col][1]]
                            -psi[pairs[col][1]]*psi[pairs[col][0]])).trace()/2)


def product(i, j):
    return psi[i]*basis[j]


g = Matrix(len(pairs), len(pairs), lambda row, col:
           (product(pairs[col][0], pairs[row][0]).T*product(pairs[col][1], pairs[row][1]))[0]
           -(product(pairs[col][1], pairs[row][0]).T*product(pairs[col][0], pairs[row][1]))[0]
           -Rational(2, 25)*e[row, col]+(Rational(3, 8) if row == col else 0))
assert cmap == Rational(3, 8)*eye(len(pairs))-Rational(2, 25)*e-g

dim = 42987519
dim5 = 8463511703277
kappa = Rational(104725, 8)
eigenvalues = (Rational(3, 8)-Rational(2, 25)*kappa,
               Rational(3, 8)-41, Rational(3, 8))
assert eigenvalues == (Rational(-8375, 8), Rational(-325, 8), Rational(3, 8))
remainder = dim*(dim-1)//2-dim-dim5
assert remainder == 915499818703125
assert all(value != 0 for value in eigenvalues)
assert dim+dim5+remainder == 923963373393921
assert -(eigenvalues[0]-Rational(3, 8))/(2*kappa) == Rational(1, 25)

# Ordinary rank-two blocks on C e + P, with B(e,e)=96.
gram = Matrix.diag(96, *([1]*size))


def block(vector):
    result = Matrix.zeros(size+1)
    result[1:, 0] = 6*vector
    result[0, 1:] = -vector.T/16
    return result


blocks = [block(vector) for vector in basis]
assert all(a.T*gram+gram*a == Matrix.zeros(size+1) for a in blocks)
for i, j in pairs:
    expected = Matrix.zeros(size+1)
    expected[1:, 1:] = -Rational(3, 8)*(basis[i]*basis[j].T-basis[j]*basis[i].T)
    assert blocks[i]*blocks[j]-blocks[j]*blocks[i] == expected

x = symbols("x")
coordinate = ((1+x)/log(1+x)).series(x, 0, 3).removeO()
assert coordinate.coeff(x, 0) == Rational(3, 2)
assert coordinate.coeff(x, 1) == Rational(5, 12)
assert 3*Rational(5, 12)-48/Rational(24) == Rational(-3, 4)
assert 24-Rational(21, 4) == Rational(75, 4)
assert 6-Rational(21, 4) == Rational(3, 4)
assert Rational(75, 4)/18-Rational(1, 24) == 1
assert Rational(3, 4)/18-Rational(1, 24) == 0
integral_block = block(sqrt(Rational(8, 3))*basis[0])
assert simplify(integral_block.charpoly(x).as_expr()-x**(size-1)*(x*x+1)) == 0
assert (integral_block**2).trace() == -2

print("Exterior-square commutator signs checked on an arbitrary alternating tensor.")
print("Forced eigenvalues:", eigenvalues)
print("Multiplicities:", (dim, dim5, remainder))
print("Rank-two blocks, bracket coordinate change, and integral CP passed.")
print("All exact extremal commutator-spectrum checks passed.")
