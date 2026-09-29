"""Exact prime-13 eigenline neighbors of the reviewed Leech-cube seed.

Run with uv run research/lin-pei-divisibility/work/split_neighbor_check.py.
Use --sample for the explicit 18-neighbor list. No old source is modified.
"""

import argparse
from collections import Counter, defaultdict
import importlib.util
from itertools import combinations_with_replacement
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
BASE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("reviewed_neighbor", BASE / "odd_neighbor_check.py")
reviewed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reviewed)

# Doubled E8 coordinates: three directions of norm six, three of norm ten.
SAMPLE = [
    (4, 2, 2, 0, 0, 0, 0, 0),
    (2, 2, 2, 2, 2, 2, 0, 0),
    (3, 3, 1, 1, 1, 1, 1, 1),
    (6, 2, 0, 0, 0, 0, 0, 0),
    (4, 4, 2, 2, 0, 0, 0, 0),
    (5, 3, 1, 1, 1, 1, 1, -1),
]

CPP = r'''
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;
constexpr int P=13, UNIT=676, CUTOFF=2028, NORM4=96;
int dual4[8][8] = {
 {0,1,-1,0,0,0,0,0}, {0,1,1,0,0,0,0,0},
 {0,1,1,2,0,0,0,0}, {0,1,1,2,2,0,0,0},
 {0,1,1,2,2,2,0,0}, {0,1,1,2,2,2,2,0},
 {0,1,1,2,2,2,2,2}, {4,5,7,10,8,6,4,2}
};
struct Spec {int norm,k,t,lift,d,uclass;array<int,8> u;};
vector<Spec> specs;
vector<unordered_map<int,uint64_t>> tally;
array<int,8> x;
int label(const array<int,8>& v) {
 int out=0;
 for(int j=0;j<8;j++) {
  int z=0;for(int i=0;i<8;i++)z+=v[i]*dual4[i][j];
  assert(z%4==0);if((z/4)%2)out|=1<<j;
 }
 return out;
}
void record(int norm4,int sum) {
 if(sum%4)return;
 assert(norm4%8==0);
 int norm=norm4/4,c=label(x);
 for(int s=0;s<(int)specs.size();s++) {
  const auto& z=specs[s];
  int num=0;for(int i=0;i<8;i++)num+=x[i]*z.u[i];
  assert(num%4==0);int ip=num/4;
  int e=P*P*norm+2*P*z.d*ip+z.d*z.d*z.norm;
  if(e>CUTOFF)continue;
  assert(e>=0);
  int r=((z.t*(ip-z.lift*z.norm))%P+P)%P;
  int cls=c^((z.lift%2)?z.uclass:0);
  int key=(cls*(CUTOFF+1)+e)*P+r;
  tally[s][key]++;
 }
}
void rec(int pos,int parity,int norm4,int sum) {
 if(pos==8){record(norm4,sum);return;}
 for(int v=-10+parity;v<=10;v+=2) {
  if(norm4+v*v>NORM4)continue;
  x[pos]=v;rec(pos+1,parity,norm4+v*v,sum+v);
 }
}
int main() {
 specs.push_back({0,0,0,0,0,0,{}});
 int directions;cin>>directions;
 for(int j=0;j<directions;j++) {
  array<int,8> u={};int n=0;
  for(int i=0;i<8;i++){cin>>u[i];n+=u[i]*u[i];}
  assert(n%4==0);n/=4;assert(n==6||n==10);
  for(int k=0;k<=6;k++)for(int t:{1,5}) {
   int lift=(2*k*t+6)/13,d=2*k*t-13*lift;
   assert(d>=-6&&d<=6);
   specs.push_back({n,k,t,lift,d,label(u),u});
  }
 }
 tally.resize(specs.size());rec(0,0,0,0);rec(0,1,0,0);
 for(int s=0;s<(int)specs.size();s++)for(auto kv:tally[s]) {
  int key=kv.first,r=key%P;key/=P;
  int e=key%(CUTOFF+1),c=key/(CUTOFF+1);
  cout<<s<<' '<<c<<' '<<e<<' '<<r<<' '<<kv.second<<'\n';
 }
}
'''


def multiply(a, b):
    out = defaultdict(int)
    for (ea, ra), va in a.items():
        for (eb, rb), vb in b.items():
            if ea + eb <= 2028:
                out[ea + eb, (ra + rb) % 13] += va * vb
    return out


