#!/usr/bin/env python3
"""Exact certificate for the sharp balanced order-nine 19-neighbor.

Run with uv run research/lin-pei-divisibility/work/order_nine_prime_neighbor_check.py.
The construction and exhaustive enumeration bounds are proved in the companion
order-nine-prime-neighbor.md. No external dependency or old certificate is run.
"""
from collections import defaultdict
from itertools import product
from math import comb
from time import monotonic

P = 19
BOUND = 4
SHIFT_SCALE = (3 * P) ** 2
CODE = [(b, a, (a+b) % 3, (a-b) % 3) for a, b in product(range(3), repeat=2)]
REG = [pow(5, i, P) for i in range(9)]
REG = [a if a <= 9 else a-P for a in REG]
PURE = [(1, -7), (5, 3), (6, -4)]
REG_EXACT = [1, 5, -13, -8, -2, 9, 7, -3, 4]
X_VECTOR = ((1, 0), (1, 0), (0, 0), (0, 0))


def multiply(a, b, cutoff, charges=False):
    out = defaultdict(int)
    if charges:
        for (qa, ca), va in a.items():
            for (qb, cb), vb in b.items():
                if qa + qb <= cutoff:
                    out[qa+qb, (ca+cb) % P] += va*vb
    else:
        for qa, va in a.items():
            for qb, vb in b.items():
                if qa + qb <= cutoff:
                    out[qa+qb] += va*vb
    return dict(out)


def multiply_many(items, cutoff, charges=False):
    out = {(0, 0): 1} if charges else {0: 1}
    for item in items:
        out = multiply(out, item, cutoff, charges)
    return out


def add(target, source):
    for key, value in source.items():
        target[key] += value


