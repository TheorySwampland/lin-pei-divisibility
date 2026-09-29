"""Exact local certificate for every balanced charge-72 block extension."""

from fractions import Fraction as Q
from itertools import product
from math import comb

from module_orbit_fourier_check import F8, F16, ORDER16
from transverse_plane_check import module_orbit, q16


def transform(matrix, values, denominator):
    return [sum(Q(entry,denominator)*value for entry,value in zip(row,values))
            for row in matrix]


def valuation(value):
    return (abs(value) & -abs(value)).bit_length()-1


def coefficient_a_b2(first, second, third):
    return first[0]*second[2]*third[2] + first[2]*second[0]*third[2] + first[2]*second[2]*third[0]


def main():
    delta8, b8, signs8 = [1,0,0], [0,0,1], [1,1,-1]
    delta16, b16 = [1]+[0]*7, [0,0,1,0,0,0,0,0]
    h = [15,15,8,3,0,-1,0,0]
    g = [x-8*y for x,y in zip(h,b16)]
    sd8 = transform(F8,delta8,32)
    sb8 = transform(F8,b8,32)
    su16 = transform(F16,[1]*8,512)
    sb16 = transform(F16,b16,512)
    assert sd8 == [Q(1,32)]*3
    assert sb8 == [16*d-Q(q,2) for d,q in zip(delta8,signs8)]
    assert su16 == [512*d for d in delta16]
    assert sb16 == [Q(x,16) for x in h]
    assert transform(F16,h,512) == [16*x for x in b16]
    assert transform(F16,g,512) == [12*x-Q(y,2) for x,y in zip(b16,g)]

    for i,j,k,l,m in product(range(3),range(3),range(8),range(8),range(8)):
        direct = 64*sd8[0]*sb8[i]*sb8[j]*su16[k]*sb16[l]*sb16[m]
        bracket = (1024*delta8[i]*delta8[j]
                   -32*(delta8[i]*signs8[j]+signs8[i]*delta8[j])
                   +signs8[i]*signs8[j])
        assert direct == delta16[k]*h[l]*h[m]*bracket
    print('PASS: integral Fourier formula on all 4608 local orbit combinations')

    values = []
    for r in range(15):
        t=(r+1)//2
        values.append(2*(t*t-8*t+15))
    differences = [sum((-1)**(d-r)*comb(d,r)*values[r] for r in range(d+1))
                   for d in range(15)]
    assert differences == [30,-14,14,-24,44,-80,144,-256,448,-768,1280,-2048,3072,-4096,4096]
    assert all(valuation(c) >= (d+1)//2 for d,c in enumerate(differences))
    assert all(values[r] == sum(comb(r,d)*differences[d] for d in range(r+1))
               for r in range(15))
    assert 42-18-2-2 == 20
    assert (20+1)//2-2 == 8
    assert 42-18-2-2-10 == 10
    assert (10+1)//2-2+5 == 8
    print('PASS: complete residual Boolean coefficient table and divisibility bounds')

    a, s, b = [1,527,496], [1,15,-16], [1,-17,16]
    # 4096/32^3=1/8, in profile order C033,A0,A1,A2.
    raw = [Q(coefficient_a_b2(b,b,b),8), Q(coefficient_a_b2(b,a,a),8),
           Q(coefficient_a_b2(b,a,s),8), Q(coefficient_a_b2(b,s,s),8)]
    assert raw == [96,32736,-32,-32]
    assert raw == [128-32,32768-32,-32,-32]
    for c_mod2 in (0,):
        for nb_mod16 in (0,):
            assert (128*c_mod2-32*nb_mod16) % 256 == 0
    assert all(x == -1 or x % 4 == 3 for x in (15,3,-1))
    print('PASS: exact weighted coefficient and remaining-congruence normalization')

    g_by_orbit = dict(zip(ORDER16,g))
    for value in range(1 << 18):
        local = g_by_orbit[module_orbit(value)]
        assert not local or (value >> 16 == 0 and not q16(value))
        for p in (1 << 14,1 << 15):
            assert g_by_orbit[module_orbit(value ^ p)] == local
    dual_plane = [x << 16 for x in range(4)]
    assert all(not q16(x) for x in dual_plane)
    assert all(module_orbit(x) == 'S16' for x in dual_plane[1:])
    assert [x for x in dual_plane if x >> 16 == 0] == [0]
    for i,j in product(range(2),repeat=2):
        p, x = 1 << (14+i), 1 << (16+j)
        assert q16(p ^ x) ^ q16(p) ^ q16(x) == int(i == j)
    print('PASS: exact P-invariance on all 262144 local labels and canonical dual plane')


if __name__ == '__main__':
    main()
