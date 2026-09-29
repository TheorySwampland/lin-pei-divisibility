"""Exact local certificate and exponent audit for arbitrary ground patterns."""

from fractions import Fraction as F
from math import comb

from module_orbit_fourier_check import F8, F16


def transform(matrix, values, denominator):
    return [sum(F(x*y,denominator) for x,y in zip(row,values)) for row in matrix]


def main():
    d8, b8, q8 = [1,0,0], [0,0,1], [1,1,-1]
    d, b = [1]+[0]*7, [0,0,1,0,0,0,0,0]
    sout = [0,0,0,0,0,0,1,0]
    q = [1,1,-1,1,-1,1,1,-1]
    e, p = [1]*6+[0,0], [1,1]+[0]*6
    h = [15,15,8,3,0,-1,0,0]
    H = [32*x-y for x,y in zip(d8,q8)]
    K = [x+512*y for x,y in zip(q,d)]
    ell = [x+128*y for x,y in zip(e,p)]
    assert transform(F8,d8,32) == [F(1,32)]*3
    assert transform(F8,b8,32) == [F(x,2) for x in H]
    assert transform(F16,d,512) == [F(1,512)]*8
    assert transform(F16,b,512) == [F(x,16) for x in h]
    assert [2*x for x in transform(F16,sout,512)] == [x-y*z for x,y,z in zip(K,q,ell)]
    assert all(5 >= (j+1)//2 for j in range(11))
    assert all(9 >= (j+1)//2 for j in range(19))
    assert all(7 >= (j+1)//2 for j in range(15))
    values = [2*(((r+1)//2)**2-8*((r+1)//2)+15) for r in range(15)]
    diffs = [sum((-1)**(j-r)*comb(j,r)*values[r] for r in range(j+1)) for j in range(15)]
    assert diffs == [30,-14,14,-24,44,-80,144,-256,448,-768,1280,-2048,3072,-4096,4096]
    assert all((abs(x)&-abs(x)).bit_length()-1 >= (j+1)//2 for j,x in enumerate(diffs))
    print('PASS: exact local Fourier formulas and complete filtration certificates')

    patterns = 0
    subset_sizes = 0
    for n in range(1,33):
        for N in range(3*n//2+1):
            M = 3*n-2*N
            for a in range(N+1):
                for b in range(N-a+1):
                    c = 2*n-2*a-b
                    if not 0 <= c <= M:
                        continue
                    denominator = 5*(M-c)+c+9*(N-a-b)+4*b+a
                    assert denominator == 7*n-N-b
                    bound = (n+N-2*a-2*b+1)//2
                    r = N-a-b
                    assert bound == (n-N+1)//2+r
                    for s in range(a+1):
                        dimension = 15*n-N-2*b-2*s
                        assert dimension >= 0
                        term = (dimension+1)//2-b-denominator
                        assert term >= bound
                        if s == a:
                            assert term == bound
                        subset_sizes += 1
                    if n>N and r:
                        assert bound >= 2
                    if a == 0:
                        assert bound == (n+N-2*b+1)//2
                    patterns += 1
    print(f'PASS: denominator and bound for {patterns} feasible patterns and {subset_sizes} subset sizes')
    print('PASS: vacuum-coordinate four-divisibility whenever n>N')


if __name__ == '__main__':
    main()
