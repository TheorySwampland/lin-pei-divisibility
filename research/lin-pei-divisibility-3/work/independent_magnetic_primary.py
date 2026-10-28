"""Finite exact Virasoro certificate for the independent magnetic primary.

All arithmetic is modulo the stated prime.  The source is the universal
electric stress space at grade twelve, not a list of candidate VOAs.  The
cover map includes the complete Delta_2 coordinate action and the full
skew-creation translation.  See independent-magnetic-primary.md for the
characteristic-zero rank inference and the retained invariant forms.
"""

from functools import lru_cache
from math import comb, factorial
from pathlib import Path
import json
import virasoro_mode_kernel as K

P=K.P
C=K.C
N=12
LEVEL=6

def plus(out,word,value):
    K.addto(out,word,value)

def vector_lmode(mode,vec):
    out={}
    for word,co in vec.items():
        for v,cf in K.lmode(0,mode,word).items():
            plus(out,v,co*cf)
    return out

def coordinate_coefficients(max_weight):
    # log of substitution x -> x+x^2/2, applied to x.
    size=max_weight+2
    vec=[0]*size;vec[1]=1
    log=[0]*size
    inv2=pow(2,-1,P)
    for m in range(1,max_weight+1):
        nxt=[0]*size
        for k in range(1,size):
            if not vec[k]:continue
            for r in range(1,min(k,size-1-k)+1):
                nxt[k+r]=(nxt[k+r]+vec[k]*comb(k,r)*pow(inv2,r,P))%P
        vec=nxt
        fac=((-1)**(m+1))*pow(m,-1,P)
        for k in range(size):log[k]=(log[k]+fac*vec[k])%P
    return [0]+[(-log[j+1])%P for j in range(1,max_weight+1)]

AJ=coordinate_coefficients(N)
assert AJ[1]==-pow(2,-1,P)%P and AJ[2]==pow(4,-1,P)

@lru_cache(None)
def delta(word):
    power={word:pow(pow(2,sum(word),P),-1,P)}
    out=power.copy()
    for m in range(1,sum(word)+1):
        nxt={}
        for v,cf in power.items():
            for j in range(1,sum(v)+1):
                if AJ[j]:
                    for z,cz in K.lmode(0,j,v).items():
                        plus(nxt,z,cf*AJ[j]*cz*pow(m,-1,P))
        power=nxt
        for v,cf in power.items():plus(out,v,cf)
        if not power:break
    return out

def gbinom(a,b):
    if b<0:return 0
    value=1
    for j in range(b):value=value*(a-j)//(j+1)
    return value

@lru_cache(None)
def field_mode(a,m,b):
    target=sum(a)+sum(b)-m-1
    if target<0:return {}
    if not a:return {b:1} if m==-1 else {}
    r,u=a[0],a[1:]
    out={}
    for k in range(-target,-1):
        coef=((-1)**(r-2))*gbinom(k+r-1,r-2)
        if not coef:continue
        for v,cv in field_mode(u,m-k-r,b).items():
            for z,cz in K.lmode(0,k,v).items():plus(out,z,coef*cv*cz)
    for k in range(-1,sum(b)+1):
        coef=((-1)**(r-2))*gbinom(k+r-1,r-2)
        if not coef:continue
        for v,cv in K.lmode(0,k,b).items():
            for z,cz in field_mode(u,m-k-r,v).items():plus(out,z,coef*cv*cz)
    return out

@lru_cache(None)
def cover_pair(a,b):
    inner={}
    for x,cx in delta(a).items():
        for y,cy in delta(b).items():
            coef=cx*cy*((-1)**sum(y))%P
            for j in range(LEVEL+1):
                scale=coef*pow(2,j-sum(x)-sum(y),P)%P
                for v,cv in field_mode(x,sum(x)+sum(y)-j-1,y).items():
                    plus(inner,v,scale*cv)
    out={}
    for word,co in inner.items():
        vec={word:co}
        for k in range(LEVEL-sum(word)+1):
            for v,cv in vec.items():plus(out,v,cv)
            if k<LEVEL-sum(word):
                vec=vector_lmode(-1,vec)
                inv=-pow(k+1,-1,P)
                vec={v:cv*inv%P for v,cv in vec.items()}
    return out

