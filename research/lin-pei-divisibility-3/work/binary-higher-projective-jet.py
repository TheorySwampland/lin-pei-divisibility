"""Exact higher binary projective jets.

Run from the repository root:
    uv run python research/lin-pei-divisibility-3/work/binary-higher-projective-jet.py

Python standard library only.  Coefficients lie in (Z/8)[zeta] with
zeta^2+zeta+1=0. The final geometric ring is
O[[a,b,s]]/(8,(2,a,b,s)^12,s^7), O=W(F_4).
The computation workspace uses ordinary degree truncation first; the final
projection is to the stable maximal-ideal quotient, not its naive lift.
"""
from pathlib import Path
import json
import time

N = 12
S_MAX = 6
RAW_N = N + 7
RAW_S = S_MAX + 7
MOD = 2
ZERO = {}
ONE = {(0,0,0,0):1}
ZETA = {(0,0,0,1):1}
AV = {(1,0,0,0):1}
BV = {(0,1,0,0):1}
SV = {(0,0,1,0):1}
START = time.monotonic()

def clean(p, out=False, stable=False):
    result={}
    for (a,b,s,z),c in p.items():
        if a+b+s >= (N if out or stable else RAW_N):
            continue
        if s > (S_MAX if out or stable else RAW_S):
            continue
        modulus = 2**min(3,N-a-b-s) if stable else MOD
        c %= modulus
        if c: result[(a,b,s,z)]=c
    return result

def add(*ps):
    d={}
    for p in ps:
        for t,c in p.items(): d[t]=d.get(t,0)+c
    return clean(d)

def scale(p,c):
    return clean({t:c*v for t,v in p.items()})

def sub(p,q): return add(p,scale(q,-1))

def mul(p,q):
    if not p or not q: return {}
    d={}
    for (a,b,s,z),v in p.items():
        for (aa,bb,ss,zz),w in q.items():
            if a+aa+b+bb+s+ss >= RAW_N or s+ss>RAW_S: continue
            abc=(a+aa,b+bb,s+ss)
            c=v*w
            if z+zz<2:
                t=abc+(z+zz,);d[t]=d.get(t,0)+c
            else:
                for k in (0,1):
                    t=abc+(k,);d[t]=d.get(t,0)-c
    return clean(d)

def power(p,n):
    q=ONE
    while n:
        if n&1:q=mul(q,p)
        n//=2
        if n:p=mul(p,p)
    return q

def shift(p,n):
    return clean({(a,b,s+n,z):c for (a,b,s,z),c in p.items() if s+n>=0})

def out(p): return clean(p,out=True)
def stable(p): return clean(p,stable=True)

def pmul(p,q):
    rr=[{} for _ in range(len(p)+len(q)-1)]
    for i,a in enumerate(p):
        for j,b in enumerate(q): rr[i+j]=add(rr[i+j],mul(a,b))
    return rr
def padd(*ps):
    rr=[{} for _ in range(max(map(len,ps)))]
    for p in ps:
        for i,a in enumerate(p):rr[i]=add(rr[i],a)
    return rr
def pscale(p,c):return [mul(a,c) for a in p]
def pcube(p):return pmul(pmul(p,p),p)

def boundary_f(U):
    u,B,q0,q1=U
    u2=power(u,2)
    return [out(sub(sub(sub(power(u,3),ONE),mul(AV,B)),scale(q0,2))),
            out(sub(add(power(q1,2),mul(mul(AV,u2),q1)),scale(mul(power(u,4),B),3))),
            out(sub(add(scale(mul(q0,q1),2),
                            mul(add(ONE,mul(AV,B)),q1),
                            mul(mul(AV,u2),q0)),
                        scale(mul(u2,power(B,2)),3))),
            out(sub(add(power(q0,2),mul(add(ONE,mul(AV,B)),q0)),power(B,3)))]

def inv_boundary(r):
    return [r[0],r[1],add(r[3],r[1]),r[2]]
def inv_projective(r):
    return [r[3],r[2],r[4],add(r[0],r[2]),add(r[1],r[3]),r[5],r[6]]

