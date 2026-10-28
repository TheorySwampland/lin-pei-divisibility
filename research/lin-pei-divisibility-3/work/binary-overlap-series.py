"""Bounded characteristic-two separating-coordinate calculation.
Run with: uv run python research/lin-pei-divisibility-3/work/binary-overlap-series.py
Coefficient ring F_4[b][[s]], eta^2+eta+1=0.
"""
import json
from pathlib import Path

ORDER = 9
CAP = ORDER + 7
ONE = frozenset({(0, 0, 0)})
ZERO = frozenset()
B = frozenset({(0, 1, 0)})
Z = frozenset({(0, 0, 1)})

def add(*ps):
    out = set()
    for p in ps:
        out.symmetric_difference_update(p)
    return frozenset(out)

def mul(p, q):
    out = set()
    for i,j,z in p:
        for a,b,w in q:
            if i+a > CAP:
                continue
            terms = [(i+a,j+b,z+w)] if z+w < 2 else [(i+a,j+b,0),(i+a,j+b,1)]
            for t in terms:
                if t in out: out.remove(t)
                else: out.add(t)
    return frozenset(out)

def sq(p):
    out=set()
    for i,j,z in p:
        if 2*i>CAP: continue
        terms=[(2*i,2*j,0)] if z==0 else [(2*i,2*j,0),(2*i,2*j,1)]
        for t in terms:
            if t in out: out.remove(t)
            else: out.add(t)
    return frozenset(out)

def cube(p): return mul(sq(p),p)
def shift(p,d):
    return frozenset((i+d,j,z) for i,j,z in p if 0<=i+d<=CAP)
def at(p,d):
    return frozenset((0,j,z) for i,j,z in p if i==d)
def trunc(p,d):
    return frozenset(t for t in p if t[0]<=d)
def pmul(p,q):
    out=[ZERO]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): out[i+j]=add(out[i+j],mul(a,b))
    return out
def padd(*ps):
    out=[ZERO]*max(map(len,ps))
    for p in ps:
        for i,a in enumerate(p): out[i]=add(out[i],a)
    return out
def pcube(p): return pmul(pmul(p,p),p)
def scalar(p,c): return [mul(x,c) for x in p]
def unitinv(p,order=ORDER):
    q=ONE
    for i in range(1,order+1):
        q=add(q,shift(at(mul(p,q),i),i))
    return q
def cuberoot(p,order=ORDER):
    q=ONE
    for i in range(1,order+1):
        q=add(q,shift(at(add(cube(q),p),i),i))
    return q

def data(U):
    A1,B1,C1,Q0,Q1,Q2,Q3=U
    A=add(ONE,shift(A1,1)); BB=add(ONE,shift(B1,1)); C=shift(C1,3)
    Q=[add(Z,shift(Q0,1)),add(ONE,shift(Q1,1)),shift(Q2,2),shift(Q3,4)]
    ax=[BB,A]; dx=[ONE,C]
    H=padd(pcube(dx),scalar(pmul(pmul(ax,ax),dx),shift(B,1)),scalar(pcube(ax),shift(ONE,3)))
    E=H[0]
    ff=padd(pmul(Q,Q),pmul(H,Q),pmul(pcube(ax),pcube(dx)),[ZERO,ZERO,ZERO,sq(E)])
    return A,BB,C,Q,H,E,ff

U=[B,mul(B,Z),ONE,ZERO,ZERO,ZERO,ZERO]
weights=[1,1,1,1,3,5,7]
for m in range(1,ORDER+1):
    *_,ff=data(U)
    r=[at(f,m+w) for f,w in zip(ff,weights)]
    dA=r[3]; dB=r[2]; d0=add(r[0],r[2]); d1=add(r[1],r[3])
    d3=r[6]; d2=add(r[5],mul(B,r[6])); dC=add(r[4],mul(B,r[5]),mul(sq(B),r[6]))
    U=[add(u,shift(d,m)) for u,d in zip(U,[dA,dB,dC,d0,d1,d2,d3])]

