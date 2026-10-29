"""Actual opposite physical coordinate through normal degree two.
Run: uv run python research/lin-pei-divisibility-3/work/binary-opposite-normal-jet.py
Standard library only. Reads the saved actual projective coefficients.
Works modulo 8, b^5, s^3; output is restricted through point degree five.
"""
from pathlib import Path
import json
MOD=8; SB=2; BB=4; VL=-6; VH=14
O={(0,0,0,0):1}
S={(1,0,0,0):1}; B={(0,1,0,0):1}; V={(0,0,1,0):1}
Z={(0,0,0,1):1}
def clean(p):
 return {t:c%MOD for t,c in p.items() if c%MOD and 0<=t[0]<=SB and 0<=t[1]<=BB and VL<=t[2]<=VH}
def add(*ps):
 d={}
 for p in ps:
  for t,c in p.items():d[t]=d.get(t,0)+c
 return clean(d)
def scale(p,c):return clean({t:c*v for t,v in p.items()})
def sub(p,q):return add(p,scale(q,-1))
def mul(p,q):
 d={}
 for (s,b,v,z),c in p.items():
  for (ss,bb,vv,zz),cc in q.items():
   t=(s+ss,b+bb,v+vv)
   if not(0<=t[0]<=SB and 0<=t[1]<=BB and VL<=t[2]<=VH):continue
   if z+zz<2:d[t+(z+zz,)]=d.get(t+(z+zz,),0)+c*cc
   else:
    for j in (0,1):d[t+(j,)]=d.get(t+(j,),0)-c*cc
 return clean(d)
def powr(p,n):
 q=O
 while n:
  if n&1:q=mul(q,p)
  p=mul(p,p);n//=2
 return q
def ci(p):
 return {(0,0,0,z):p.get((0,0,0,z),0) for z in (0,1)}
def cinv(p):
 for a in range(8):
  for b in range(8):
   q=clean({(0,0,0,0):a,(0,0,0,1):b})
   if mul(p,q)==O:return q
 raise ValueError(('nonunit',p))
def inv(p):
 c=cinv(ci(p)); n=sub(mul(c,p),O); q=O; term=O
 for i in range(1,80):
  term=scale(mul(term,n),-1)
  if not term:break
  q=add(q,term)
 else:raise ValueError('inverse did not terminate')
 return mul(c,q)
def div(p,q):return mul(p,inv(q))
def odd(p,n):return scale(p,pow(n,-1,8))
def shv(p,n):return clean({(s,b,v+n,z):c for (s,b,v,z),c in p.items()})
def shs(p,n):return clean({(s+n,b,v,z):c for (s,b,v,z),c in p.items()})
def at(p,n):return {(0,b,v,z):c for (s,b,v,z),c in p.items() if s==n}
def dv(p):return clean({(s,b,v-1,z):v*c for (s,b,v,z),c in p.items() if v})
def small(p):
 return {t:c for t,c in p.items() if -2<=t[2]<=5}
data=json.loads(Path('research/lin-pei-divisibility-3/work/binary-higher-projective-jet.json').read_text())['objects']
def get(name,shift=0,cut=SB):
 p={}
 for x in data[name]:
  if x['a'] or not(0<=x['s']-shift<=cut) or x['b']>BB:continue
  assert x['modulus'] == 8, (name, x)
  p[(x['s']-shift,x['b'],0,x['zeta'])]=x['coefficient']
 return clean(p)
A=get('A'); BC=get('B'); E=get('E'); T=get('T')
Q0=get('Q0');Q1=get('Q1');U2=get('Q2',2,1);U3=get('Q3',4,1);C1=get('C',3,1)
ap=get('a_prime');bp=get('b_prime')
u=shv(mul(S,T),-1)
# Target stable-model unit. All Laurent poles are retained.
R=O
for _ in range(9):
 F=add(powr(R,2),mul(sub(mul(bp,V),O),R),mul(mul(ap,u),powr(R,2)),powr(V,3))
 D=add(scale(R,2),sub(mul(bp,V),O),scale(mul(mul(ap,u),R),2))
 R=sub(R,div(F,D))
