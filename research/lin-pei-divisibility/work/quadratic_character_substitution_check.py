"""Exact scalar character substitution and triple-B16 marginal reconstruction."""

from fractions import Fraction as Q
from math import comb, isqrt


# Series variable is z=q^(1/4); all coefficients through q^8 are retained.
LIMIT = 32


def add(*series):
    return [sum(values) for values in zip(*series)]


def scale(series, scalar):
    return [scalar * value for value in series]


def mul(left, right):
    return [sum(left[j] * right[i-j] for j in range(i+1))
            for i in range(LIMIT+1)]


def power(series, exponent):
    value = [1] + [0] * LIMIT
    for _ in range(exponent):
        value = mul(value, series)
    return value


def shift(series, amount):
    return [0] * amount + series[:LIMIT+1-amount]


def oscillator(rank, spacing, odd_only=False, inversion=False):
    result = [1] + [0] * LIMIT
    for level in range(1, LIMIT//spacing+1):
        if odd_only and level % 2 == 0:
            continue
        factor = [0] * (LIMIT+1)
        for count in range(LIMIT//(spacing*level)+1):
            factor[count*spacing*level] = comb(rank+count-1, count)
            if inversion and count % 2:
                factor[count*spacing*level] *= -1
        result = mul(result, factor)
    return result


def poly_add(*terms):
    result = {}
    for term in terms:
        for key, value in term.items():
            result[key] = result.get(key, 0) + value
    return {key: value for key, value in result.items() if value}


def poly_scale(poly, scalar):
    return {key: value*scalar for key, value in poly.items() if value*scalar}


def poly_mul(left, right):
    result = {}
    for (i,j,k), value in left.items():
        for (a,b,c), other in right.items():
            # u=A^2 B^2 satisfies u^2=xy for x=A^4,y=B^4.
            pairs, remainder = divmod(k+c, 2)
            key = (i+a+pairs, j+b+pairs, remainder)
            result[key] = result.get(key, 0) + value*other
    return {key: value for key, value in result.items() if value}


def poly_power(poly, exponent):
    value = {(0,0,0): Q(1)}
    for _ in range(exponent):
        value = poly_mul(value, poly)
    return value


def polynomial_check():
    x, y, u = ({(1,0,0): Q(1)}, {(0,1,0): Q(1)}, {(0,0,1): Q(1)})
    xy = poly_mul(x, y)
    a = poly_add(poly_power(x,2), poly_power(y,2), poly_scale(xy,Q(-3,2)))
    s = poly_scale(xy,Q(1,2))
    b = poly_scale(poly_mul(u,poly_add(x,y)),Q(1,4))
    assert poly_scale(poly_power(b,2),8) == poly_add(poly_mul(a,s),poly_scale(poly_power(s,2),7))
    difference = poly_add(x,poly_scale(y,-1))
    raw = [
        poly_scale(poly_add(poly_power(x,4),poly_power(y,4),poly_scale(poly_power(difference,4),3)),Q(1,4)),
        poly_scale(poly_add(poly_power(x,4),poly_power(y,4),poly_scale(poly_power(difference,4),-1)),Q(1,4)),
        poly_scale(poly_mul(u,poly_add(poly_power(x,3),poly_power(y,3))),Q(1,4)),
        poly_scale(poly_mul(xy,poly_add(poly_power(x,2),poly_power(y,2))),Q(1,4)),
        poly_scale(poly_mul(poly_mul(u,xy),poly_add(x,y)),Q(1,4)),
        poly_scale(poly_power(xy,2),Q(1,2)),
    ]
    expected = [poly_add(poly_power(a,2),poly_power(s,2)),
                poly_scale(poly_mul(a,s),2), poly_mul(b,poly_add(a,s)),
                poly_scale(poly_add(poly_mul(a,s),poly_scale(poly_power(s,2),3)),Q(1,2)),
                poly_scale(poly_mul(b,s),2), poly_scale(poly_power(s,2),2)]
    assert raw == expected


def series_check():
    theta_a, theta_b, theta_c = ([0] * (LIMIT+1) for _ in range(3))
    for m in range(-isqrt(LIMIT)-1, isqrt(LIMIT)+2):
        if 4*m*m <= LIMIT:
            theta_a[4*m*m] += 1
            theta_c[4*m*m] += 1 if m % 2 == 0 else -1
        if (2*m+1)**2 <= LIMIT:
            theta_b[(2*m+1)**2] += 1
    p8, p16 = oscillator(8,4), oscillator(16,4)
    lattice8 = mul(scale(add(power(theta_a,8),power(theta_b,8),power(theta_c,8)),Q(1,2)),p8)
    inversion8 = oscillator(8,4,inversion=True)
    a = scale(add(lattice8,inversion8),Q(1,2))
    s = scale(add(lattice8,scale(inversion8,-1)),Q(1,2))
    b = mul(scale(add(mul(power(theta_a,6),power(theta_b,2)),
                      mul(power(theta_a,2),power(theta_b,6))),Q(1,4)),p8)
    lattice16 = mul(scale(add(power(theta_a,16),power(theta_b,16),power(theta_c,16)),Q(1,2)),p16)
    inversion16 = oscillator(16,4,inversion=True)
    actual = [scale(add(lattice16,inversion16),Q(1,2)),
              scale(add(lattice16,scale(inversion16,-1)),Q(1,2))]
    for weight in (2,4,6,8):
        actual.append(mul(scale(add(mul(power(theta_a,16-weight),power(theta_b,weight)),
                                    mul(power(theta_a,weight),power(theta_b,16-weight))),Q(1,4)),p16))
    twisted8, twisted16 = oscillator(8,2,odd_only=True), oscillator(16,2,odd_only=True)
    assert b == shift([c if i % 4 == 0 else 0 for i,c in enumerate(twisted8)],2)
    assert s == shift([c if i % 4 == 2 else 0 for i,c in enumerate(twisted8)],2)
    actual += [shift([c if i % 4 == 0 else 0 for i,c in enumerate(twisted16)],4),
               shift([c if i % 4 == 2 else 0 for i,c in enumerate(twisted16)],4)]
    expected = [add(mul(a,a),mul(s,s)), scale(mul(a,s),2), mul(b,add(a,s)),
                scale(add(mul(a,s),scale(mul(s,s),3)),Q(1,2)),
                scale(mul(b,s),2), scale(mul(s,s),2),
                add(mul(s,s),mul(b,b)), scale(mul(b,s),2)]
    assert actual == expected
    assert scale(mul(b,b),8) == add(mul(a,s),scale(mul(s,s),7))
    # Three normalized rank-eight characters acquire one factor q.
    cubic = mul(s,power(add(a,scale(s,-1)),2))
    assert cubic == [8 if i == 4 else 0 for i in range(LIMIT+1)]
    e4 = [0] * (LIMIT+1)
    e4[0] = 1
    for degree in range(1,LIMIT//4+1):
        e4[4*degree] = 240*sum(d**3 for d in range(1,degree+1) if degree % d == 0)
    assert add(a,scale(s,31)) == mul(e4,p8)
    assert all(c.denominator == 1 for row in [a,s,b]+actual for c in map(Q,row))
    assert [a[4*j] for j in range(4)] == [1,0,156,1024]
    assert [s[4*j] for j in range(1,4)] == [8,128,1088]
    assert [b[2+4*j] for j in range(4)] == [1,36,394,2776]
    assert [actual[2][2+4*j] for j in range(4)] == [1,44,966,18264]

    b16_cube = power(actual[2],3)
    profiles = [power(b,3),mul(b,power(a,2)),mul(mul(b,a),s),mul(b,power(s,2))]
    wanted = [(0,1,240),(1,168,14164),(0,8,1472),(0,0,64)]
    wanted_trace = [3,240,24,0]
    for name, profile, row, trace in zip(('C033','A0','A1','A2'),profiles,wanted,wanted_trace):
        sector = mul(profile,b16_cube)
        observed = tuple(sector[4*j] for j in (2,3,4))
        assert observed == row
        assert observed[2]-176*observed[1]+15468*observed[0] == 64
        differentiated = [Q(i,2)*c for i,c in enumerate(profile)]
        assert mul(differentiated,b16_cube)[12] == trace
        print(f'PASS: {name}: grade (2,3,4)={row}, doubled U8 trace={trace}')

    # Cusp zero: apply the exact local S matrix before differentiation.
    sa = scale(add(a,scale(s,527),scale(b,496)),Q(1,32))
    ss = scale(add(a,scale(s,15),scale(b,-16)),Q(1,32))
    sb = scale(add(a,scale(s,-17),scale(b,16)),Q(1,32))
    sb16_cube = power(mul(sb,add(sa,ss)),3)
    s_profiles = [power(sb,3),mul(sb,power(sa,2)),mul(mul(sb,sa),ss),mul(sb,power(ss,2))]
    for profile, wanted_zero in zip(s_profiles,(Q(-1,2),48,-4,0)):
        # Ordinary U8-product characters have vacuum shift -1.
        differentiated = [(Q(i,2)-2)*c for i,c in enumerate(profile)]
        assert mul(differentiated,sb16_cube)[12] == wanted_zero
    print('PASS: both cusp constants agree profile by profile')


if __name__ == '__main__':
    polynomial_check()
    series_check()
    print('PASS: exact theta polynomial identity and all eight character series through q^8')
    print('PASS: 64 N_B = d4 - 176 d3 + 15468 d2 for every sector profile')
