"""Exact local certificate for every U8 x U16^4 extension at charge 72."""

from fractions import Fraction as Q
from itertools import product
from math import comb

from module_orbit_fourier_check import F8, F16, ORDER16
from transverse_plane_check import module_orbit


def transform(matrix, values, denominator):
    return [sum(Q(x,denominator)*y for x,y in zip(row,values)) for row in matrix]


def valuation(value):
    return (abs(value) & -abs(value)).bit_length()-1 if value else 100


def main():
    delta8 = [1,0,0]
    delta = [1]+[0]*7
    signs = [1,1,-1,1,-1,1,1,-1]
    b = [0,0,1,0,0,0,0,0]
    h = [15,15,8,3,0,-1,0,0]
    g = [x-8*y for x,y in zip(h,b)]
    sout = [0,0,0,0,0,0,1,0]
    sing = [(1+x)//2 for x in signs]
    sd8 = transform(F8,delta8,32)
    su8 = transform(F8,[1]*3,32)
    sd = transform(F16,delta,512)
    su = transform(F16,[1]*8,512)
    sq = transform(F16,signs,512)
    sb = transform(F16,b,512)
    sh = transform(F16,h,512)
    sg = transform(F16,g,512)
    assert sd8 == [Q(1,32)]*3 and su8 == [32,0,0]
    assert sd == [Q(1,512)]*8 and su == [512*x for x in delta]
    assert sq == signs and sb == [Q(x,16) for x in h]
    assert sh == [16*x for x in b]
    assert sg == [16*x-Q(y,2) for x,y in zip(b,h)]

    for j,l,a,k in product(range(8),repeat=4):
        # Exact Fourier integrands for 32D and 32R, respectively.
        direct_d = 16*sd8[0]*sb[j]*sb[l]*(su[a]+sq[a])*su[k]
        direct_r = 32*sd8[0]*sb[j]*sb[l]*sg[a]*su[k]
        assert direct_d == delta[k]*h[j]*h[l]*(512*delta[a]+signs[a])
        assert direct_r == delta[k]*h[j]*h[l]*(32*b[a]-h[a])
        if signs[j]*signs[l]*signs[a]*signs[k] == 1:
            original = b[j]*b[l]*sout[a]*sout[k]
            expanded = b[j]*b[l]*(sing[a]*sing[k]+g[a]+g[k]+g[a]*g[k])
            assert (original-expanded) % 4 == 0
    assert Q(32*16**3,512) == 256
    print('PASS: exact Fourier constants and singular-predicate expansion on all orbit combinations')

    b_values = [32*int(r in (1,2,13,14)) for r in range(15)]
    h_values = [2*(((r+1)//2)**2-8*((r+1)//2)+15) for r in range(15)]
    wanted_b = [0,32,-32,0,64,-160,288,-448,640,-864,1120,-1408,1728,-2048,2048]
    wanted_h = [30,-14,14,-24,44,-80,144,-256,448,-768,1280,-2048,3072,-4096,4096]
    for values,wanted in ((b_values,wanted_b),(h_values,wanted_h)):
        differences = [sum((-1)**(d-r)*comb(d,r)*values[r] for r in range(d+1))
                       for d in range(15)]
        assert differences == wanted
        assert all(valuation(c) >= (d+1)//2 for d,c in enumerate(differences))
        assert all(values[r] == sum(comb(r,d)*differences[d] for d in range(r+1))
                   for r in range(15))
    assert (41-18-4+1)//2-2 == 8  # K is divisible by 256.
    assert (41-18-6+1)//2-7 == 2  # U is divisible by four.
    print('PASS: complete filtration certificates and dimension bounds')

    for c220,c300,c131,c211 in product((0,2),repeat=4):
        total = c220+c300+c131+c211
        if c300 % 4 == 0 and (3*(c131+c211)-2*total) % 4 == 0:
            assert (total-c220) % 4 == 0
    by_orbit = {name:(b[i],g[i]) for i,name in enumerate(ORDER16)}
    for value in range(1 << 18):
        weights = by_orbit[module_orbit(value)]
        assert value >> 16 == 0 or weights == (0,0)
        for p in (1 << 14,1 << 15):
            assert by_orbit[module_orbit(value ^ p)] == weights
    print('PASS: weighted trace reduction and exact plane invariance on all 262144 local labels')


if __name__ == '__main__':
    main()