def solve(label,fn,invj,U):
    global MOD
    for modulus,step in [(2,1),(4,2),(8,4)]:
        MOD=modulus
        for iteration in range(N+2):
            F=fn(U)
            if not any(F):break
            for p in F:
                assert all(c%step==0 for c in p.values()), (label,modulus,iteration)
            bits=[{t:(c//step)%2 for t,c in p.items() if (c//step)%2} for p in F]
            MOD=2
            delta=invj(bits)
            MOD=modulus
            U=[out(add(u,scale(d,step))) for u,d in zip(U,delta)]
        assert not any(fn(U)), (label,modulus,'residual')
        print(f'{label}: modulo {modulus}, {iteration} correction rounds; {time.monotonic()-START:.1f}s',flush=True)
    return U

BOUND=solve('elliptic boundary',boundary_f,inv_boundary,[ONE,ONE,ZETA,ONE])
u,B0,q00,q10=BOUND
A0=power(u,2)

def projective_data(U):
    A1,B1,C1,U0,U1,U2,U3=U
    A=add(A0,shift(A1,1));B=add(B0,shift(B1,1));C=shift(C1,3)
    Q=[add(q00,shift(U0,1)),add(q10,shift(U1,1)),shift(U2,2),shift(U3,4)]
    X=[B,A];D=[ONE,C]
    H=padd(pcube(D),pscale(pmul(X,pmul(D,D)),AV),
           pscale(pmul(pmul(X,X),D),shift(BV,1)),
           pscale(pcube(X),shift(ONE,3)))
    E=add(H[0],scale(Q[0],2))
    F=padd(pmul(Q,Q),pmul(H,Q),
           pscale(pmul(pcube(X),pcube(D)),scale(ONE,-1)),
           [{},{},{},power(E,2)])
    return A,B,C,Q,H,E,F

WEIGHTS=[1,1,1,1,3,5,7]
def projective_f(U):
    *_,F=projective_data(U)
    return [out(shift(p,-w)) for p,w in zip(F,WEIGHTS)]

U=solve('projective normalization',projective_f,inv_projective,
        [{},{},ONE,{},{},{},{}])
A,B,C,Q,H,E,F=projective_data(U)
assert not any(projective_f(U))
for p,w in zip(F,WEIGHTS):
    low={t:c for t,c in p.items() if t[2]<w}
    assert not out(low),('forbidden lower normal term',w,low)

def const_inverse(p):
    c0=p.get((0,0,0,0),0);c1=p.get((0,0,0,1),0)
    pp={(0,0,0,0):c0,(0,0,0,1):c1}
    for x in range(MOD):
        for y in range(MOD):
            q=clean({(0,0,0,0):x,(0,0,0,1):y})
            if mul(pp,q)==ONE:return q
    raise ValueError('nonunit constant')

def unit_inverse(p):
    ci=const_inverse(p)
    f=out(sub(mul(p,ci),ONE))
    q=ONE;term=ONE
    for _ in range(1,N):
        term=out(scale(mul(term,f),-1));q=out(add(q,term))
    return out(mul(ci,q))

def cube_root(p,root_constant):
    q={t:c for t,c in root_constant.items() if sum(t[:3])==0}
    derivative=const_inverse(scale(power(q,2),3))
    for _ in range(N+1):
        residual=out(sub(power(q,3),p))
        if not residual:break
        q=out(sub(q,mul(derivative,residual)))
    assert not out(sub(power(q,3),p))
    return q

Ei=unit_inverse(out(E))
R=out(mul(shift(add(H[3],scale(Q[3],2)),-3),Ei))
T=cube_root(R,u)
Ti=unit_inverse(T)
ap=out(mul(add(H[1],scale(Q[1],2)),Ei))
bp=out(mul(mul(shift(add(H[2],scale(Q[2],2)),-1),Ei),Ti))
sp=out(shift(T,1))
J=out(sub(A,mul(B,C)))
M=out(mul(mul(Ti,power(J,3)),power(Ei,2)))
M12=out(power(M,12))
assert out({t:c for t,c in T.items() if t[2]==0})==out(u)
print(f'Parameter and Hodge extraction complete; {time.monotonic()-START:.1f}s',flush=True)

objects={'boundary_u':u,'boundary_B':B0,'boundary_Q0':q00,'boundary_Q1':q10,
         'A':A,'B':B,'C':C,'E':E,'Q0':Q[0],'Q1':Q[1],'Q2':Q[2],'Q3':Q[3],
         'a_prime':ap,'b_prime':bp,'s_prime':sp,'T':T,'M':M,'M12':M12}
objects={name:stable(p) for name,p in objects.items()}
g=[objects['a_prime'],objects['b_prime'],objects['s_prime']]

def fmul(p,q):return stable(mul(p,q))
def fpowers(p):
    ans=[ONE]
    for _ in range(1,N):ans.append(fmul(ans[-1],p))
    return ans

def compose(p,vals):
    powers=[fpowers(v) for v in vals]
    rr={}
    for (a,b,s,z),c in p.items():
        term=fmul(fmul(powers[0][a],powers[1][b]),powers[2][s])
        if z:term=fmul(term,ZETA)
        rr=stable(add(rr,scale(term,c)))
    return rr

point=[AV,BV,SV]
norm=ONE
tnorm=ONE
center_point=None
center_m=None
center_t=None
for j in range(4):
    norm=fmul(norm,compose(objects['M'],point))
    tnorm=fmul(tnorm,compose(objects['T'],point))
    point=[compose(p,point) for p in g]
    if j==1:
        center_point=point
        center_m=norm
        center_t=tnorm
    print(f'Groupoid iterate {j+1}; {time.monotonic()-START:.1f}s',flush=True)
assert point==[AV,BV,SV], 'fourth-power parameter identity'
assert norm==ONE, 'fourth-power Hodge cocycle'
assert tnorm==ONE, 'fourth-power smoothing-unit cocycle'
print('Fourth-power parameter and Hodge identities verified.',flush=True)

atg={name:compose(objects[name],g) for name in
     ['A','B','C','E','Q0','Q1','Q2','Q3']}
d0=stable(add(ONE,fmul(objects['C'],atg['B'])))
d0i=stable(unit_inverse(d0))
d0i3=stable(power(d0i,3))
Ac=fmul(add(fmul(objects['A'],atg['A']),fmul(objects['B'],atg['C'])),d0i)
Bc=fmul(add(fmul(objects['A'],atg['B']),objects['B']),d0i)
Cc=fmul(add(fmul(objects['C'],atg['A']),atg['C']),d0i)
Ec=fmul(fmul(objects['E'],atg['E']),d0i3)
X2=[atg['B'],atg['A']]; D2=[ONE,atg['C']]
def ppow(p,n):
    q=[ONE]
    for _ in range(n):q=pmul(q,p)
    return q
Qraw=pscale([atg[f'Q{i}'] for i in range(4)],objects['E'])
for i in range(4):
    Qraw=padd(Qraw,pscale(pmul(ppow(X2,i),ppow(D2,3-i)),objects[f'Q{i}']))
Qc=[fmul(x,d0i3) for x in Qraw]
Xc=[Bc,Ac]; Dc=[ONE,Cc]
Hc=padd(pcube(Dc),pscale(pmul(Xc,pmul(Dc,Dc)),AV),
        pscale(pmul(pmul(Xc,Xc),Dc),shift(BV,1)),
        pscale(pcube(Xc),shift(ONE,3)))
Fc=padd(pmul(Qc,Qc),pmul(Hc,Qc),
        pscale(pmul(pcube(Xc),pcube(Dc)),scale(ONE,-1)),
        [{},{},{},power(Ec,2)])
assert not any(stable(p) for p in Fc), 'central projective curve identity'
new_h=[ONE,center_point[0],fmul(center_point[1],center_point[2]),stable(power(center_point[2],3))]
hcres=padd(Hc,[scale(p,2) for p in Qc],pscale(new_h,scale(Ec,-1)))
assert not any(stable(p) for p in hcres), 'central target coefficient identity'
Mc=fmul(fmul(stable(unit_inverse(center_t)),stable(power(sub(Ac,fmul(Bc,Cc)),3))),
        stable(power(unit_inverse(Ec),2)))
assert Mc==center_m, 'central projective Hodge identity'
objects.update({'central_A':Ac,'central_B':Bc,'central_C':Cc,'central_E':Ec,
                **{f'central_Q{i}':Qc[i] for i in range(4)},
                'central_a_prime':center_point[0],'central_b_prime':center_point[1],
                'central_s_prime':center_point[2],'central_T':center_t,
                'central_M':center_m,'central_M12':stable(power(center_m,12))})
print(f'Central projective map and its parameter/Hodge identities verified; {time.monotonic()-START:.1f}s',flush=True)

def records(p):
    return [dict(a=a,b=b,s=s,zeta=z,coefficient=c,
                 modulus=2**min(3,N-a-b-s))
            for (a,b,s,z),c in sorted(p.items())]
payload={
 'ring':{'coefficient':'(Z/8)[zeta]/(zeta^2+zeta+1)',
         'ideal':['(2,a,b,s)^12','s^7'],
         'branch':'r=1; residue y-shift zeta'},
 'scope':{'normal_degree':6,'dyadic_modulus':8,
          'selected_monomials':['b^4*s^4','b^3*s^6']},
 'checks':{'elliptic_boundary_residual':True,
           'seven_normalized_projective_residuals':True,
           'lower_normal_terms':True,'fourth_power_parameters':True,
           'fourth_power_hodge_cocycle':True,'fourth_power_smoothing_unit':True,
           'central_projective_curve_identity':True,
           'central_target_coefficient_identity':True,'central_projective_hodge_identity':True},
 'objects':{name:records(p) for name,p in objects.items()}}
path=Path('research/lin-pei-divisibility-3/work/binary-higher-projective-jet.json')
path.write_text(json.dumps(payload,indent=2)+'\n')
print(f'Saved {path}; {sum(len(v) for v in objects.values())} nonzero coefficient records.',flush=True)

