# Equivariant odd-neighbor search

The full entry, fixed problem, current status, [Griess odd-shell theorem](griess-odd-shell.md), [finite shell formula](lattice-shell-parity.md), and [bad-seed obstruction](seed-theta-obstruction.md) were read. This note applies the Markdown skill and continues the actual lattice search on 2026-09-29.

## Result

Equivariant odd-prime neighbors preserve the fixed-point-free, type-zero order-four construction with even minus-one pairings. For neighbors attached to an \(i\)-eigenline, the minus-one lattice is unchanged globally. This gives a concrete way to leave the original Griess coordinate presentation while retaining every action hypothesis of the residual seed criterion.

An explicit 5-neighbor of \(\Lambda^3\), with \(\Lambda\) the Leech lattice, has

\[
\Theta_{L'}=1+125584q^2+11747328q^3+O(q^4),
\qquad P_{L'}(0)=-99947520\in48\mathbb Z.
\tag{1}
\]

It is indecomposable and has an actual fixed-point-free order-four isometry whose standard lift is type zero and whose minus-one lattice is \(\sqrt2E_8^3\). Thus it passes the required construction hypotheses, but its good constant parity prevents a counterexample. A reproducible sample of 80 neighbor presentations gives four initial theta series, all with good parity and all indecomposable. The sample is not asserted to contain 80 distinct isometry classes.

No theorem preserving \(P_L(0)\bmod48\) under all equivariant odd neighbors is claimed.

## General compatibility

Let \(L\) be positive definite even unimodular, let \(\nu\in O(L)\) have order four and no fixed vector, and suppose its standard lift is type zero. Write its eigenvalue multiplicities as \((0,t,s,s)\), and assume that

\[
N=L\cap\ker(\nu+1)
\]

has only even pairings. Let \(L'\) be an actual \(\nu\)-stable even \(p\)-neighbor for an odd prime \(p\).

The common intersection has odd index in both lattices, so their embedded \(2\)-adic lattices agree equivariantly. Taking the kernel of \(\nu+1\) therefore gives \(N'\otimes\mathbb Z_2=N\otimes\mathbb Z_2\), and every pairing on \(N'\) is even. The rational eigenspaces and their dimensions are unchanged.

Since there are no fixed vectors, \(1+\nu+\nu^2+\nu^3=0\). Consequently, for \(x\in L'\),

\[
(x,\nu^2x)=-x^2-2(x,\nu x)\in2\mathbb Z.
\]

The standard lift thus still has order four. Its twisted conformal weight remains

\[
\rho=\frac{t}{16}+\frac{3s}{32}.
\tag{2}
\]

These are the lift-order and conformal-weight criteria in [Gemünden–Keller, Corollary 3.4 and Theorem 3.8](https://arxiv.org/html/1802.10581v1#S3.SS2). In particular the starting type-zero condition, equivalently \(2t+3s\equiv0\pmod8\), is preserved. It is an essential hypothesis: a fixed-point-free fourvolution in rank 24 instead has type two. Every nonidentity power has moving oscillators, giving positivity of its twisted conformal weight. The standard canonical holomorphic orbifold therefore remains an actual VOA.

For the neighbor construction, [Chenevier, *Statistics for Kneser p-neighbors*, §1.3, equations (1.2)–(1.3)](https://arxiv.org/html/2104.06846#S1.SS3) gives the equivariant bijection between odd-prime neighbors and isotropic lines \(\ell\subset L/pL\). If \(v\in L\) spans \(\ell\) modulo \(p\) and satisfies \(v^2\equiv0\pmod{p^2}\), then

\[
J_\ell=\{x\in L:(v,x)\equiv0\pmod p\},
\qquad
L_\ell=J_\ell+\mathbb Z(v/p).
\tag{3}
\]

For \(p\equiv1\pmod4\), every line in an \(i\)-eigenspace of \(\nu\) is isotropic: orthogonality gives \((v,v)=i^2(v,v)=-(v,v)\) modulo \(p\). Uniqueness in (3) makes its neighbor \(\nu\)-stable.

For these particular lines there is the stronger equality

\[
N'=N.
\tag{4}
\]

At \(p\), the integral projectors \((1\pm\nu^2)/2\) split off the minus-one space from the Gaussian moving space. The eigenline lies in the latter, so the neighbor changes only that summand. At every other prime the two lattices already coincide. Their intersections with the minus-one rational eigenspace thus agree at every prime, proving (4).

## Explicit seed and line

Use the standard coordinate lattice

\[
E=E_8=D_8\cup(D_8+(1/2,\ldots,1/2)).
\]

The [companion script](odd_neighbor_check.py) specifies a norm-two integral basis \(b_1,\ldots,b_8\) of \(E\) as the rows of its matrix `B2`, divided by two. A byte represents the corresponding sum of the \(b_i\) modulo \(2E\), with the lowest bit corresponding to \(b_1\). In the quadratic space \(E/2E\), take

\[
A=\langle3,18,76,130\rangle,
\qquad
B=\langle6,34,78,208\rangle.
\tag{5}
\]

Both spaces are totally singular of dimension four and they are complementary; the script verifies these assertions from the exact Gram matrix. Let \(\widetilde A,\widetilde B\) be their inverse images in \(E\). Then

\[
M_E=\widetilde A/\sqrt2,
\qquad N_E=\widetilde B/\sqrt2
\]

are even unimodular rank-eight lattices forming an even polarization of \(E/\sqrt2\). Griess's [Lemma 2.5, Proposition 2.8 and Corollary 2.11](https://arxiv.org/html/0910.2055) identify \(L(M_E,N_E,3)\) with \(\Lambda\).

Take the direct sum of three such polarizations, so the rank-72 Griess presentation is the literal orthogonal product \(L_0=\Lambda^3\), with \(U=E^3\). In its three Griess coordinates define

\[
\nu(r_1,r_2,r_3)=(-r_2,r_1,-r_3).
\]

Its data are

\[
t=s=24,\qquad N=\sqrt2E^3,\qquad \rho=15/4.
\tag{6}
\]

Thus its standard lift is order four and type zero. This action operates inside each of the three Leech factors; it does not merely permute the literal Leech factors.

Put

\[
u=(e_1-e_2,2e_1,2e_1)\in E^3,
\qquad a=\sqrt2u,
\qquad v=(a,2a,0)\in L_0.
\tag{7}
\]

The three components of \(u\) have squared norms \(2,4,4\). All coordinates of \(v\) lie in \(I=\sqrt2U\), so membership in \(L_0\) is immediate. Moreover

\[
v^2=100,\qquad \nu v\equiv3v\pmod{5L_0},
\qquad v\notin5L_0.
\tag{8}
\]

For the last assertion, \(v/5\) would have squared norm \(4/5\) in its first literal Leech factor, which is impossible. The congruence in (8) follows from \(\nu v-3v=(-5a,-5a,0)\). Equations (3) and (8) define the actual even 5-neighbor used in (1), and (4) preserves its minus-one lattice exactly.

A sign change in the first Griess coordinate moves this nonzero eigenline, as does a cyclic permutation of those coordinates. By uniqueness of the line-neighbor correspondence, these transformations do not preserve \(L'\). Hence the neighbor has lost the original signed-permutation presentation. A different isometric Griess presentation is not excluded by this observation.

## Exact shell calculation

The script enumerates actual vectors of \(E\) of squared norm at most twenty, using the integral and half-integral coordinate descriptions. For a local direction \(u\) of squared norm \(2,4\), or \(6\), an \(E/\sqrt2\) momentum \(x/\sqrt2\), and the shift \(k\sqrt2tu/5\), with \(t=1,2\), the theta exponent and projection residue are

\[
100E=25x^2+20kt(x,u)+4k^2t^2u^2,
\qquad r=t(x,u)\pmod5.
\tag{9}
\]

To make the enumeration bound uniform, choose an integer \(h\) with \(d=2kt-5h\in[-2,2]\), and replace \(x\) by \(y-hu\). The exponent becomes \(25y^2+10d(y,u)+d^2u^2\); the coset label is translated by \(hu\), and the residue by \(-thu^2\). For exponent at most three, \(y^2\le(\sqrt{12}+2\sqrt6/5)^2<20\), so the bound is complete.

The actual Leech glue triples are

\[
(x+b,y+b,x+y+b),\qquad x,y\in A,\ b\in B.
\tag{10}
\]

There are 4096. Summing their products gives each shifted Leech theta series with its residue. Multiplication for the three literal Leech factors and selection of total residue zero implements \(J_\ell\). Because \(v^2/50=2\), the same residue-zero condition applies in every coset \(kv/5+J_\ell\). Opposite cosets give the same theta series. The computed contributions, in degrees zero through three, are

| Coset | Coefficient tuple |
| --- | --- |
| \(J_\ell\) | \((1,0,125580,10148160)\) |
| \(v/5+J_\ell\) | \((0,0,1,399792)\) |
| \(2v/5+J_\ell\) | \((0,0,1,399792)\) |

The other two cosets duplicate the latter rows. Their equality also follows from the order-four action, which permutes all four nonzero cosets. The unshifted local calculation is separately checked against \(\Theta_\Lambda=1+196560q^2+16773120q^3+\cdots\).

The rank-72 polynomial identity is

\[
P_{L'}(0)=N_3-672N_2+108900N_1-27302400.
\tag{11}
\]

Substituting the sum of the table gives (1). Run the default example with `uv run research/lin-pei-divisibility/work/odd_neighbor_check.py`.

## Finite sample and indecomposability

The command `uv run research/lin-pei-divisibility/work/odd_neighbor_check.py --samples 4` uses four directions of each squared norm \(2,4,6\), originally selected using seed 1729 and now frozen as the script's explicit `CHECKPOINT_DIRECTIONS`. It tests every unordered triple with repetition from this twelve-vector list whose squared norms sum to ten. There are precisely 40 triples of norm pattern \((2,4,4)\) and 40 of pattern \((2,2,6)\). Thus the same construction has \(v^2=100\) and retains every action hypothesis. The program prints all chosen doubled coordinate vectors for reproducibility. This is a finite list of short directions, not an enumeration of the full eigenline space over \(\mathbb F_5\).

| \((N_0,N_1,N_2,N_3)\) | Number of presentations |
| --- | ---: |
| \((1,0,125584,11747328)\) | 24 |
| \((1,0,134224,12930048)\) | 12 |
| \((1,0,134800,13009920)\) | 40 |
| \((1,0,142320,12902400)\) | 4 |

All constants in (11) are divisible by 48.

Every lattice in this table is indecomposable. In a nontrivial orthogonal decomposition of a rootless even unimodular rank-72 lattice, all factor ranks are multiples of eight. Rank-eight and rank-sixteen even unimodular lattices have roots by their unique theta series. The smallest factor thus has rank 24 or 32. A rootless rank-24 factor contributes 196560 vectors of norm four, already more than any count in the table. In the remaining rank split \(32+40\), the rootless theta identities

\[
\Theta_{32}=E_4^4-960E_4\Delta,
\qquad
\Theta_{40}=E_4^5-1200E_4^2\Delta
\]

give norm-four counts \(146880\) and \(39600\), whose sum is \(186480\), again larger than the table. These exhaust the possible decompositions.

## Review and remaining question

The framed_chain_review agent independently approved the odd-neighbor compatibility theorem, the global equality of minus-one lattices for split eigenlines, the precise type hypothesis, and the loss of the original signed-coordinate symmetry. It verified the \(E_8\) basis determinant and inverse, the actual polarization and glue, all shift and projection formulas, the complete enumeration bound, and the indecomposability argument. Its separate enumeration in the original shifted coordinates, without the script's center-folding step, reproduced all three rows of the default coset table. Its independent sample run reproduced all 80 results and their four theta series. These assertions have review status **PASS**.

The construction retains an actual compatible action and produces indecomposable seeds. The remaining question is whether another eigenline or a subsequent equivariant neighbor changes \(P_L(0)/24\) modulo two, or whether an action-dependent theta theorem forbids that change. The finite sample supplies neither a general preservation theorem nor a counterexample.

## Failure of Gaussian coset eight

There is an additional concrete obstruction inside the default neighbor. Put

\[
F=L'\cap\ker(\nu^2+1).
\]

This rank-48 moving lattice has \(\nu^2=-1\), determinant \(2^{24}\), and

\[
\Theta_F=1+2944q^2+65024q^3+O(q^4).
\tag{12}
\]

It is Gaussian \((1-i)\)-modular in the precise sense

\[
(1-\nu)F^*=F.
\tag{13}
\]

Indeed, the primitive complementary lattice is \(N=\sqrt2E_8^3\), whose discriminant group has exponent two. Unimodular gluing identifies the discriminant groups of \(F\) and \(N\), and \(\nu=-1\) acts trivially on the latter. Thus \((1-\nu)F^*\subset F\). The determinant of \(1-\nu\) on the moving space is \(2^{24}\), equal to \(\det F\); the two lattices have equal covolume, proving (13).

Nevertheless a nonzero coset of \(F^*/F\) has exactly four vectors of squared norm two. Label the discriminant coset by \((0,7,0)\in(E_8/2E_8)^3\) through its gluing with \(N\), using the byte convention of (5). Thus the second label is \(b_1+b_2+b_3+2E_8\). Define the orthogonal roots

\[
\alpha=e_1-e_2,\qquad
\beta=\tfrac12(1,1,-1,1,-1,-1,1,-1).
\]

The four norm-two vectors in the new global discriminant coset are supported in the second old local moving block and are

\[
\frac1{\sqrt2}
\{(-\alpha,\beta),\ (-\beta,-\alpha),\ (\beta,\alpha),\ (\alpha,-\beta)\},
\tag{14}
\]

with zero entries in the other two local blocks. They form one \(\nu\)-orbit of length four. The labels of \(\alpha,\beta\) are 4 and 75; the decomposition \(7=79+72\) has \(79\in A\), \(72\in B\). This verifies the permitted glue pairs directly. Their pairings with the neighbor vector are divisible by five, so all four survive from the original moving coset.

The complete count is reproduced by the script's `--complement` option. For a local discriminant label \(c=c_A+c_B\), omit the third theta factor from (10) and sum the sixteen first-two-coordinate products with labels

\[
(x+c_B,\ x+c_A+c_B),\qquad x\in A.
\tag{15}
\]

Tensor the three moving blocks, apply the same residue projection, and sum the five neighbor cosets. For the label \((0,7,0)\), the three distinct neighbor-coset contributions are

\[
\begin{aligned}
k=0:&\quad4q+772q^2+67404q^3+O(q^4),\\
k=1,2:&\quad q^2+6809q^3+O(q^4).
\end{aligned}
\tag{16}
\]

The complete coset series is therefore \(4q+776q^2+94640q^3+O(q^4)\). The old unprojected local coset had 32 norm-two vectors; exactly four survive the new global residue-zero condition. The shifted contributions supply no further norm-two vector. This disproves universal eight-divisibility of every positive shell in every nonzero discriminant coset of such an actual Gaussian complement. It does not contradict the good parity of the complete seed in (1); summation over the glued minus-one cosets remains essential.

The witnessed label is singular. Its matching \(N\)-coset has sixteen vectors of norm two, so the product of the displayed lowest shell counts is already \(4\cdot16=64\). The witness does not itself produce the missing odd-shell parity. Among the script's 765 single-block nonzero labels, none of the anisotropic labels has a norm-five coefficient congruent to four modulo eight; this is only a finite diagnostic for the default neighbor.

The framed_chain_review agent independently approved the expanded complement calculation and its discriminant-label identification. Its separate direct-centered enumeration reproduced (12), every contribution in (16), and the complete coset series. It also checked the four explicit vectors, their labels, their projection residues, and (13). Final review status for this section: **PASS**.
