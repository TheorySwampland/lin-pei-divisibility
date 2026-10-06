"""Exact c72 framed graph-code example with weight-two dimension 285.

Run from repository root with:
    uv run python research/lin-pei-divisibility/msg/framed-projective-family-check-2026-10-06.py

The actual realization input is work/framed-clifford-phase.md.
This diagnostic does not determine the critical grade-three dimension.
"""

from collections import Counter
from itertools import combinations
import json
import random
from pathlib import Path
import sys
sys.path.insert(0, 'research/lin-pei-divisibility/work')
from framed_clifford_phase_check import epsilon_exponent, fusion_correction
from code_triangle_sector_counterexample_check import rank

SEED = 20261006
pairs = list(combinations(range(7), 2))
base_columns = [1 | sum(((x >> i) & 1) << (1+i) for i in range(7)) | sum((((x >> i) & 1) & ((x >> j) & 1)) << (8+k) for k,(i,j) in enumerate(pairs)) for x in range(128)]
rng = random.Random(SEED)
while True:
    offset = rng.getrandbits(28) * 2 + 1
    directions = [rng.getrandbits(28) * 2 for _ in range(4)]
    if rank(directions) < 4:
        continue
    extra_columns = []
    for mask in range(16):
        column = offset
        for i,direction in enumerate(directions):
            if mask >> i & 1:
                column ^= direction
        extra_columns.append(column)
    if len(set(base_columns + extra_columns)) == 144:
        break
columns = base_columns + extra_columns
basis = [sum(((column >> j) & 1) << k for k,column in enumerate(columns)) for j in range(29)]
assert basis[0] == (1 << 144) - 1
assert rank(basis) == 29
assert all(row.bit_count() % 8 == 0 for row in basis)
assert all((a & b).bit_count() % 4 == 0 for a,b in combinations(basis,2))
assert all((a & b & c).bit_count() % 2 == 0 for a,b,c in combinations(basis,3))

