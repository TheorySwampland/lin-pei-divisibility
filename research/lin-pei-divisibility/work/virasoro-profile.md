# Arithmetic failure and repair of the universal matrix

Status: the fixed universal pole-four matrix has nonintegral separate grade traces for both actual character classes \(Z=J\) at charge 24 and \(Z=J^2\) at charge 48. Its own arithmetic decomposition is therefore impossible. Explicit anomaly-free corrections within the same ten vacuum Virasoro states repair both profiles. Their images fill the entire zero-sum space on the contributing grades. Finite higher-Zhu augmentation then supplies arithmetic decompositions. This is a bounded result for these actual character classes, not a universal parity theorem. Independent review passed.

The [entry](../ENTRY.md), [fixed problem](../input/problem.md), and [universal character certificate](virasoro-character-normalization.md) were read. All state products below are actual vacuum Virasoro products. The Moonshine VOA and its tensor square supply actual examples; neither uniqueness of Moonshine nor factorization of a VOA with character \(J^2\) is assumed.

## The fixed matrix and its exact profile

Keep the ten odd bracket states \(b_i\), \(p=b_1=w_{(3,2,2,2)}\), and rational multipliers \(M_i\) of the universal certificate. Write

\[
A_i=Z_V(p[1]b_i),\qquad
T_i=\operatorname{Tr}_V o(p)o(b_i)q^{L_0-n}.
\]

The symmetric matrix has entries \(C_{11}=2nM_1\), \(C_{1i}=C_{i1}=nM_i\), and zero elsewhere. Its separate grade contribution is

\[
\boxed{\beta_s=2n\sum_{i=1}^{10}[q^{n-s}]M_i\,[q^{s-n}]T_i,\qquad 0\le s\le n+4.}
\tag{1}
\]

