# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Exact necessary OPE constraints for the hypothetical extremal c=48 VOA."""

from itertools import combinations, permutations

from sympy import Matrix, Rational, divisors, eye, simplify, sinh, solve, symbols


# Virasoro descendants in a_1 b and a_0 b.
x, y, u, v = symbols("x y u v")
w4 = solve([5*x + 3*y + Rational(3, 16),
            6*x + 56*y + Rational(5, 8)], [x, y])
assert w4 == {x: Rational(-69, 2096), y: Rational(-1, 131)}
assert 240*w4[x] + 144*w4[y] == -9
w5 = {x: Rational(-23, 1048), y: Rational(-1, 131)}
assert 6*w5[x] == 4*w4[x]
assert 4*w5[y] == 4*w4[y]
assert 7*w5[x] + 29*w5[y] == Rational(-3, 8)
assert 8*w5[x] + 108*w5[y] == -1
assert 480*w5[x] + 192*w5[y] == -12
assert w5[x] == (3*w4[x] + w4[y])/2 + Rational(1, 32)
assert w5[y] == w4[y]
primary_descendant = solve([3*u + 14*v - 2, 36*u + 18*v - 6], [u, v])
assert primary_descendant == {u: Rational(8, 75), v: Rational(3, 25)}
zero_mode_q_coefficient = 12*primary_descendant[v] - 3 + 1
assert zero_mode_q_coefficient == Rational(-14, 25)
assert 6*primary_descendant[u] + zero_mode_q_coefficient == Rational(2, 25)

# The primary-five quadratic trace from the vacuum and conformal line.
q, z = symbols("q z")
t = 2*sinh(z/2)


def cylinder_coefficient(weight):
    return ((z/t)**(2*weight)).series(z, 0, 2*weight).removeO().coeff(z, 2*weight-2)


alpha = -cylinder_coefficient(5)
omega = -(cylinder_coefficient(5) + Rational(5, 12)*cylinder_coefficient(4)
          + Rational(25, 24)*cylinder_coefficient(3))
assert alpha == Rational(-1, 630)
assert omega == Rational(-1, 30)


def eisenstein(weight):
    multiplier = {2: -24, 4: 240, 6: -504}[weight]
    return 1 + multiplier*sum(sum(d**(weight-1) for d in divisors(n))*q**n
                              for n in range(1, 9))


e2, e4, e6 = (eisenstein(weight) for weight in (2, 4, 6))
delta = ((e4**3-e6**2)/1728).series(q, 0, 8).removeO()
j = (e4**3/delta).series(q, 0, 6).removeO()
a5 = (-e4**2*(j**2-1968*j+685389)/630).series(q, 0, 2).removeO().expand()
t5 = (e4*e6*(j**2-1248*j+179949)
      -e2*e4**2*(j**2-1968*j+685389))/7560
t5 = t5.series(q, 0, 2).removeO().expand()
assert [a5.coeff(q, n) for n in (-2, -1, 0)] == [alpha, 0, omega]
assert all(t5.coeff(q, n) == 0 for n in (-2, -1, 0))
assert t5.coeff(q, 1) == -82

# Test the bilinear sign in the Gram formula using an arbitrary alternating
# tensor. This tensor is not claimed to satisfy the VOA projection equation.
size = 5
tensor = {}
for triple in combinations(range(size), 3):
    value = sum((i+1)*(index+2) for index, i in enumerate(triple))
    for perm in permutations(triple):
        inversions = sum(perm[i] > perm[k] for i in range(3) for k in range(i+1, 3))
        tensor[perm] = (-1)**inversions*value
basis = [eye(size)[:, i] for i in range(size)]
psi = [Matrix(size, size, lambda row, col: tensor.get((i, col, row), 0))
       for i in range(size)]
assert all(a.T == -a for a in psi)


def product(a, b):
    return sum((a[i]*psi[i]*b for i in range(size)), Matrix.zeros(size, 1))


def zero(vector):
    return sum((vector[i]*psi[i] for i in range(size)), Matrix.zeros(size))


for i, k in combinations(range(size), 2):
    a, b = basis[i], basis[k]
    mab = a*b.T-b*a.T
    rab = psi[i]*psi[k]-psi[k]*psi[i]-Rational(2, 25)*zero(product(a, b))-Rational(3, 8)*mab
    assert rab.T == -rab
    for r, s in combinations(range(size), 2):
        c, d = basis[r], basis[s]
        actual = -(c.T*rab*d)[0]
        expected = ((product(a, c).T*product(b, d))[0]
                    -(product(b, c).T*product(a, d))[0]
                    -Rational(2, 25)*(product(a, b).T*product(c, d))[0]
                    +Rational(3, 8)*((a.T*c)[0]*(b.T*d)[0]-(a.T*d)[0]*(b.T*c)[0]))
        assert simplify(actual-expected) == 0
        mcd = c*d.T-d*c.T
        wedge = (a.T*c)[0]*(b.T*d)[0]-(a.T*d)[0]*(b.T*c)[0]
        assert -(mab*mcd).trace()/2 == wedge
    for r in range(size):
        assert (mab*psi[r]).trace() == 2*tensor.get((i, k, r), 0)

dim3 = 42987519
killing_coefficient = Rational(-104725, 4)
commutator_trace = Rational(2, 25)*killing_coefficient + Rational(3, 4)
assert commutator_trace == Rational(-8375, 4)
assert commutator_trace-killing_coefficient == Rational(48175, 2)
trace_g = -Rational(23, 50)*killing_coefficient*dim3+Rational(3, 16)*dim3*(dim3-1)
assert trace_g == 8072203*dim3
assert trace_g/41 == 196883*dim3 == 8463511703277
v4 = 2*864299970+196884**2
p4 = v4-dim3-2
v5 = 2*20245856256+2*196884*21493760
assert v5-2-2*dim3-p4 == trace_g/41

print("Virasoro projection and zero-mode commutator coefficients passed.")
print("Primary-five quadratic trace: -82 times the invariant pairing.")
print("Exterior-square Gram signs checked independently on an alternating tensor.")
print("Necessary projection rank:", trace_g/41)
print("Jacobiator trace coefficient:", commutator_trace-killing_coefficient)
print("All exact extremal primary-associativity checks passed.")