# Three unordered pairs partition every four distinct columns summing to zero.
pair_counts = Counter(a ^ b for a,b in combinations(columns,2))
collision_pairs = sum(count*(count-1)//2 for count in pair_counts.values())
assert collision_pairs % 3 == 0
ordinary_four = collision_pairs // 3

# All affine codimension-two minimum words of RM(2,7).
minimum = {}
for u in range(1,128):
    for v in range(u+1,128):
        if v >= (u ^ v):
            continue
        for a in range(2):
            for b in range(2):
                linear = ((a*v) ^ (b*u) ^ (u & v))
                mask = (a*b) | (linear << 1)
                for k,(i,j) in enumerate(pairs):
                    coefficient = (((u>>i)&1)*((v>>j)&1)) ^ (((u>>j)&1)*((v>>i)&1))
                    mask |= coefficient << (8+k)
                word = 0
                for j,row in enumerate(basis):
                    if mask >> j & 1:
                        word ^= row
                actual_base = sum(((((u & x).bit_count()&1)^a) & (((v & x).bit_count()&1)^b)) << x for x in range(128))
                assert word & ((1<<128)-1) == actual_base
                assert actual_base.bit_count() == 32
                assert mask not in minimum
                minimum[mask] = word
assert len(minimum) == 10668
retained = [(mask,word) for mask,word in minimum.items() if word.bit_count() == 32]
print('construction', SEED, hex(offset), [hex(v) for v in directions], flush=True)
print('minimum', len(minimum), 'retained', len(retained), 'ordinary_four', ordinary_four, flush=True)

# Vector-valued linear, quadratic and cubic coefficients of t_beta(d_j).
linear = []
for i,beta in enumerate(basis):
    linear.append(sum((((beta.bit_count()//8)&1) if i==j else (((beta & delta).bit_count()//4)&1) if j<i else 0) << j for j,delta in enumerate(basis)))
quadratic = {(i,k):sum(fusion_correction(basis[i],basis[k],word)<<j for j,word in enumerate(basis)) for i,k in combinations(range(29),2)}
cubic = {(i,k,l):sum(((basis[i]&basis[k]&basis[l]&word).bit_count()&1)<<j for j,word in enumerate(basis)) for i,k,l in combinations(range(29),3)}

def section_linear(mask):
    chosen = [i for i in range(29) if mask>>i&1]
    value=0
    for i in chosen: value ^= linear[i]
    for pair in combinations(chosen,2): value ^= quadratic[pair]
    for triple in combinations(chosen,3): value ^= cubic[triple]
    # Independent fusion accumulation checks every basis evaluation.
    direct=0
    previous=0
    for i in chosen:
        direct ^= linear[i] ^ sum(fusion_correction(previous,basis[i],word)<<j for j,word in enumerate(basis))
        previous ^= basis[i]
    assert value == direct
    return value

def kernel(beta):
    pivots={}
    null=[]
    for i,word in enumerate(basis):
        row=word & beta
        mask=1<<i
        while row:
            pivot=row.bit_length()-1
            if pivot in pivots:
                other,other_mask=pivots[pivot]
                row ^= other
                mask ^= other_mask
            else:
                pivots[pivot]=(row,mask)
                break
        if not row:
            null.append(mask)
    assert len(pivots)==16 and len(null)==13
    return null

def row_value(beta,linear_value,u):
    value=(linear_value & u).bit_count()&1
    previous=0
    for i in range(29):
        if u>>i&1:
            part=beta & basis[i]
            value ^= epsilon_exponent(previous,part)
            previous ^= part
    assert previous==0
    return value

vacuum=[]
row_ranks=Counter()
for mask,beta in retained:
    linear_value=section_linear(mask)
    values=[row_value(beta,linear_value,u) for u in kernel(beta)]
    row_ranks[any(values)] += 1
    if not any(values): vacuum.append(mask)
result={'seed':SEED,'offset':hex(offset),'directions':[hex(x) for x in directions],'base_length':128,'length':144,'dimension':29,'minimum_count':len(minimum),'weight32_sector_count':len(retained),'ordinary_weight4_count':ordinary_four,'outside_vacuum_count':len(vacuum),'outside_vacuum_masks':[hex(x) for x in vacuum],'dim_V1':0,'dim_V2':144+ordinary_four+len(vacuum),'dim_V2_parity':(ordinary_four+len(vacuum))%2}
print(json.dumps(result,indent=2))

from framed_clifford_phase_check import twist_equation
twist_dimension = 1 + 29*28//2
sector_equations=[]
for mask,beta in retained:
    linear_value=section_linear(mask)
    sector_equations.append((mask,[(twist_equation(mask,u,29),row_value(beta,linear_value,u)) for u in kernel(beta)]))
chosen_beta,constraints=sector_equations[0]
pivots={}
for equation,rhs in constraints:
    while equation:
        high=equation.bit_length()-1
        if high in pivots:
            other,other_rhs=pivots[high]
            equation ^= other
            rhs ^= other_rhs
        else:
            pivots[high]=(equation,rhs)
            break
    if not equation: assert rhs==0
print('twist constraint rank',len(pivots),'chosen beta',hex(chosen_beta),flush=True)
for attempt in range(100):
    solution=rng.getrandbits(twist_dimension)
    for pivot,(equation,rhs) in sorted(pivots.items()):
        actual=(equation&solution).bit_count()&1
        solution ^= (actual^rhs)<<pivot
    assert all(((equation&solution).bit_count()&1)==rhs for equation,rhs in constraints)
    twisted_vacuum=[mask for mask,equations in sector_equations if all(((equation&solution).bit_count()&1)==rhs for equation,rhs in equations)]
    if len(twisted_vacuum)%2:
        break
else: raise AssertionError('no odd twist found')
result['twist_dimension']=twist_dimension
result['twist_constraint_rank']=len(pivots)
result['twist_attempt']=attempt
result['twist_solution']=hex(solution)
result['twisted_outside_vacuum_count']=len(twisted_vacuum)
result['twisted_outside_vacuum_masks']=[hex(x) for x in twisted_vacuum]
result['twisted_dim_V2']=144+ordinary_four+len(twisted_vacuum)
print(json.dumps(result,indent=2))

# Independent low-weight code count, without pair-collision division.
column_index={word:i for i,word in enumerate(columns)}
four_direct=0
for i,j,k in combinations(range(144),3):
    l=column_index.get(columns[i]^columns[j]^columns[k],-1)
    four_direct += l>k
assert four_direct==ordinary_four

# Replay t_beta(u) directly by multiplying the selected singular generators,
# rather than by first evaluating t_beta on the code basis.
def direct_generator_row(i,u):
    value=(linear[i]&u).bit_count()&1
    previous=0
    for j in range(29):
        if u>>j&1:
            part=basis[i]&basis[j]
            value ^= epsilon_exponent(previous,part)
            previous ^= part
    return value

def direct_section_row(beta_mask,u):
    actual_u=0
    for j in range(29):
        if u>>j&1: actual_u ^= basis[j]
    previous=0
    value=0
    for i in range(29):
        if beta_mask>>i&1:
            value ^= direct_generator_row(i,u) ^ fusion_correction(previous,basis[i],actual_u)
            previous ^= basis[i]
    return value

matrix=[0]*29
matrix[0]=solution&1
position=1
for i,j in combinations(range(29),2):
    bit=(solution>>position)&1
    matrix[i] |= bit<<j
    matrix[j] |= bit<<i
    if i==0: matrix[j] |= bit<<j
    position+=1
assert position==407
for i in range(29):
    assert ((matrix[i]>>i)&1)==(matrix[i]&1)
    for j in range(29): assert ((matrix[i]>>j)&1)==((matrix[j]>>i)&1)

def direct_bilinear(x,y):
    row=0
    for i in range(29):
        if x>>i&1:row ^= matrix[i]
    return (row&y).bit_count()&1

independent_vacuum=[]
for beta_mask,beta in retained:
    values=[]
    linear_value=section_linear(beta_mask)
    for u in kernel(beta):
        direct=direct_section_row(beta_mask,u)
        assert direct==row_value(beta,linear_value,u)
        twist=direct_bilinear(beta_mask,u)
        assert twist==((twist_equation(beta_mask,u,29)&solution).bit_count()&1)
        values.append(direct^twist)
    assert direct_section_row(beta_mask,beta_mask^1)==0
    if not any(values):independent_vacuum.append(beta_mask)
assert independent_vacuum==twisted_vacuum
print('PASS: independent triple-sum weight-four count, direct Clifford generator multiplication and direct symmetric bilinear matrix replay.')
with Path(__file__).with_suffix('.json').open('w') as f:
    json.dump(result,f,indent=2)
    f.write('\n')
