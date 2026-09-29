# Nonbinary seed audit

## Result

Among the code and polarization examples inspected in this bounded primary-source search, no seed had \(P_L(0)\equiv24\pmod{48}\), and no compatible order-four type-zero action on a bad seed was verified. The explicit \(\mathbb Z_4\) quadratic-residue seed of rank 72 examined below has \(48\mid P_L(0)\). The published rank-72 polarization examples checked below also have this divisibility. These findings do not exclude arbitrary nonbinary seeds or arbitrary neighbors of the inspected lattices.

The target action remains the one in the [square-parity criterion](lattice-square-parity.md): an isometry \(\nu\) of exact order four, full fixed lattice \(K=L^\nu\) either zero or of pairing content four, even pairings on \(L\cap\ker(\nu+1)\), and an actual order-four type-zero shifted lift. A bad seed theta constant without such an action would only be a candidate. Whole-lattice Gaussian actions are already excluded from this odd-\(n\), type-zero branch by the [seed obstruction note](seed-theta-obstruction.md).

## Exact shell filter

Use \(q=e^{2\pi i\tau}\), \(\Theta_L=\sum_{x\in L}q^{(x,x)/2}\), and \(\Theta_L=\Delta^nP_L(j)\) in rank \(24n\). Suppose throughout this section that \(L\) is an actual positive-definite even unimodular rootless lattice. Write \(a_k=[q^k]\Theta_L\), so \(a_k\) counts vectors of squared norm \(2k\), and \(a_1=0\).

In rank 72, comparison in the basis \(E_4^9,E_4^6\Delta,E_4^3\Delta^2,\Delta^3\) gives

\[
P_L(j)=j^3-2160j^2+(965520+a_2)j+a_3-672a_2-27302400.
\]

Consequently

\[
P_L(0)\equiv a_3\pmod{48}.
\]

Thus a rootless rank-72 seed has the required bad parity precisely when its norm-six shell has size \(24\pmod{48}\). In particular, minimum squared norm at least eight cannot supply that parity.

In rank 120, comparison in \(E_4^{15-3i}\Delta^i\), \(0\le i\le5\), gives the exact constant

\[
P_L(0)=a_5-624a_4+77868a_3-22875776a_2-1172065593600,
\]

and hence

\[
P_L(0)\equiv a_5+12a_3+16a_2\pmod{48}.
\]

The rank-72 shell test must therefore not be transferred unchanged to rank 120. These identities were computed by exact triangular elimination with [seed_theta_check.py](seed_theta_check.py), evaluated on the constant term and each relevant coefficient basis vector, and independently checked by the parent review. They are direct calculations, not additional assertions attributed to the sources below.

## Actual quaternary seed

The [Bayreuth table of extended quadratic-residue codes over \(\mathbb Z_4\)](https://www.algorithm.uni-bayreuth.de/en/research/Coding_Theory/QR_Z4/index.html) supplies the symmetrized weight enumerator of the actual code \(QR_{72}\), with minimum Euclidean weight 24. Put

\[
L=A_4(QR_{72})=\frac12\{x\in\mathbb Z^{72}:x\bmod4\in QR_{72}\}.
\]

This Type II code gives an even unimodular lattice with a frame of squared norm four. The frame is not a frame of squared norm two, so the binary Construction A exclusion alone does not dispose of this example.

If a codeword has \(u\) unit coordinates and \(v\) coordinates equal to two, its Lee weight is \(u+2v\), its Euclidean weight is \(u+4v\), and it has \(2^v\) shortest integer lifts. The relevant rows of the published symmetrized enumerator are

| Lee weight | Unit count \(u\) | Two count \(v\) | Codeword count |
| --- | --- | --- | --- |
| 22 | 20 | 1 | 71568 |
| 24 | 24 | 0 | 119280 |

These are all words of Euclidean weight 24. The entry with Lee weight 24 and zero unit coordinates instead has Euclidean weight 48 and does not contribute to the norm-six shell. Since no nonzero codeword has Euclidean weight below 24, the only norm-four vectors are the 144 frame vectors, while

\[
a_3=2\cdot71568+119280=262416.
\]

Thus

\[
\Theta_L=1+144q^2+262416q^3+O(q^4),
\]

\[
P_L(j)=j^3-2160j^2+965664j-27136752,
\qquad
P_L(0)=-48\cdot565349.
\]

This actual nonbinary seed has the good parity, so it supplies no bad-parity candidate regardless of its action group. Euclidean weight counts alone would miss the extra shortest lift for every symbol two; the symmetrized enumerator is essential here.

## Published polarization check

[Nebe, *An even unimodular 72-dimensional lattice of minimum 8*, Definition 2.1, Remark 2.8, and Table 1](https://www.math.rwth-aachen.de/homes/Gabriele.Nebe/papers/Ext72.pdf#page=3) gives nine actual even unimodular rank-72 lattices of minimum at least six. Their norm-six shell counts, in table order, are

\[
0,\ 40320,\ 104832,\ 201600,\ 201600,\ 354816,\ 612864,\ 1008000,\ 2419200.
\]

Dividing by 48 gives the integer list

\[
0,\ 840,\ 2184,\ 4200,\ 4200,\ 7392,\ 12768,\ 21000,\ 50400.
\]

The five displayed rows of [Table 2](https://www.math.rwth-aachen.de/homes/Gabriele.Nebe/papers/Ext72.pdf#page=8), for polarizations obtained from pairs of fourvolutions, give

\[
(2419200,\ 2419200,\ 207360,\ 23040,\ 115200)
=48\cdot(50400,\ 50400,\ 4320,\ 480,\ 2400),
\]

where the last equality is componentwise. Every inspected shell count therefore gives \(P_L(0)\equiv0\pmod{48}\). These lattices have minimum at least six and are separate comparison examples, rather than Construction \(A_4\) lattices with norm-four frames.

The [triple-Leech parity note](triple-leech-parity.md) proves a broader family exclusion, including the stated rooted-Niemeier and rank-120 extensions. This audit records the published numerical checks without duplicating that proof or extending its hypotheses.

## Remaining scope

The search did not locate another actual Type II \(\mathbb Z_4\) code of length 72 or 120 with sufficient accessible enumerator data and the required bad theta parity. No compatible type-zero action was verified on a bad seed. This is a bounded source-search outcome, not a nonexistence theorem for such codes, lattices, or actions. The shell filters above specify what an additional actual seed must pass before an action analysis could produce a counterexample candidate.