A,BB,C,Q,H,E,ff=data(U)
res=[trunc(shift(f,-w),ORDER) for f,w in zip(ff,weights)]
assert all(not x for x in res),res
Ei=unitinv(E,ORDER)
ap=trunc(mul(H[1],Ei),ORDER)
T=cuberoot(mul(shift(H[3],-3),Ei),ORDER)
bp=trunc(mul(mul(shift(H[2],-1),Ei),unitinv(T,ORDER)),ORDER)
J=add(A,mul(BB,C))
M=trunc(mul(mul(unitinv(T,ORDER),cube(J)),sq(Ei)),ORDER)

def fmt(p):
    if not p: return '0'
    ts=[]
    for i,j,z in sorted(p):
        fac=[]
        if z: fac.append('eta')
        if j: fac.append('b' if j==1 else f'b^{j}')
        if i: fac.append('s' if i==1 else f's^{i}')
        ts.append('*'.join(fac) or '1')
    return ' + '.join(ts)

for name,p in [('A',A),('B',BB),('C',C),('E',E),('a_prime',ap),('b_prime_minus_b',add(bp,B)),('s_prime_over_s',T),('Hodge_multiplier',M)]:
    print(name)
    for i in range(ORDER+1):
        c=at(p,i)
        if c: print(f'  s^{i}: {fmt(c)}')
out={'order':ORDER,'a_prime':list(ap),'b_prime':list(bp),'s_prime_over_s':list(T),'hodge_multiplier':list(M)}
Path('research/lin-pei-divisibility-3/work/binary-overlap-series.json').write_text(json.dumps(out,indent=2))

def power(p,n):
    q=ONE
    while n:
        if n&1:q=mul(q,p)
        p=sq(p); n//=2
    return q

def compose(p,sval,bval,limit):
    result=ZERO
    for i,j,z in p:
        term=mul(power(sval,i),power(bval,j))
        if z: term=mul(term,Z)
        result=add(result,term)
    return trunc(result,limit)

sp=shift(T,1)
for name,p in [('square_b_minus_b',add(compose(bp,sp,bp,6),B)),
               ('square_s_minus_s',add(compose(sp,sp,bp,6),shift(ONE,1)))]:
    print(name)
    for i in range(7):
        c=at(p,i)
        if c: print(f'  s^{i}: {fmt(c)}')

def finite(p):
    return frozenset((i,j,z) for i,j,z in p if i<7 and j<8)

DELTA=add(ONE,power(B,3))
S=shift(ONE,1)
def qaction(r):
    r2=sq(r)
    bb=add(B,shift(mul(r,DELTA),2),shift(mul(r2,sq(B)),4),
           shift(r,5),shift(mul(Z,mul(power(B,4),DELTA)),6))
    ss=add(S,shift(mul(r2,B),2),shift(mul(r,sq(B)),3),
           shift(add(ONE,mul(Z,DELTA)),4),shift(mul(r2,mul(B,DELTA)),5),
           shift(mul(r,add(mul(Z,sq(B)),mul(add(ONE,Z),power(B,5)))),6))
    return finite(bb),finite(ss)

def applyq(p,g):
    return finite(compose(p,g[1],g[0],6))
def composeq(g,h):
    return applyq(g[0],h),applyq(g[1],h)
g1=qaction(ONE); gz=qaction(Z); gz2=qaction(add(ONE,Z))
center=(finite(add(B,shift(mul(power(B,4),DELTA),6))),
        finite(add(S,shift(DELTA,4))))
ident=(B,S)
assert composeq(g1,g1)==center
assert composeq(gz,gz)==center
assert composeq(gz2,gz2)==center
assert composeq(center,center)==ident
assert composeq(g1,gz)==composeq(center,gz2)
assert composeq(gz,g1)==gz2
print('Finite Q8 identities verified on b,s; the a-shifts add as r^2 Delta s^6.')