The quadratic recursion [Dong–Mason, equation (3.7)](https://arxiv.org/html/math/0201318) gives the exact finite calculation

\[
T_i=Z_V(p[-1]b_i)+\frac{E_2}{12}A_i
-\sum_{m=2}^{(9+k_i)/2}\mathcal E_{2m}Z_V(p[2m-1]b_i),
\tag{2}
\]

where \(k_i=\operatorname{wt}[b_i]\), \(E_2=1-24\sum_{r\ge1}\sigma_1(r)q^r\), and

\[
\mathcal E_{2m}=-\frac{B_{2m}}{(2m)!}
+\frac2{(2m-1)!}\sum_{r\ge1}\sigma_{2m-1}(r)q^r.
\]

The terminal term in (2) is included: its state can have weight zero. Each one-point trace in (2) is evaluated by the already reviewed PBW and Ward recurrences, keeping formal Serre derivatives independent before substituting the specified character.

Only grades at least four contribute in the present classes. Indeed, put \(a_9=w_{(2,2)}[0]w_{(3,3)}\). The PBW calculation gives

\[
a_9+24p\in L[-1]V_{[8]},\qquad
o(p)=-o(a_9)/24.
\tag{3}
\]

The [Virasoro commutator construction](virasoro-arithmetic.md) proves that \(o(a_9)\) vanishes through grade three when \(V_1=0\). Consequently \(\beta_0=\cdots=\beta_3=0\). The script verifies (3) in the PBW quotient at both charges and separately checks the quadratic trace coefficients through these grades.

In fact every original \(o(b_i)\) vanishes on these grades. The nonsingular Virasoro decomposition from the same note has only one-dimensional module grades contributing through total grade three when \(V_1=0\): vacuum grades zero, two and three, highest-weight-two grades zero and one, and highest-weight-three grade zero. A vacuum Virasoro zero mode preserves each module and acts identically on its multiplicity space. On each such nondegenerate one-dimensional module grade, odd bracket parity makes its scalar action skew and hence zero.

For \(c=24\) and \(Z=J\), set

\[
D_{24}=13938960994254144032539192437600.
\]

The exact nonzero profile is

\[
\boxed{(\beta_4,\beta_5)=\frac1{D_{24}}
\left(
-4231685835131494933676935483549589,
4175929991154478357546778713799189
\right).}
\tag{4}
\]

For \(c=48\) and \(Z=J^2\), set

\[
D_{48}=1572919962528362026920531825450816000.
\]

Its exact nonzero profile is

\[
\boxed{
\begin{pmatrix}\beta_4\\\beta_5\\\beta_6\end{pmatrix}
=\frac1{D_{48}}
\begin{pmatrix}
182712798095542267078078214293841640584408\\
-394603864740376365349432910411597396146247\\
418308499167356103788189928635317240873839
\end{pmatrix}.}
\tag{5}
\]

Every entry in (4)–(5) is nonintegral. Their totals are respectively \(-4\) and \(131232\), as independently required by

\[
\sum_s\beta_s=\frac n6\operatorname{CT}(E_2Z_V).
\tag{6}
\]

Here \(\operatorname{CT}(E_2J)=-24\), while \(\operatorname{CT}(E_2J^2)=393768-72=393696\).

The failure occurs at both relevant primes. The pairs \((v_2(\beta_s),v_3(\beta_s))\) are \((-5,-4),(-5,-4)\) in (4), and \((-6,-8),(-9,-8),(-9,-6)\) in (5). Thus the individual contributions do not even lie in either localization \(\mathbb Z_{(2)}\) or \(\mathbb Z_{(3)}\), although their totals are even integers.

**Proposition.** The fixed universal matrix fails the finite arithmetic decomposition in the mixed bracket criterion on each of these actual classes. Adjoining any number of extra states with zero multiplier rows does not repair that matrix.

**Proof.** Such a decomposition forces each \(\beta_s\) to be an integer sum of squared traces of skew operators with integral characteristic polynomial. Each squared trace is even by Newton's identity. Equations (4)–(5) violate this necessary condition. Zero rows preserve the scalar traces in (1). The obstruction is to this matrix, not to every normalization. ∎

## Anomaly-free correction in the same state family

Let \(w_i=9+k_i-2\). Consider the twenty-six labels

\[
\mathcal L=\{(i,a,b):1\le i\le10,\ a,b\ge0,\ 4a+6b=48-w_i\}.
\]

For a coefficient vector \(v=(v_{iab})\in\mathbb Q^{26}\), put

\[
P_i(v)=\sum_{(i,a,b)\in\mathcal L}v_{iab}E_4^aE_6^b,
\qquad h_i(v)=\frac{P_i(v)}{\Delta^4}.
\tag{7}
\]

These multipliers have weights \(-w_i\) and poles at most four. The formal contraction matrix \(K_c\) records the independent-jet operator

\[
\sum_iP_i(v)\Phi_c(p[1]b_i)
\tag{8}
\]

in the monomial basis \(E_4^aE_6^b f_r\) of weight 48. Exact rational row reduction gives

\[
\operatorname{rank}K_{24}=\operatorname{rank}K_{48}=24,
\qquad \dim\ker K_{24}=\dim\ker K_{48}=2.
\tag{9}
\]

Every vector in this kernel gives an actual anomaly-free symmetric matrix: set

\[
H_{11}(v)=2nh_1(v),\qquad
H_{1i}(v)=H_{i1}(v)=nh_i(v),
\tag{10}
\]

with all remaining entries zero. Because (8) vanishes in independent formal jets,

\[
\sum_{i,j}H_{ij}(v)Z_V(b_i[1]b_j)=0
\tag{11}
\]

for every target VOA at that charge, without a character-specific differential relation. The separate profile of (10) is the linear map

\[
\Gamma_{n,Z}(v)_s
=2n\sum_i[q^{n-s}]h_i(v)\,[q^{s-n}]T_i.
\tag{12}
\]

This map is then evaluated on the actual specified character. It is distinct from the formal-jet contraction map.

The [fixed rational certificate](virasoro_profile_certificate.json) records vectors \(v^{24}\in\ker K_{24}\) and \(v^{48}_1,v^{48}_2\in\ker K_{48}\) satisfying

\[
\begin{aligned}
\Gamma_{1,J}(v^{24})&=(0,0,0,0,1,-1),\\
\Gamma_{2,J^2}(v^{48}_1)&=(0,0,0,0,1,0,-1),\\
\Gamma_{2,J^2}(v^{48}_2)&=(0,0,0,0,0,1,-1).
\end{aligned}
\tag{13}
\]

The file specifies each rational coefficient of the twenty-six monomials in (7); its index \(i\) is stored starting from zero. The checker reads those fixed vectors, recomputes every actual product, and verifies both their exact independent-jet kernel identities and (13). No character fit establishes (11).

**Theorem.** Within the same ten vacuum Virasoro states and pole bound four, anomaly-free corrections span the entire zero-sum separate-grade profile space for \(Z=J\) at charge 24 and \(Z=J^2\) at charge 48.

**Proof.** Equation (13) gives a basis of the indicated zero-sum space. Conversely, every correction satisfying (11) has a weight-two modular full trace, hence total separate-grade contribution zero. Equation (3) removes all lower grades. ∎

In particular, define the repaired matrices by

\[
\begin{aligned}
\widetilde C^{24}&=C^{24}-\beta_4H(v^{24}),\\
\widetilde C^{48}&=C^{48}-\beta_4H(v^{48}_1)-\beta_5H(v^{48}_2),
\end{aligned}
\tag{14}
\]

using the fixed profiles (4)–(5). Their exact profiles are

\[
\boxed{\widetilde\beta^{24}=(0,0,0,0,0,-4),\qquad
\widetilde\beta^{48}=(0,0,0,0,0,0,131232).}
\tag{15}
\]

All entries are even integers. The global anomaly normalization is unchanged, and the multipliers remain rational with poles at most four.

## Finite arithmetic completion and scope

The ten vacuum-state zero modes are not asserted to span the full orthogonal Lie algebra on a contributing grade. Thus evenness of (15) does not alone establish a decomposition within those ten states.

Apply the reviewed [higher-Zhu realization](higher-zhu-realization.md) simultaneously to grades four through \(n+4\), append its finite odd bracket-state list, and extend \(\widetilde C\) by zero rows and columns. The combined operator map is then surjective onto the required finite direct sum of orthogonal Lie algebras. Each of these grades has dimension at least five for the two characters. The [square-span theorem](skew-square-span.md) converts each even scalar in (15) into the required finite integral-characteristic-polynomial square decomposition. On grades zero through three, all original operators vanish; an arbitrary rank-one decomposition of the original coefficient matrix already has zero operator images there.

**Corollary.** Every actual VOA in the fixed class with \((c,Z)=(24,J)\) or \((48,J^2)\) admits a pole-four mixed normalization satisfying its finite arithmetic condition, obtained from the universal matrix by explicit corrections supported on its original ten vacuum states and a finite zero-row augmentation.

These character classes already satisfy the numerical divisibility target. The new content is the exact failure of the fixed universal choice and its repair using a small space of genuine vacuum-state syzygies. The repair uses the known even total in (6); redistribution does not prove that total is even for an arbitrary character. The calculation neither constructs a VOA from a formal character nor concludes that all formal characters are realizable. It also establishes no rank statement for other charges or characters.

## Verification

Run

```sh
uv run --with sympy python research/lin-pei-divisibility/work/virasoro_profile_check.py
```

The script recomputes all twenty two-zero-mode traces by (2), evaluates exactly the Fourier coefficients needed in (1), checks the displayed nonintegral profiles and their independent residue totals, verifies (3), and checks the fixed correction certificates in formal jets and at every contributing grade. It also verifies the rank in (9). An additional grade-four anchor uses the separate two-dimensional vacuum and highest-weight-two Virasoro matrices, not the one-point trace recursion; for \(c=24\), it gives \(\operatorname{Tr}_{V_4}o(p)^2=-592491024\).

The optional `--write-certificate` argument regenerates the correction file by exact kernel computation and normalization of the profile images. The default verifier reads the fixed file and does not solve for its coefficients.

## Review

A focused independent review ran the default verifier from scratch and passed all twenty two-zero-mode trace computations, exact profiles and residue totals, both formal ranks, fixed syzygy identities, normalized correction images, and repaired profiles. It separately checked the two denominator conventions, the matrix factors \(2n\), the grade-four module anchor, vanishing of all original zero modes through grade three, and the higher-Zhu and square-span arithmetic completion. It confirmed that the result applies to every actual VOA with either specified charge and character, without factorization, uniqueness, or global unitarity assumptions. No correction was required.
