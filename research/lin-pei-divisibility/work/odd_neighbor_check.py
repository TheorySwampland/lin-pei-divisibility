"""Exact first-shell count for a specified equivariant 5-neighbor of Leech^3.

Run with uv run research/lin-pei-divisibility/work/odd_neighbor_check.py.
The short E8 enumeration is compiled into a temporary directory; all subsequent
coset and neighbor arithmetic uses Python integers.
"""

from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
import argparse
import random
from pathlib import Path
import subprocess
import tempfile


B2 = [
    [1, -1, -1, -1, -1, -1, -1, 1],
    [2, 2, 0, 0, 0, 0, 0, 0],
    [-2, 2, 0, 0, 0, 0, 0, 0],
    [0, -2, 2, 0, 0, 0, 0, 0],
    [0, 0, -2, 2, 0, 0, 0, 0],
    [0, 0, 0, -2, 2, 0, 0, 0],
    [0, 0, 0, 0, -2, 2, 0, 0],
    [0, 0, 0, 0, 0, -2, 2, 0],
]
G = [[sum(x * y for x, y in zip(a, b)) // 4 for b in B2] for a in B2]

# Freeze the reviewed sample originally selected with Random(1729), so its
# checkpoint does not depend on future changes to random.sample.
CHECKPOINT_DIRECTIONS = [
    (1, -1, -1, -1, 1, -1, 1, 1),
    (2, -2, 0, 0, 0, 0, 0, 0),
    (-2, 0, 0, 2, 0, 0, 0, 0),
    (0, 0, 0, -2, 0, 0, 2, 0),
    (2, 2, 0, 0, -2, -2, 0, 0),
    (2, -2, 2, 2, 0, 0, 0, 0),
    (-1, 1, 1, -1, 1, -1, 3, 1),
    (-2, 0, 0, 2, 0, 2, 2, 0),
    (-1, -3, 1, -1, 1, -1, -1, -3),
    (-1, 1, 1, 1, 1, -1, 3, 3),
    (1, -1, -3, 1, 1, 1, -1, -3),
    (0, -2, 0, 2, 2, -2, 2, 2),
]


def quadratic(x):
    bits = [(x >> i) & 1 for i in range(8)]
    return sum(bits[i] * G[i][j] * bits[j] for i in range(8) for j in range(8)) // 2 % 2


def pairing(x, y):
    return quadratic(x ^ y) ^ quadratic(x) ^ quadratic(y)


def span(basis):
    result = [0]
    for b in basis:
        result += [x ^ b for x in result]
    return result


def polarization():
    remaining = list(range(256))
    left, right = [], []
    for _ in range(4):
        a = next(x for x in remaining if x and not quadratic(x))
        b = next(x for x in remaining if not quadratic(x) and pairing(x, a))
        left.append(a)
        right.append(b)
        remaining = [x for x in remaining if not pairing(x, a) and not pairing(x, b)]
    a, b = span(left), span(right)
    assert len(set(a + b)) == 31
    assert all(not quadratic(x) for x in a + b)
    assert len({x ^ y for x in a for y in b}) == 256
    return a, b, left, right


CPP = r'''
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
int dual4[8][8] = {
 {0,1,-1,0,0,0,0,0}, {0,1,1,0,0,0,0,0},
 {0,1,1,2,0,0,0,0}, {0,1,1,2,2,0,0,0},
 {0,1,1,2,2,2,0,0}, {0,1,1,2,2,2,2,0},
 {0,1,1,2,2,2,2,2}, {4,5,7,10,8,6,4,2}
};
struct Spec {int norm, k, t, lift, d, uclass; array<int,8> u;};
vector<Spec> spec;
vector<uint64_t> tally;
array<int,8> x;
int label(const array<int,8>& v) {
 int out=0;
 for(int j=0;j<8;j++) {
  int z=0; for(int i=0;i<8;i++) z+=v[i]*dual4[i][j];
  assert(z%4==0); if((z/4)%2) out|=1<<j;
 }
 return out;
}
size_t idx(int s,int c,int e,int r) {return (((s*256+c)*301+e)*5+r);}
void record(int norm4,int sum) {
 if(sum%4) return;
 assert(norm4%8==0);
 int norm=norm4/4, c=label(x);
 for(int s=0;s<(int)spec.size();s++) {
  auto z=spec[s];
  int numerator=0; for(int i=0;i<8;i++) numerator+=x[i]*z.u[i];
  assert(numerator%4==0); int ip=numerator/4;
  int e=25*norm+10*z.d*ip+z.d*z.d*z.norm;
  if(e>300) continue;
  assert(e>=0);
  int r=((z.t*(ip-z.lift*z.norm))%5+5)%5;
  int cls=c^((z.lift%2)?z.uclass:0);
  tally[idx(s,cls,e,r)]++;
 }
}
void rec(int pos,int parity,int norm4,int sum) {
 if(pos==8) {record(norm4,sum);return;}
 for(int a=-8+parity;a<=8;a+=2) {
  if(norm4+a*a>80) continue;
  x[pos]=a; rec(pos+1,parity,norm4+a*a,sum+a);
 }
}
int main() {
 spec.push_back({0,0,0,0,0,0,{}});
 int directions; cin>>directions;
 for(int j=0;j<directions;j++) {
  array<int,8> u={}; int n=0;
  for(int i=0;i<8;i++) {cin>>u[i];n+=u[i]*u[i];}
  assert(n%4==0);n/=4;
  assert(n<=6);
  for(int k=0;k<=2;k++) for(int t=1;t<=2;t++) {
   int lift=(2*k*t+2)/5;
   int d=2*k*t-5*lift;
   assert(d>=-2 && d<=2);
   spec.push_back({n,k,t,lift,d,label(u),u});
  }
 }
 tally.resize(spec.size()*256*301*5);
 rec(0,0,0,0);rec(0,1,0,0);
 for(int s=0;s<(int)spec.size();s++) for(int c=0;c<256;c++)
 for(int e=0;e<=300;e++) for(int r=0;r<5;r++)
 if(tally[idx(s,c,e,r)]) cout<<s<<' '<<c<<' '<<e<<' '<<r<<' '<<tally[idx(s,c,e,r)]<<'\n';
}
'''


def multiply(a, b):
    out = defaultdict(int)
    for (ea, ra), va in a.items():
        for (eb, rb), vb in b.items():
            if ea + eb <= 300:
                out[ea + eb, (ra + rb) % 5] += va * vb
    return out


def small_vectors(norm):
    """All E8 vectors of norm 2, 4, or 6, in doubled coordinates."""
    result = set()
    patterns = {2: [(2, 2)], 4: [(4,), (2,) * 4], 6: [(4, 2, 2), (2,) * 6]}
    for pattern in patterns[norm]:
        for positions in combinations(range(8), len(pattern)):
            large_positions = positions[:1] if len(set(pattern)) == 1 else positions
            for large in large_positions:
                magnitudes = [pattern[0] if p == large else pattern[-1] for p in positions]
                for signs in product((-1, 1), repeat=len(pattern)):
                    v = [0] * 8
                    for pos, value, sign in zip(positions, magnitudes, signs):
                        v[pos] = value * sign
                    result.add(tuple(v))
    for large in combinations(range(8), (norm - 2) // 2):
        for signs in product((-1, 1), repeat=8):
            v = tuple(sign * (3 if i in large else 1) for i, sign in enumerate(signs))
            if sum(v) % 4 == 0:
                result.add(v)
    assert all(sum(x * x for x in v) == 4 * norm and sum(v) % 4 == 0 for v in result)
    assert len(result) == {2: 240, 4: 2160, 6: 6720}[norm], (norm, len(result))
    return sorted(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=int, default=0, help="number of directions per norm 2, 4, 6")
    parser.add_argument("--seed", type=int, default=1729)
    parser.add_argument("--complement", action="store_true", help="check Gaussian complement cosets for the default neighbor")
    args = parser.parse_args()
    assert not (args.samples and args.complement), "Complement check currently uses the default neighbor."
    if args.samples == 4 and args.seed == 1729:
        directions = CHECKPOINT_DIRECTIONS
    elif args.samples:
        rng = random.Random(args.seed)
        directions = [v for n in (2, 4, 6) for v in rng.sample(small_vectors(n), args.samples)]
    else:
        directions = [(2, -2, 0, 0, 0, 0, 0, 0), (4, 0, 0, 0, 0, 0, 0, 0)]
    norms = [sum(x * x for x in v) // 4 for v in directions]
    triples = [t for t in combinations_with_replacement(range(len(directions)), 3)
               if sum(norms[i] for i in t) == 10]
    a, b, abasis, bbasis = polarization()
    print("E8 polarization basis:", abasis, bbasis, flush=True)
    glue = [(x ^ z, y ^ z, x ^ y ^ z) for x in a for y in a for z in b]
    assert len(set(glue)) == 4096
    with tempfile.TemporaryDirectory(prefix="lin-pei-odd-neighbor-") as temp:
        temp = Path(temp)
        source, binary = temp / "theta.cpp", temp / "theta"
        source.write_text(CPP)
        subprocess.run(["c++", "-std=c++17", "-O3", str(source), "-o", str(binary)], check=True)
        input_text = str(len(directions)) + "\n" + "\n".join(" ".join(map(str, v)) for v in directions) + "\n"
        data = subprocess.check_output([str(binary)], input=input_text, text=True)
    theta = [[{} for _ in range(256)] for _ in range(1 + 6 * len(directions))]
    for line in data.splitlines():
        s, c, e, r, v = map(int, line.split())
        theta[s][c][e, r] = v
    print("E8 coset enumeration complete.", flush=True)
    local = {}
    for ni, norm in enumerate(norms):
        for k in range(3):
            index = 1 + ni * 6 + k * 2
            total = defaultdict(int)
            for c1, c2, c3 in glue:
                prod = multiply(multiply(theta[index][c1], theta[index + 1][c2]), theta[0][c3])
                for er, value in prod.items():
                    total[er] += value
            local[ni, k] = total
            if k == 0:
                shells = [sum(v for (e, r), v in total.items() if e == 100 * j) for j in range(4)]
                assert shells == [1, 0, 196560, 16773120], shells
                assert all(e % 100 == 0 for e, r in total)
            if not args.samples:
                print("Leech shifted series", norm, k, "entries", len(total), flush=True)
    if args.complement:
        decomp = {x ^ y: (x, y) for x in a for y in b}
        gaussian = {}
        for ni in range(len(directions)):
            for k in range(3):
                index = 1 + ni * 6 + k * 2
                for c in range(256):
                    ca, cb = decomp[c]
                    total = defaultdict(int)
                    for x in a:
                        prod = multiply(theta[index][x ^ cb], theta[index + 1][x ^ ca ^ cb])
                        for er, value in prod.items():
                            total[er] += value
                    gaussian[ni, k, c] = total
        labels = [(0, 0, 0)] + [tuple(c if j == i else 0 for j in range(3))
                                      for i in range(3) for c in range(1, 256)]
        witnesses = []
        for label in labels:
            total = defaultdict(int)
            for k in range(3):
                prod = multiply(multiply(gaussian[0, k, label[0]], gaussian[1, k, label[1]]), gaussian[1, k, label[2]])
                assert all(e % 50 == 0 for e, r in prod if r == 0)
                if label == (0, 7, 0):
                    print("Gaussian witness contribution", k,
                          {e: value for (e, r), value in sorted(prod.items()) if r == 0})
                for (e, r), value in prod.items():
                    if r == 0:
                        total[e] += (1 if k == 0 else 2) * value
            if label == (0, 0, 0):
                print("Gaussian complement theta (energy unit1/100):", dict(sorted(total.items())))
            for e, value in total.items():
                if e > 0 and value % 8 == 4:
                    witnesses.append((label, e, value))
        print("Gaussian coset coefficients equal4mod8:", len(witnesses))
        print("First Gaussian witnesses:", witnesses[:8])
        parity_witnesses = [w for w in witnesses if w[1] == 250 and sum(quadratic(c) for c in w[0]) % 2]
        print("Anisotropic norm-five Gaussian witnesses:", parity_witnesses[:8])
    residues = Counter()
    shell_values = Counter()
    for triple in triples:
        result = [0] * 4
        nonzero_coset = None
        for k in range(3):
            prod = multiply(multiply(local[triple[0], k], local[triple[1], k]), local[triple[2], k])
            assert all(e % 100 == 0 for e, r in prod if r == 0)
            shells = [prod.get((100 * j, 0), 0) for j in range(4)]
            if k == 1:
                nonzero_coset = shells
            if k == 2:
                assert shells == nonzero_coset, (triple, shells, nonzero_coset)
            if not args.samples:
                print("Neighbor coset", k, "shells", shells, flush=True)
            for j, value in enumerate(shells):
                result[j] += (1 if k == 0 else 2) * value
        assert result[0] == 1
        n1, n2, n3 = result[1:]
        constant = n3 - 672 * n2 + 108900 * n1 - 27302400
        assert constant % 24 == 0
        residues[constant % 48] += 1
        shell_values[tuple(result)] += 1
        if constant % 48 or not args.samples:
            print("Neighbor directions:", [directions[i] for i in triple])
            print("Neighbor theta through q^3:", result)
            print("P_L(0):", constant, "mod48:", constant % 48)
    print("Number of tested neighbors:", len(triples))
    print("Residue count modulo 48:", dict(residues))
    print("Distinct initial theta series:", len(shell_values))
    if args.samples:
        print("Directions:", directions)
        print("Theta-series counts:", dict(shell_values))


if __name__ == "__main__":
    main()