def multiply_marked(a, b):
    out = defaultdict(int)
    for (ea, ra, na), va in a.items():
        for (eb, rb, nb), vb in b.items():
            if ea + eb <= 2028:
                out[ea + eb, (ra + rb) % 13, na + nb] += va * vb
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", action="store_true")
    parser.add_argument("--split", action="store_true", help="split the norm-six shell by the minus-one component norm")
    parser.add_argument("--coset", action="store_true", help="check the 360 Gaussian norm-five cosets paired with minus-one roots")
    args = parser.parse_args()
    assert not (args.sample and args.coset), "The coset diagnostic currently uses the default neighbor."
    directions = SAMPLE if args.sample else [SAMPLE[0], SAMPLE[3]]
    norms = [sum(x * x for x in u) // 4 for u in directions]
    assert all(sum(u) % 4 == 0 and len({x % 2 for x in u}) == 1 for u in directions)
    triples = [t for t in combinations_with_replacement(range(len(directions)), 3)
               if sum(norms[i] for i in t) == 26]
    a, b, abasis, bbasis = reviewed.polarization()
    glue = [(x ^ z, y ^ z, x ^ y ^ z) for x in a for y in a for z in b]
    assert len(set(glue)) == 4096
    print("Polarization basis:", abasis, bbasis, flush=True)
    with tempfile.TemporaryDirectory(prefix="lin-pei-prime13-") as temp:
        temp = Path(temp)
        source, binary = temp / "theta.cpp", temp / "theta"
        source.write_text(CPP)
        subprocess.run(["c++", "-std=c++17", "-O3", str(source), "-o", str(binary)], check=True)
        inp = str(len(directions)) + "\n" + "\n".join(" ".join(map(str, u)) for u in directions) + "\n"
        data = subprocess.check_output([str(binary)], input=inp, text=True)
    theta = [[{} for _ in range(256)] for _ in range(1 + 14 * len(directions))]
    for row in data.splitlines():
        s, c, e, r, value = map(int, row.split())
        theta[s][c][e, r] = value
    print("E8 enumeration complete through norm24.", flush=True)
    local, local_marked = {}, {}
    for ni in range(len(directions)):
        for k in range(7):
            index = 1 + ni * 14 + 2 * k
            total = defaultdict(int)
            marked = defaultdict(int)
            for c1, c2, c3 in glue:
                pair = multiply(theta[index][c1], theta[index + 1][c2])
                prod = multiply(pair, theta[0][c3])
                for er, value in prod.items():
                    total[er] += value
                if args.split:
                    for (ep, rp), vp in pair.items():
                        for (en, rn), vn in theta[0][c3].items():
                            assert rn == 0 and en % 338 == 0
                            if ep + en <= 2028:
                                marked[ep + en, rp, en // 338] += vp * vn
            local[ni, k] = total
            if args.split:
                collapsed = defaultdict(int)
                for (e, r, n), value in marked.items():
                    collapsed[e, r] += value
                assert collapsed == total
                local_marked[ni, k] = marked
            if k == 0:
                shells = [sum(value for (e, r), value in total.items() if e == 676 * j) for j in range(4)]
                assert shells == [1, 0, 196560, 16773120], shells
                assert all(e % 676 == 0 for e, r in total)
        print("Local direction complete:", ni, "norm", norms[ni], flush=True)
    if args.coset:
        anisotropic = [c for c in range(256) if reviewed.quadratic(c)]
        assert len(anisotropic) == 120
        decomp = {x ^ y: (x, y) for x in a for y in b}
        gaussian = {}
        for ni in range(len(directions)):
            for k in range(7):
                index = 1 + ni * 14 + 2 * k
                for c in [0] + anisotropic:
                    ca, cb = decomp[c]
                    total = defaultdict(int)
                    for x in a:
                        prod = multiply(theta[index][x ^ cb], theta[index + 1][x ^ ca ^ cb])
                        for er, value in prod.items():
                            total[er] += value
                    gaussian[ni, k, c] = total
        coset_residues, witnesses, total_norm_five = Counter(), [], 0
        for block in range(3):
            for c in anisotropic:
                label = tuple(c if j == block else 0 for j in range(3))
                count = 0
                for k in range(7):
                    prod = multiply(multiply(gaussian[0, k, label[0]], gaussian[1, k, label[1]]), gaussian[1, k, label[2]])
                    count += (1 if k == 0 else 2) * prod.get((1690, 0), 0)
                assert count % 4 == 0
                coset_residues[count % 8] += 1
                total_norm_five += count
                if count % 8:
                    witnesses.append((label, count))
        print("360 anisotropic norm-five cosets: residues modulo8", dict(coset_residues))
        print("Sum of their norm-five counts:", total_norm_five)
        print("First norm-five parity witnesses:", witnesses[:8])
    residues, initial_series, split_series = Counter(), Counter(), Counter()
    for triple in triples:
        cosets = []
        for k in range(7):
            prod = multiply(multiply(local[triple[0], k], local[triple[1], k]), local[triple[2], k])
            assert all(e % 676 == 0 for e, r in prod if r == 0)
            cosets.append([prod.get((676 * j, 0), 0) for j in range(4)])
        assert cosets[1] == cosets[5]
        assert cosets[2] == cosets[3]
        assert cosets[4] == cosets[6]
        result = tuple(cosets[0][j] + 2 * sum(c[j] for c in cosets[1:]) for j in range(4))
        n0, n1, n2, n3 = result
        assert n0 == 1
        constant = n3 - 672 * n2 + 108900 * n1 - 27302400
        assert constant % 24 == 0
        residues[constant % 48] += 1
        initial_series[result] += 1
        if args.split:
            split = [0] * 7
            for k in range(7):
                marked = multiply_marked(multiply_marked(local_marked[triple[0], k], local_marked[triple[1], k]), local_marked[triple[2], k])
                for n in range(7):
                    split[n] += (1 if k == 0 else 2) * marked.get((2028, 0, n), 0)
            assert sum(split) == n3 and split[6] == 0
            assert all(value % 8 == 0 for value in split)
            split_series[tuple(split)] += 1
        if not args.sample or constant % 48:
            print("Directions:", [directions[i] for i in triple])
            print("Neighbor coset shells:", cosets)
            print("Theta:", result, "P(0):", constant, "mod48:", constant % 48)
    print("Tested neighbor presentations:", len(triples))
    print("Residue count:", dict(residues))
    print("Initial theta-series count:", dict(initial_series))
    if args.split:
        print("Norm-six count by minus-one norm0..6:", dict(split_series))
        for split in split_series:
            print("Divided-by-eight parity:", [value // 8 % 2 for value in split])


if __name__ == "__main__":
    main()