resR=small(add(powr(R,2),mul(sub(mul(bp,V),O),R),mul(mul(ap,u),powr(R,2)),powr(V,3)))
assert not resR,resR
Dn=add(O,div(mul(mul(u,powr(V,3)),C1),mul(powr(T,3),R)))
Nn=add(E,mul(mul(Q0,powr(u,3)),R),mul(Q1,u),
       div(mul(mul(u,powr(V,2)),U2),mul(powr(T,2),R)),
       div(mul(mul(u,powr(V,4)),U3),mul(powr(T,4),powr(R,2))))
raw=div(mul(V,Nn),mul(mul(T,add(A,mul(mul(BC,powr(u,2)),R))),powr(Dn,2)))
assert at(raw,0)==V,at(raw,0)
# Actual canonical normalization of the right reference elliptic curve.
t=mul(ap,mul(S,T))
un=add(O,odd(mul(bp,t),9),scale(odd(mul(powr(bp,2),powr(t,2)),81),-4))
rn=add(scale(odd(t,3),-2),scale(odd(mul(bp,powr(t,2)),9),-1))
sn=scale(odd(powr(t,2),3),-1)
beff=add(bp,scale(odd(mul(powr(bp,2),t),9),-1),
         mul(add(scale(odd(powr(bp,3),81),5),scale(odd(O,3),-2)),powr(t,2)))
w=powr(V,3)
for _ in range(8):
 F=sub(mul(w,sub(sub(O,mul(beff,V)),w)),powr(V,3))
 D=sub(sub(O,mul(beff,V)),scale(w,2))
 w=sub(w,div(F,D))
h=add(div(V,un),mul(div(rn,powr(un,3)),w),mul(div(sn,powr(un,2)),powr(V,2)))
r1,r2=at(raw,1),at(raw,2);h1,h2=at(h,1),at(h,2)
p1=add(h1,r1)
p2=add(h2,mul(h1,dv(r1)),r2)
theta=add(O,scale(Z,2))
# Source elliptic functions in the ORIGINAL good mark V.
R0=at(R,0); w0=div(powr(V,3),R0)
Dq=sub(sub(O,mul(B,V)),scale(w0,2))
Hnum=add(scale(shv(R0,-1),9),scale(mul(powr(B,2),V),5),
         scale(mul(B,w0),6),scale(B,-6))
Delta=sub(powr(B,3),scale(O,27))
Hb=div(Hnum,Delta)
assert not small(add(p1,mul(theta,Dq))),small(add(p1,mul(theta,Dq)))
assert not at(beff,1),at(beff,1)
db2=at(beff,2)
# Old <- new parameter comparison uses -db2*H_b.
# Actual point translation: tau=-theta*s+tau2*s^2;
# its second coefficient is -tau^2(3q^2+bw).
rem=add(p2,mul(db2,Hb),scale(add(scale(powr(V,2),3),mul(B,w0)),-3))
tau2={t:c for t,c in rem.items() if t[2]==0}
positive=sub(rem,mul(tau2,Dq))
assert not small(positive),small(positive)
right_hodge=inv(powr(un,12))
assert right_hodge == O,right_hodge
out={
 'precision':{'modulus':8,'b_degree_max':BB,'normal_degree':2,'point_degree_max':5,
              'source_chart':'a=0 only; full moved target retained'},
 'effective_b_displacement_s2':db2,
 'raw_opposite_s1':small(r1),
 'raw_opposite_s2':small(r2),
 'physical_opposite_s1':small(p1),
 'physical_opposite_s2':small(p2),
 'point_translation_s2':tau2,
 'right_normalization_unit':un,
 'right_normalization_hodge_power_minus_12':right_hodge,
 'remaining_positive_s2':small(positive),
 'checks':{'input_coefficients_have_full_modulus_eight':True,
           'target_node_identity_through_point_degree_five':True,
           'physical_first_row_is_actual_translation':True,
           'effective_parameter_has_no_first_normal_term':True,
           'remaining_positive_germ_vanishes_through_point_degree_five':True,
           'right_hodge_factor_is_one_modulo_eight':True},
}
def serial(p):return [{'s':s,'b':b,'q':v,'zeta':z,'coefficient':c} for (s,b,v,z),c in sorted(p.items())]
out={k:(serial(v) if isinstance(v,dict) and v and all(isinstance(t,tuple) for t in v) else v) for k,v in out.items()}
Path('research/lin-pei-divisibility-3/work/binary-opposite-normal-jet.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))

