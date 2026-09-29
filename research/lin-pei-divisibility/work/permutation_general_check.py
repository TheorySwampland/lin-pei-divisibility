"""Finite exact check of genus-one permutation sums; run with uv run <this-file>."""
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, lcm
import sys

sys.dont_write_bytecode = True
from modular_check import multiply, power, divisor_sum, colored_partition


def compose(x, y):
    return tuple(x[y[i]] for i in range(len(x)))


def group(gens):
    identity = tuple(range(len(gens[0])))
    result = {identity}
    frontier = [identity]
    while frontier:
        x = frontier.pop()
        for y in gens:
            z = compose(x, y)
            if z not in result:
                result.add(z)
                frontier.append(z)
    return sorted(result)


def cycle(n, entries):
    p = list(range(n))
    for i, j in zip(entries, entries[1:] + entries[:1]):
        p[i] = j
    return tuple(p)


def profile(x, y):
    n = len(x)
    pending = set(range(n))
    data = []
    while pending:
        point = min(pending)
        xc = [point]
        while x[xc[-1]] != point:
            xc.append(x[xc[-1]])
        lam = len(xc)
        yp = y[point]
        mu = 1
        while yp not in xc:
            yp = y[yp]
            mu += 1
        kappa = xc.index(yp)
        orbit = set()
        for a in xc:
            b = a
            for _ in range(mu):
                orbit.add(b)
                b = y[b]
        pending -= orbit
        data.append((lam, mu, kappa))
    return tuple(sorted(data))


def profile_count(g):
    return Counter(profile(x, y) for x in g for y in g if compose(x,y) == compose(y,x))


def mobius(n):
    value = 1
    p = 2
    while p*p <= n:
        if n % p == 0:
            n //= p
            value = -value
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1
    return -value if n > 1 else value


def phi(n):
    return sum(gcd(i,n)==1 for i in range(n))


def ramanujan(n, k):
    # Trace of zeta_n**k from Q(zeta_n) to Q.
    d = n // gcd(n,k)
    return mobius(d) * phi(n) // phi(d)


def ct_profile(data, f, m):
    """Return normalized field trace of CT; full pair sum is rational by Galois symmetry."""
    denominator = lcm(*(lam for lam,mu,kappa in data))
    lower = [-m*mu*(denominator//lam) for lam,mu,kappa in data]
    remaining_lower = sum(lower)
    out = {(0,0):1}
    for (lam,mu,kappa), lo in zip(data,lower):
        remaining_lower -= lo
        qstep = mu*(denominator//lam)
        phase_step = kappa*(denominator//lam)
        result = defaultdict(int)
        for (degree,phase), a in out.items():
            upper = (-remaining_lower-degree)//qstep
            for exp in range(-m,upper+1):
                b = f[exp]
                if b:
                    result[(degree+exp*qstep, (phase+exp*phase_step)%denominator)] += a*b
        out = result
    numerator = sum(a*ramanujan(denominator,phase) for (degree,phase),a in out.items() if degree==0)
    return Fraction(numerator,phi(denominator))


def seed(poly, precision):
    m = len(poly)-1
    p = precision+m
    e4 = [1]+[240*v for v in divisor_sum(p,3)[1:]]
    jb = multiply(power(e4,3,p),colored_partition(24,p),p)
    out = defaultdict(int)
    jp = [1]+[0]*p
    for i,a in enumerate(poly):
        for d,c in enumerate(jp):
            if -m <= d-i <= precision:
                out[d-i] += a*c
        jp = multiply(jp,jb,p)
    return out


def standard_group(name,n):
    r = cycle(n,list(range(n)))
    t = cycle(n,[0,1])
    if name=='C': return group([r])
    if name=='D': return group([r,tuple((-i)%n for i in range(n))])
    if name=='S': return group([r,t])
    if name=='A': return group([cycle(n,[0,1,i]) for i in range(2,n)])
    if name=='affine': return group([r,tuple((2*i)%n for i in range(n))])
    raise ValueError(name)


def check(name, g, polys):
    n = len(g[0])
    profiles = profile_count(g)
    for poly in polys:
        m = len(poly)-1
        f = seed(poly,m*n*n+1)
        assert m*f[0] % 12 == 0
        ct = sum(count*ct_profile(p,f,m) for p,count in profiles.items())/len(g)
        assert ct.denominator == 1, (name,n,len(g),poly,ct)
        assert m*n*ct % 12 == 0, (name,n,len(g),poly,ct)
    print('PASS',name,n,'order',len(g),'profile',len(profiles),'seed',len(polys),flush=True)
    return len(polys)


def main():
    total = 0
    polys = [[a,1] for a in [-24,-12,0,12,24]]
    polys += [[b,a,1] for a in [-3,-1,0,1,3] for b in [-6,0,6]]
    polys += [[b,1,-1,1] for b in [-4,0,4]]
    for n in range(2,9):
        for name in ['C','D'] + (['S'] if n<=5 else []) + (['A'] if 3<=n<=6 else []) + (['affine'] if n in [5,7] else []):
            total += check(name,standard_group(name,n),polys)
    for n in [4,8]:
        total += check('regular_E2',group([tuple(i^bit for i in range(n)) for bit in [1,2,4] if bit<n]),polys)
    for a,b in [(2,2),(2,3),(3,2),(2,4)]:
        n = a*b
        gens=[cycle(n,list(range(a))),cycle(n,[0,1])]
        gens += [tuple((i//a+1)%b*a+i%a for i in range(n))]
        if b>2: gens += [tuple(((1-i//a) if i//a<2 else i//a)*a+i%a for i in range(n))]
        total += check(f'S{a}wrS{b}',group(gens),polys)
    assert total == 690
    print(f'Target closure: {total} finite seed/group checks passed.',flush=True)
    check_comparison()


def check_comparison():
    polys = [[a,1] for a in range(6)]
    polys += [[a,b,1] for a in range(6) for b in [-1,0,1]]
    total = 0
    for n in range(2,10):
        names = ['C','D'] + (['S'] if n<=5 else []) + (['A'] if 3<=n<=6 else [])
        for name in names:
            g = standard_group(name,n)
            profiles = profile_count(g)
            for poly in polys:
                m = len(poly)-1
                f = seed(poly,m*n*n+1)
                ct = sum(count*ct_profile(p,f,m) for p,count in profiles.items())/len(g)
                constant = Fraction(sum(count*poly[0]**len(p) for p,count in profiles.items()),len(g))
                assert (n*(ct-constant))%12 == 0,(name,n,poly,ct,constant)
                total += 1
                if name=='S' and n==5 and poly==[1,1]:
                    assert ct==75518820843763 and constant==7
                    assert (n*(ct-constant))%24==12
    assert total==576
    print('Conjectural mod-12 comparison: 576 finite checks passed.',flush=True)
    print('Mod-24 comparison fails for S5 and j+1: CT=75518820843763, O(1)=7.',flush=True)


if __name__=='__main__':
    main()