@lru_cache(None)
def twisted_translation(pair,k):
    if k==0:return {pair:1}
    out={}
    for p,cp in twisted_translation(pair,k-1).items():
        for slot in range(2):
            for w,cw in K.lmode(0,-2,p[slot]).items():
                q=p[:slot]+(w,)+p[slot+1:]
                plus(out,q,cp*cw*pow(2,-1,P))
    return out

@lru_cache(None)
def b_map(v):
    out={}
    left=cover_pair(v[0],v[2]);right=cover_pair(v[1],v[3])
    for a,ca in left.items():
        for b,cb in right.items():
            grade=sum(a)+sum(b)
            if grade>LEVEL or grade%2:continue
            k=(LEVEL-grade)//2
            fac=((-1)**(3-k))*pow(factorial(k),-1,P)
            for w,cw in twisted_translation((a,b),k).items():plus(out,w,ca*cb*fac*cw)
    return out

def tensor_translate(vec):
    out={}
    for v,cv in vec.items():
        for slot in range(4):
            for w,cw in K.lmode(0,-1,v[slot]).items():
                plus(out,v[:slot]+(w,)+v[slot+1:],cv*cw)
    return out

def check_descendant():
    vec={((2,),(),(),()):1,((),(),(2,),()):1,
         ((),(2,),(),()):-1,((),(),(),(2,)):-1}
    for _ in range(10):vec=tensor_translate(vec)
    image={}
    for v,cv in vec.items():
        for w,cw in b_map(v).items():plus(image,w,cv*cw)
    rho={((2,),()):pow(2,-1,P),((),(2,)):-pow(2,-1,P)}
    expected={}
    for v,cv in rho.items():
        for w,cw in twisted_translation(v,2).items():
            plus(expected,w,-factorial(10)//factorial(2)*cv*cw)
    assert image==expected, (image,expected)

if __name__=='__main__':
    assert field_mode((2,),3,(2,))=={():C//2}
    assert delta((2,)).get(())==C*pow(32,-1,P)%P
    print('building and checking descendant',flush=True)
    check_descendant()
    print('descendant passed',flush=True)
    source=K.electric_basis(12)
    target=tuple((a,b) for r in range(7) for a in K.partitions(r,2) for b in K.partitions(6-r,2))
    idx={v:i for i,v in enumerate(target)}
    jb=[[0]*len(source) for _ in target]
    jp=[[0]*len(source) for _ in target]
    for col,rep in enumerate(source):
        for j,v in enumerate(K.orbit(rep)):
            di=sum(v[0])+sum(v[2])-sum(v[1])-sum(v[3])
            for w,cw in b_map(v).items():
                row=idx[w]
                do=(sum(w[0])-sum(w[1]))//2
                coef=((-1)**j)*cw
                jb[row][col]=(jb[row][col]+coef)%P
                jp[row][col]=(jp[row][col]+coef*(do-di)**2)%P
        if col%50==0:print('column',col,flush=True)
    lower=K.positive_matrix(12,1)+K.positive_matrix(12,2)
    r0=K.rank_mod(lower);r1=K.rank_mod(lower+jb);r2=K.rank_mod(lower+jb+jp)
    result={'prime':P,'seed_central_charge':C,'source_dimension':len(source),
            'positive_rank':r0,'primary_dimension':len(source)-r0,
            'with_b_rank':r1,'with_b_and_independent_primary_rank':r2,
            'b_rank_on_primary_mod_prime':r1-r0,'new_primary_gain_mod_prime':r2-r1,
            'target_dimension_unprojected':len(target),
            'descendant_identity_passed':True,
            'coordinate_a_j':AJ[1:]}
    result['combined_rank_on_primary_lower_bound']=r2-r0
    result['new_action_on_old_kernel_lower_bound']=r2-r0-7
    result['diagonal_commutator_rank_on_old_kernel_lower_bound']=r2-r0-7
    print(json.dumps(result,sort_keys=True),flush=True)
    with Path(__file__).with_suffix('.json').open('w') as out:
        json.dump(result,out,indent=2)
        out.write('\n')
