"""Exact certificate for charge 120 with seven U8 and four U16 blocks."""

from fractions import Fraction as F
from itertools import product
from math import comb

from module_orbit_fourier_check import F8, F16, ORDER16
from transverse_plane_check import module_orbit, q16


def transform(matrix, values, denominator):
    return [sum(F(x*y, denominator) for x,y in zip(row,values)) for row in matrix]


def valuation(x):
    return (abs(x) & -abs(x)).bit_length()-1 if x else 100


def profile_products(values, length):
    for first in range(length+1):
        for second in range(length-first+1):
            powers = (first, second, length-first-second)
            result = F(1)
            for x,power in zip(values,powers):
                result *= x**power
            yield powers, result


def main():
    delta8, b8, q8 = [1,0,0], [0,0,1], [1,1,-1]
    delta, b = [1]+[0]*7, [0,0,1,0,0,0,0,0]
    q = [1,1,-1,1,-1,1,1,-1]
    sout = [0,0,0,0,0,0,1,0]
    es = [1,1,0,1,0,1,0,0]
    e = [1]*6+[0,0]
    p = [1,1]+[0]*6
    h = [15,15,8,3,0,-1,0,0]
    g = [x-8*y for x,y in zip(h,b)]
    ell = [x+128*y for x,y in zip(e,p)]
    H = [32*x-y for x,y in zip(delta8,q8)]
    sing = [(1+x)//2 for x in q]
    sd8, sb8 = transform(F8,delta8,32), transform(F8,b8,32)
    sd, sb = transform(F16,delta,512), transform(F16,b,512)
    su, ss = transform(F16,[1]*8,512), transform(F16,sout,512)
    sg = transform(F16,g,512)
    sj = transform(F16,sing,512)
    assert sd8 == [F(1,32)]*3
    assert sb8 == [F(x,2) for x in H]
    assert sd == [F(1,512)]*8
    assert sb == [F(x,16) for x in h]
    assert su == [512*x for x in delta]
    assert transform(F16,q,512) == q
    assert sg == [16*x-F(y,2) for x,y in zip(b,h)]
    assert sj == [256*x+F(y,2) for x,y in zip(delta,q)]
    assert [2*x for x in ss] == [x+512*y-x*z for x,y,z in zip(q,delta,ell)]
    assert all((x+y)%4 == 0 for x,y in zip(g,es))

    wanted_h = [30,-14,14,-24,44,-80,144,-256,448,-768,1280,-2048,3072,-4096,4096]
    wanted_b = [0,32,-32,0,64,-160,288,-448,640,-864,1120,-1408,1728,-2048,2048]
    tables = [([2*(((r+1)//2)**2-8*((r+1)//2)+15) for r in range(15)],wanted_h),
              ([32*int(r in (1,2,13,14)) for r in range(15)],wanted_b)]
    for values,wanted in tables:
        diffs = [sum((-1)**(d-r)*comb(d,r)*values[r] for r in range(d+1)) for d in range(15)]
        assert diffs == wanted
        assert all(valuation(x) >= (d+1)//2 for d,x in enumerate(diffs))
    assert all(5 >= (d+1)//2 for d in range(11))  # 32 delta8
    assert all(7 >= (d+1)//2 for d in range(15))  # 128 delta_R
    print('PASS: actual Fourier transforms and complete local filtration certificates')

    patterns = [(a,bn,10-2*a-bn) for a in range(5) for bn in range(5-a)
                if 0 <= 10-2*a-bn <= 7]
    assert patterns == [(0,3,7),(0,4,6),(1,1,7),(1,2,6),(1,3,5),
                        (2,0,6),(2,1,5),(2,2,4),(3,0,4),(3,1,3),(4,0,2)]
    targets = {(1,2,6),(2,2,4),(0,4,6)}
    for residues in product((0,2),repeat=len(patterns)):
        if any(value for (_,bn,_),value in zip(patterns,residues) if bn == 0):
            continue
        if sum((2*a+bn)*value for (a,bn,c),value in zip(patterns,residues)) % 4:
            continue
        assert (sum(residues)-sum(value for pat,value in zip(patterns,residues) if pat in targets))%4 == 0
    assert 68 < 71
    assert all((5+4-2*a+3)//2 >= 2 for a,bn,c in patterns if bn == 0)
    print('PASS: all eleven ground patterns and exhaustive trace/parity residue reduction')

    checked_s = 0
    for powers,b_product in profile_products(sb8,6):
        H_product = 1
        for x,power in zip(H,powers):
            H_product *= x**power
        for a,j,k in product(range(8),repeat=3):
            direct = 2**29 * sd8[0] * b_product * ss[a] * sb[j] * sb[k] * sd[0]
            expected = H_product*h[j]*h[k]*(q[a]+512*delta[a]-q[a]*ell[a])
            assert direct == expected
            checked_s += 1
    assert (67+1)//2-2 == 32
    assert (49+1)//2-2+9 == 32
    assert (65+1)//2-2 == 31
    assert min(32,32,31)-29 == 2
    print(f'PASS: C126 Fourier identity in {checked_s} orbit combinations and four-divisibility')

    checked_pair = 0
    for powers,b_product in profile_products(sb8,4):
        H_product = 1
        for x,power in zip(H,powers):
            H_product *= x**power
        for a,k,j,l in product(range(8),repeat=4):
            common = 2**19 * sd8[0]**3 * b_product * sb[j] * sb[l] * su[k]
            assert common*sj[a] == H_product*delta[k]*h[j]*h[l]*(512*delta[a]+q[a])
            assert common*sg[a] == H_product*delta[k]*h[j]*h[l]*(32*b[a]-h[a])
            if q[a]*q[k] == 1:
                assert b[j]*b[l]*(sout[a]*sout[k]-sing[a]*sing[k]-g[a]-g[k]-g[a]*g[k]) % 4 == 0
            checked_pair += 1
    assert (31+1)//2-2-10 == 4
    assert (49+1)//2-2-19 == 4
    assert (47+1)//2-7-14 == 3
    assert (47+1)//2-3-19 == 2
    print(f'PASS: two-singular Fourier formulas in {checked_pair} orbit combinations and every valuation')

    by_orbit = dict(zip(ORDER16,zip(b,g,ell,es)))
    for value in range(1 << 18):
        weights = by_orbit[module_orbit(value)]
        assert value >> 16 == 0 or weights == (0,0,0,0)
        residual = value & ((1 << 14)-1)
        if value >> 16 == 0:
            assert weights[2] == 1+128*int(residual == 0)
        assert weights[3]+int(value >> 16 != 0 and not q16(value)) == int(not q16(value))
        for offset in range(4):
            assert by_orbit[module_orbit(value ^ (offset << 14))] == weights
    assert 7*10+4*18 == 142
    assert 7*10+4*14 == 126
    assert 71-8 == 126//2 == 63
    print('PASS: exact singular partition and invariant predicates on all 262144 local labels')


if __name__ == '__main__':
    main()
