"""Exact finite-field Virasoro maps for the critical-primary OPE tests.

Run with: uv run python research/lin-pei-divisibility-3/work/virasoro_mode_kernel.py
The large prime is used only to certify lower bounds for characteristic-zero
matrix ranks. No VOA reduction or integral-form claim is inferred from it.
"""

from functools import lru_cache
from itertools import product

P = 1000003
C = 72

def addto(out, key, value):
    value = (out.get(key, 0) + value) % P
    if value:
        out[key] = value
    elif key in out:
        del out[key]

@lru_cache(None)
def partitions(n, minimum=1, maximum=None):
    if n == 0:
        return ((),)
    if maximum is None or maximum > n:
        maximum = n
    out = []
    for a in range(maximum, minimum - 1, -1):
        for tail in partitions(n-a, minimum, a):
            out.append((a,) + tail)
    return tuple(out)

@lru_cache(None)
def lmode(hw, m, word):
    """PBW L_m on Vir_{C} of highest weight hw; hw=0 is vacuum."""
    if m == 0:
        return {word: (hw + sum(word)) % P}
    if m < 0:
        k = -m
        if not word:
            return {} if hw == 0 and k == 1 else {(k,): 1}
        a, tail = word[0], word[1:]
        if k >= a:
            return {(k,) + word: 1}
        out = {}
        for v, x in lmode(hw, -k, tail).items():
            for w, y in lmode(hw, -a, v).items():
                addto(out, w, x*y)
        for v, x in lmode(hw, -k-a, tail).items():
            addto(out, v, (a-k)*x)
        return out
    if not word:
        return {}
    a, tail = word[0], word[1:]
    out = {}
    for v, x in lmode(hw, m, tail).items():
        for w, y in lmode(hw, -a, v).items():
            addto(out, w, x*y)
    for v, x in lmode(hw, m-a, tail).items():
        addto(out, v, (m+a)*x)
    if m == a:
        addto(out, tail, (C*(m*m*m-m)//12))
    return out

@lru_cache(None)
def pmode(m, word):
    """Primary weight-two field from the vacuum module to L(C,2)."""
    if sum(word)-m-1 < 0:
        return {}
    if not word:
        if m >= 0:
            return {}
        k = -m-1
        fact = 1
        for j in range(2, k+1):
            fact = fact*j % P
        return {(1,)*k: pow(fact, -1, P)}
    a, tail = word[0], word[1:]
    out = {}
    for v, x in pmode(m, tail).items():
        for w, y in lmode(2, -a, v).items():
            addto(out, w, x*y)
    for v, x in pmode(m-a, tail).items():
        addto(out, v, (m+a-1)*x)
    return out

def rotate(v):
    return v[-1:] + v[:-1]

@lru_cache(None)
def orbit(v):
    out = [v]
    w = rotate(v)
    while w != v:
        out.append(w)
        w = rotate(w)
    rep = min(out)
    out = [rep]
    w = rotate(rep)
    while w != rep:
        out.append(w)
        w = rotate(w)
    return tuple(out)

@lru_cache(None)
def tensor_states(n, slots=4):
    if slots == 0:
        return ((),) if n == 0 else ()
    return tuple((a,) + tail
                 for r in range(n+1)
                 for a in partitions(r, 2)
                 for tail in tensor_states(n-r, slots-1))

@lru_cache(None)
def electric_basis(n):
    reps = set()
    for v in tensor_states(n):
        o = orbit(v)
        if len(o) % 2 == 0:
            reps.add(o[0])
    return tuple(sorted(reps))

def electric_coordinate(v):
    o = orbit(v)
    if len(o) % 2:
        return None
    j = o.index(v)
    return o[0], ((-1)**j)*pow(len(o), -1, P) % P

def positive_matrix(n, m):
    source = electric_basis(n)
    target = electric_basis(n-m)
    row_index = {v:i for i,v in enumerate(target)}
    rows = [[0]*len(source) for _ in target]
    for col, rep in enumerate(source):
        for j, v in enumerate(orbit(rep)):
            sign = (-1)**j
            for slot in range(4):
                for word, coef in lmode(0, m, v[slot]).items():
                    w = v[:slot] + (word,) + v[slot+1:]
                    crd = electric_coordinate(w)
                    if crd is not None:
                        key, scale = crd
                        row = row_index[key]
                        rows[row][col] = (rows[row][col] + sign*coef*scale) % P
    return rows

def neutral_primary_matrix(n):
    """Projection of o(C_13+C_24) to P2 modules on sheets 1,3."""
    source = electric_basis(n)
    target = tuple((a,b) for r in range(n-3)
                   for a in partitions(r,1)
                   for b in partitions(n-4-r,1))
    row_index = {v:i for i,v in enumerate(target)}
    rows = [[0]*len(source) for _ in target]
    for col, rep in enumerate(source):
        for j,v in enumerate(orbit(rep)):
            if v[1] or v[3]:
                continue
            sign = (-1)**j
            a,b = v[0],v[2]
            for m in range(3-sum(b), sum(a)):
                for av,ac in pmode(m,a).items():
                    for bv,bc in pmode(2-m,b).items():
                        row = row_index[(av,bv)]
                        rows[row][col] = (rows[row][col] + sign*ac*bc) % P
    return rows

def rank_mod(rows):
    a = [row[:] for row in rows]
    if not a:
        return 0
    columns = len(a[0])
    rank = 0
    for col in range(columns):
        pivot = next((j for j in range(rank,len(a)) if a[j][col] % P), None)
        if pivot is None:
            continue
        a[rank],a[pivot] = a[pivot],a[rank]
        inv = pow(a[rank][col],-1,P)
        a[rank][col:] = [x*inv % P for x in a[rank][col:]]
        prow = a[rank]
        for j in range(rank+1,len(a)):
            scale = a[j][col]
            if scale:
                a[j][col:] = [(x-scale*y) % P for x,y in zip(a[j][col:],prow[col:])]
        rank += 1
        if rank == len(a):
            break
    return rank

def weight_four_primary_check():
    """Compare the primary-field recursion with an explicit Ward calculation."""
    empty = ((),(),(),())
    e0 = {}
    for i in range(4):
        v = list(empty)
        v[i] = (2,)
        e0[tuple(v)] = (-1)**i

    def diagonal(m, vector):
        out = {}
        for v, coefficient in vector.items():
            for slot in range(4):
                for word, value in lmode(0,m,v[slot]).items():
                    state = v[:slot]+(word,)+v[slot+1:]
                    addto(out,state,coefficient*value)
        return out

    vector = {((2,),(),(2,),()):1, ((),(2,),(),(2,)):-1}
    alpha = 5*C*pow(4*(5*C+11),-1,P) % P
    for state, coefficient in diagonal(-2,e0).items():
        addto(vector,state,-alpha*coefficient)
    for state, coefficient in diagonal(-1,diagonal(-1,e0)).items():
        addto(vector,state,3*alpha*pow(10,-1,P)*coefficient)
    basis = electric_basis(4)
    index = {v:i for i,v in enumerate(basis)}
    column = [0]*len(basis)
    for state, coefficient in vector.items():
        rep, scale = electric_coordinate(state)
        column[index[rep]] = (column[index[rep]]+coefficient*scale) % P
    computed = sum(a*b for a,b in zip(neutral_primary_matrix(4)[0],column)) % P
    expected = (44-C)*pow(5*C+11,-1,P) % P
    return {'formula':'(44-c)/(5c+11)', 'computed_mod_prime':computed,
            'expected_mod_prime':expected, 'passed':computed == expected}

if __name__ == '__main__':
    import json
    n = 12
    lower = positive_matrix(n,1) + positive_matrix(n,2)
    neutral = neutral_primary_matrix(n)
    r0 = rank_mod(lower)
    r1 = rank_mod(lower+neutral)
    print(json.dumps({'prime':P,'seed_central_charge':C,
        'critical_grade':n,'electric_dimension':len(electric_basis(n)),
        'positive_mode_rank':r0,'primary_dimension':len(electric_basis(n))-r0,
        'stacked_rank':r1,'neutral_rank_on_primary_lower_bound':r1-r0,
        'neutral_target_dimension':len(neutral),
        'weight_four_coefficient_check':weight_four_primary_check(),
        'scope':'Exact finite-field lower bound for a universal characteristic-zero Virasoro mode map; no reduction of an actual VOA is asserted.',
        'command':'uv run python research/lin-pei-divisibility-3/work/virasoro_mode_kernel.py'},
        sort_keys=True,indent=2))