def a2_charge(r, vector):
    out = defaultdict(int)
    u, v = vector
    for x, y in product(range(-5, 6), repeat=2):
        # Lambda = (x,y) + r*(2/3,1/3), Q = x^2-x*y+y^2.
        X, Y = 3*x+2*r, 3*y+r
        numerator = X*X-X*Y+Y*Y
        assert numerator % 3 == 0
        degree = numerator // 3  # 3*Q(lambda)
        if degree <= 3*BOUND:
            numerator_b = u*(2*X-Y)+v*(-X+2*Y)
            assert numerator_b % 3 == 0
            out[degree, (numerator_b//3) % P] += 1
    return dict(out)


def a2_shift(r, vector):
    out = defaultdict(int)
    u, v = vector
    for x, y in product(range(-5, 6), repeat=2):
        X, Y = 3*P*x+2*P*r+3*u, 3*P*y+P*r+3*v
        degree = X*X-X*Y+Y*Y
        if degree <= SHIFT_SCALE*BOUND:
            out[degree] += 1
    return dict(out)


def tetracode(factors, cutoff, charges=False):
    out = defaultdict(int)
    for word in CODE:
        add(out, multiply_many([factors[i][word[i]] for i in range(4)], cutoff, charges))
    return dict(out)


def e6_coset(factors, label, cutoff, charges=False):
    out = defaultdict(int)
    for a in range(3):
        labels = ((a+label) % 3, (a-label) % 3, a)
        add(out, multiply_many([factors[i][labels[i]] for i in range(3)], cutoff, charges))
    return dict(out)


def collapse_charge(series):
    out = defaultdict(int)
    for (degree, _), value in series.items():
        out[degree] += value
    return dict(out)


def scale_charge(series, scalar):
    out = defaultdict(int)
    for (degree, charge), value in series.items():
        out[degree, scalar*charge % P] += value
    return dict(out)


def theta_polynomial(shells):
    def mul(a,b):
        return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(BOUND+1)]
    def power(a,n):
        v=[1]+[0]*BOUND
        for _ in range(n):
            v=mul(v,a)
        return v
    E=[1]+[240*sum(d**3 for d in range(1,m+1) if m % d == 0) for m in range(1,BOUND+1)]
    delta=[0,1,-24,252,-1472]
    residual=shells[:]
    result=[]
    for j in range(BOUND+1):
        a=residual[j]
        result.append(a)
        basis=mul(power(E,3*(BOUND-j)),power(delta,j))
        residual=[x-a*y for x,y in zip(residual,basis)]
    assert residual == [0]*(BOUND+1)
    return result


def verify_construction():
    assert len(set(CODE)) == 9
    assert all(sum(a*a for a in word) % 3 == 0 for word in CODE)
    assert all(tuple((a+b) % 3 for a,b in zip(x,y)) in CODE for x in CODE for y in CODE)
    assert all(sum(a*b for a,b in zip(x,y)) % 3 == 0 for x in CODE for y in CODE)

    def alpha(vector):
        x0,x1,x2 = vector[:2], vector[2:4], vector[4:]
        return (-x2[1], x2[0]-x2[1])+tuple(x0)+tuple(x1)
    for i in range(6):
        e=tuple(int(i==j) for j in range(6))
        powers=[e]
        for _ in range(9):
            powers.append(alpha(powers[-1]))
        assert powers[9] == e
        assert all(powers[6][j]+powers[3][j]+e[j] == 0 for j in range(6))
    assert all(REG_EXACT[i]+REG_EXACT[i+3]+REG_EXACT[i+6] == 0 for i in range(3))
    assert all((a-b) % P == 0 for a,b in zip(REG_EXACT,REG))
    q_pure=sum(a*a-a*b+b*b for a,b in PURE)
    q_x=sum(a*a-a*b+b*b for a,b in X_VECTOR)
    q_v=q_x*sum(a*a for a in REG_EXACT)+4*q_pure
    assert (q_x,q_pure,q_v) == (2,152,4*P*P)
    # Alpha fixes the E6 discriminant class (1,-1,0) modulo its diagonal glue.
    assert tuple((a-b) % 3 for a,b in zip((0,1,-1),(1,-1,0))) == (2,2,2)


def verify_root_system():
    """Recover the D7 simple-root Gram matrix from all retained E8 roots."""
    cosets=[]
    for r in range(3):
        entries=[]
        for x,y in product(range(-3,4),repeat=2):
            X,Y=3*x+2*r,3*y+r
            numerator=X*X-X*Y+Y*Y
            if numerator <= 9:
                assert numerator % 3 == 0
                entries.append((numerator//3,(X,Y)))
        cosets.append(entries)
    roots=set()
    for word in CODE:
        for entries in product(*(cosets[d] for d in word)):
            if sum(e[0] for e in entries) == 3:
                roots.add(sum((e[1] for e in entries),()))
    assert len(roots) == 240
    retained=[]
    for root in roots:
        charge_numerator=2*root[0]-root[1]+2*root[2]-root[3]
        assert charge_numerator % 3 == 0
        if charge_numerator == 0:
            retained.append(root)
    assert len(retained) == 84
    positive={root for root in retained if next(a for a in reversed(root) if a) > 0}
    assert len(positive) == 42
    simple=[]
    for root in positive:
        if not any(tuple(a-b for a,b in zip(root,s)) in positive for s in positive):
            simple.append(root)
    assert len(simple) == 7
    gram=[]
    for x in simple:
        row=[]
        for y in simple:
            numerator=sum(2*x[i]*y[i]-x[i]*y[i+1]-x[i+1]*y[i]+2*x[i+1]*y[i+1] for i in range(0,8,2))
            assert numerator % 9 == 0
            row.append(numerator//9)
        gram.append(row)
    assert all(gram[i][i] == 2 for i in range(7))
    assert all(gram[i][j] in (0,-1) for i in range(7) for j in range(7) if i != j)
    adjacency=[[j for j in range(7) if gram[i][j] == -1] for i in range(7)]
    assert sorted(map(len,adjacency)) == [1,1,1,2,2,2,3]
    branch=next(i for i in range(7) if len(adjacency[i]) == 3)
    arms=[]
    for first in adjacency[branch]:
        previous,current,length=branch,first,1
        while len(adjacency[current]) == 2:
            following=next(j for j in adjacency[current] if j != previous)
            previous,current=current,following
            length += 1
        assert len(adjacency[current]) == 1
        arms.append(length)
    assert sorted(arms) == [1,1,4]  # D7, rather than E7.


def euler_power(exponent, cutoff, step=1):
    result=[1]+[0]*cutoff
    for m in range(step,cutoff+1,step):
        factor=[0]*(cutoff+1)
        for k in range(cutoff//m+1):
            if exponent >= 0:
                coefficient=(-1)**k*comb(exponent,k) if k <= exponent else 0
            else:
                coefficient=comb(-exponent+k-1,k)
            factor[m*k]=coefficient
        result=[sum(result[j]*factor[i-j] for j in range(i+1)) for i in range(cutoff+1)]
    return result


def critical_dimension(shells):
    p96=euler_power(-96,BOUND)
    seed_critical=sum(shells[m]*p96[BOUND-m] for m in range(BOUND+1))
    theta_f=[1,0,0,720,0]
    numerator=euler_power(12,BOUND)
    denominator=euler_power(-36,BOUND,3)
    def mul(a,b):
        return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(BOUND+1)]
    cube_twining=mul(mul(theta_f,numerator),denominator)[BOUND]
    assert cube_twining == -9171
    assert (seed_critical+2*cube_twining) % 9 == 0
    untwisted=(seed_critical+2*cube_twining)//9
    primitive_total=6*9
    cube_total=2*((729-9)//3)
    dimension=untwisted+primitive_total+cube_total
    assert (seed_critical,untwisted,dimension) == (86528205000,9614242962,9614243496)
    assert dimension == 24*400593479 and dimension % 9 != 0
    return dimension


def run():
    amplitudes=(1,1,1,1)
    xvector=X_VECTOR
    start = monotonic()
    verify_construction()
    verify_root_system()
    assert len(set(REG)) == 9 and pow(4, 9, P) == 1 and pow(4, 3, P) != 1
    assert all((REG[(i-1) % 9]-4*REG[i]) % P == 0 for i in range(9))
    w0, w1, w2 = PURE
    c_w2 = (-w2[1], w2[0]-w2[1])
    assert all((a-4*b) % P == 0 for a,b in zip(c_w2+w0+w1, w0+w1+w2))
    assert sum(REG) % P == 0

    zero = [a2_charge(r, (0, 0)) for r in range(3)]
    root = [a2_charge(r, (1, 0)) for r in range(3)]
    x_factors = [[a2_charge(r, vector) for r in range(3)] for vector in xvector]
    e8_charge = tetracode(x_factors, 3*BOUND, True)
    assert collapse_charge(e8_charge) == {0: 1, 3: 240, 6: 2160, 9: 6720, 12: 17520}
    e8_factors = [{(q, a*c % P): value for (q,c),value in e8_charge.items()} for a in REG]
    regular_charge = multiply_many(e8_factors, 3*BOUND, True)

    pure_factors = [[a2_charge(r, vector) for r in range(3)] for vector in PURE]
    e6_pure_charge = [e6_coset(pure_factors, d, 3*BOUND, True) for d in range(3)]
    e6_zero = [e6_coset([zero]*3, d, 3*BOUND, True) for d in range(3)]
    assert e8_charge.get((3,0),0) == 84
    assert sum(value for (q,c),value in e6_pure_charge[0].items() if q == 3) == 72
    assert e6_pure_charge[0].get((3,0),0) == 0
    niemeier_charge = tetracode([[scale_charge(e6_pure_charge[d], amplitude) for d in range(3)] for amplitude in amplitudes], 3*BOUND, True)
    assert collapse_charge(niemeier_charge)[3] == 288
    seed_charge = multiply(regular_charge, niemeier_charge, 3*BOUND, True)
    assert all(q % 3 == 0 for q,c in seed_charge)
    seed = [sum(seed_charge.get((3*m,c),0) for c in range(P)) for m in range(BOUND+1)]
    assert seed == [1,2448,2904768,2227882176,1228597164864]
    assert theta_polynomial(seed) == [1,-432,0,0,0]
    charge1 = [seed_charge.get((3*m,1),0) for m in range(BOUND+1)]
    for m in range(BOUND+1):
        assert len({seed_charge.get((3*m,c),0) for c in range(1,P)}) == 1
    kernel = [seed_charge.get((3*m,0),0) for m in range(BOUND+1)]

    zero_shift = [a2_shift(r, (0,0)) for r in range(3)]
    e8_shift_factors = []
    for a in REG:
        vectors = [tuple(((a*u+9) % P)-9 for u in vector) for vector in xvector]
        factors = [[a2_shift(r, vector) for r in range(3)] for vector in vectors]
        e8_shift_factors.append(tetracode(factors, SHIFT_SCALE*BOUND))
    regular_shift = multiply_many(e8_shift_factors, SHIFT_SCALE*BOUND)

    pure_shift_factors = [[a2_shift(r, vector) for r in range(3)] for vector in PURE]
    e6_pure_shift = [e6_coset(pure_shift_factors, d, SHIFT_SCALE*BOUND) for d in range(3)]
    e6_zero_shift = [e6_coset([zero_shift]*3, d, SHIFT_SCALE*BOUND) for d in range(3)]
    all_e6_shift = []
    for amplitude in amplitudes:
        vectors = [tuple(((amplitude*a+9) % P)-9 for a in vector) for vector in PURE]
        factors = [[a2_shift(r, vector) for r in range(3)] for vector in vectors]
        all_e6_shift.append([e6_coset(factors, d, SHIFT_SCALE*BOUND) for d in range(3)])
    niemeier_shift = tetracode(all_e6_shift, SHIFT_SCALE*BOUND)
    shifted = multiply(regular_shift, niemeier_shift, SHIFT_SCALE*BOUND)
    shift_int = [shifted.get(m*SHIFT_SCALE, 0) for m in range(BOUND+1)]
    assert shift_int == [0,0,0,18474,362566020]
    neighbor = [kernel[m]+18*shift_int[m] for m in range(BOUND+1)]
    assert all(neighbor[m]-seed[m] == 18*(shift_int[m]-charge1[m]) for m in range(BOUND+1))
    assert neighbor[0] == 1
    assert all(neighbor[m] % 9 == 0 for m in [1,2,4])
    residue = (neighbor[4]//9+2*neighbor[1]//9) % 3
    poly = theta_polynomial(neighbor)
    assert neighbor == [1,756,307836,134903088,71988422112]
    assert poly == [1,-2124,1017180,-54756864,14155776]
    assert poly[-1] == 27*2**19 and poly[-1] % 81 != 0
    assert residue == 0
    constant=poly[-1]
    v3=0
    while constant and constant % 3 == 0:
        constant //= 3
        v3 += 1
    dimension=critical_dimension(neighbor)
    print('PASS: exact 19-neighbor construction, finite gluing and eigenline checks.')
    print('Shell coefficients:',neighbor)
    print('Theta polynomial coefficients:',poly)
    print('P(0) = 27*2^19; 81 does not divide P(0).')
    print('Orbifold critical dimension:',dimension,'= 24*400593479.')
    print('Elapsed seconds:',round(monotonic()-start,4))


if __name__ == '__main__':
    run()
