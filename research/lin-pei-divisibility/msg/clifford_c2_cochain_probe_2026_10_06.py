"""Exact diagnostic for clifford-c2-cochain-2026-10-06.md.

This checks the displayed integral primitive and a deliberately uncorrected
flat-cocycle commutator. It does not compute a sigma Euler phase.
"""

from itertools import product
from fractions import Fraction

def test(k, chars):
 n=1<<k
 def x(i,g): return (g>>i)&1
 def p(a,g): return (a&g).bit_count()%2
 def base(i,g,h): return x(i,g)*x(i,h)
 def ap(a,g,h): return p(a,g)*p(a,h)
 def z(a,g): return ((a&g).bit_count()-p(a,g))//2
 def A(a,g,h): return sum(base(i,g,h) for i in range(k) if (a>>i)&1)
 def S(i,j,g,h,l): return base(i,g^h,l)*base(j,g,h)-base(i,g,h^l)*base(j,h,l)
 M=[[sum(((a>>i)&1)*((b>>j)&1) for r,a in enumerate(chars) for b in chars[r+1:]) for j in range(k)] for i in range(k)]
 assert all(M[i][i]%2==0 for i in range(k))
 assert all((M[i][j]+M[j][i])%2==0 for i in range(k) for j in range(i+1,k))
 def H(g,h,l):
  ans=sum((M[i][i]//2)*x(i,g)*base(i,h,l) for i in range(k))
  ans+=sum(((M[i][j]+M[j][i])//2)*x(i,g)*base(j,h,l)+M[j][i]*S(i,j,g,h,l) for i in range(k) for j in range(i+1,k))
  for r,a in enumerate(chars):
   for b in chars[r+1:]:
    ans-=z(a,g)*A(b,h,l)+A(a,g,h)*z(b,l)-z(a,g)*(A(b,h,l)-ap(b,h,l))
  return ans
 hs={(g,h,l):H(g,h,l) for g,h,l in product(range(n),repeat=3)}
 def C(g,h,l,m): return sum(ap(a,g,h)*ap(b,l,m) for r,a in enumerate(chars) for b in chars[r+1:])
 for g,h,l,m in product(range(n),repeat=4):
  dh=hs[h,l,m]-hs[g^h,l,m]+hs[g,h^l,m]-hs[g,h,l^m]+hs[g,h,l]
  assert dh==C(g,h,l,m),(g,h,l,m,dh,C(g,h,l,m))
 ds={(g,h,l):2*hs[g,h,l]-sum(p(a,g)*ap(b,h,l) for r,a in enumerate(chars) for b in chars[r+1:]) for g,h,l in product(range(n),repeat=3)}
 ns={(g,h):sum(ds[a,g,h] for a in range(n)) for g,h in product(range(n),repeat=2)}
 eps={(g,h):Fraction(ns[g,h]-ns[h,g],n) for g,h in product(range(n),repeat=2)}
 print('k',k,'nlines',len(chars),'phase residues',sorted({v%2 for v in eps.values()}))
 print('vacuum',[(h,eps[1,h]%2) for h in range(n)])
 for g,h in product(range(n),repeat=2):
  if any(p(a,g)==p(a,h)==0 for a in chars): continue
  if eps[g,h].denominator!=1: print('nonintegral nonzero',g,h,eps[g,h])
 print('nonzero phase residues',sorted({eps[g,h]%2 for g,h in product(range(n),repeat=2) if all(p(a,g) or p(a,h) for a in chars)}))

if __name__ == '__main__':
 test(2,[1]*4+[3]*4)
 test(4,list(range(1,16,2)))
