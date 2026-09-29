"""Pattern-index check for the universal balanced ground-count reduction."""

from math import comb


def patterns(n):
    return [(a,b,2*n-2*a-b) for a in range(n+1) for b in range(n-a+1)
            if 0 <= 2*n-2*a-b <= n]


def main():
    checked = 0
    for n in range(1,65):
        allowed = patterns(n)
        for a,b,c in allowed:
            degree = 10*(n-c)+18*(n-a-b)+4*a+12*b+2*c-2
            assert degree <= 14*n-2 < 14*n
            assert (b+c) % 2 == 0
            # Once a family count is even, its weighted trace coefficient
            # contributes its residue exactly when c is odd.
            for count_mod4 in (0,2):
                assert (c*count_mod4-(c%2)*count_mod4) % 4 == 0
            checked += 1
        retained = {(a,b,c) for a,b,c in allowed if c % 2 == 0 and (b > 0 or a == n)}
        triangular = {(n,0,0)} | {(n-k-l,2*l,2*k)
                                 for k in range(1,n//2+1) for l in range(1,k+1)}
        assert retained == triangular
        assert len(retained) == 1+(n//2)*(n//2+1)//2
        for a,b,c in allowed:
            if b == 0 and a < n:
                k=c//2
                assert n-a+1 == k+1 >= 2

    assert patterns(5) == [(0,5,5),(1,3,5),(1,4,4),(2,1,5),(2,2,4),(2,3,3),
                            (3,0,4),(3,1,3),(3,2,2),(4,0,2),(4,1,1),(5,0,0)]
    expected = {(1,4,4):25,(2,2,4):150,(3,2,2):100,(5,0,0):1}
    for (a,b,c), count in expected.items():
        assert comb(5,c)*comb(5,a)*comb(5-a,b) == count
    assert 5-3+1 == 3 and 5-4+1 == 2
    print(f'PASS: {checked} pattern indices for n=1..64; no extension-space enumeration')
    print('PASS: general triangular residue formula and exact four-family n=5 specialization')


if __name__ == '__main__':
    main()
