# Current-free Pauli orbifold from a block sign code

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this bounded construction. It starts with the actual real-thirty-two Pauli action already established in the [physical theorem](../msg/fusion-extraspecial-thirty-two-anomaly-and-extension-2026-10-06.md). Adding a binary sign code on its multiplicity blocks gives actual current-free extensions. Their three-primary critical divisor follows directly from the frozen finite-group elliptic congruence.

## Result

Let \(n>0\) be even, let \(k=3n/2\), and let \(C\leq\mathbb F_2^k\) be a binary linear code containing the all-one word \(\mathbf1\). Assume that its coordinate characters are pairwise distinct: for every \(i\ne j\), some \(c\in C\) satisfies \(c_i\ne c_j\). Put

\[
B=C/\langle\mathbf1\rangle,\qquad
r=10+\dim C-1.
\tag{1}
\]

There is a specified faithful action of \(E\cong\mathbb F_2^r\) on \(V=V_{D_{24n}^+}\), containing the canonical Pauli action, whose full anomaly is zero. Every coherent magnetic choice \(\beta\in H^2(E,U(1))\cong C_2^{\binom r2}\) gives an actual strongly rational holomorphic VOA \(X_{n,C,\beta}\) of central charge \(24n\), satisfying

\[
(X_{n,C,\beta})_1=0,\qquad
3\mid\dim(X_{n,C,\beta})_n.
\tag{2}
\]

If \(n\geq4\) and the minimum nonzero code weight is at least two, every such extension is unframed. The count of coherent choices does not assert that the resulting VOAs are pairwise nonisomorphic.

In particular, for every positive \(n\) divisible by four, take \(C=\operatorname{Even}_k\). This gives a uniform family of actual current-free unframed VOAs satisfying the full Lin–Pei divisor:

\[
\boxed{\frac{12}{\gcd(12,n)}
\ \bigm|\ \dim(X_{n,\operatorname{Even}_k,\beta})_n
\qquad(4\mid n).}
\tag{3}
\]

The construction does not increase the irreducible Pauli block dimension. At charge \(144\), the independently reviewed [critical-parity theorem](pauli-sign-code-six-parity.md) additionally proves divisor six for every separating length-nine code containing \(\mathbf1\) and having minimum weight at least three, including the explicit code below.

## Actual joint action

Write the real fermion space as \(R_{32}\otimes\mathbb R^k\), with its ordered decomposition into \(k\) real-thirty-two blocks. Let \(G=2_+^{1+10}\) act through the canonical repeated Spin lift \(s_0\), with central parity \(t\) satisfying \(s_0(t)=\omega_{48n}\). Its quotient is the established \(A=G/\langle t\rangle\cong\mathbb F_2^{10}\), with quadratic form \(q(x,z)=x\cdot z\).

For the \(j\)-th block let \(\Omega_j=\omega_{32,j}\) be its positive Clifford volume. These are actual Spin elements. Each squares to one; volumes in different blocks commute; each commutes with every even Clifford element supported in its own block. Consequently

\[
\Omega(c)=\prod_{j=1}^k\Omega_j^{c_j},
\qquad
s_0(g)\Omega(c)
\tag{4}
\]

is a homomorphism from \(G\times C\) to \(\operatorname{Spin}(48n)\). The pair \((t,\mathbf1)\) maps to one, since both factors are \(\omega_{48n}\) and its square is one. The positive GSO action kills \(\omega_{48n}\), so (4) induces a commuting elementary abelian action of \(A\oplus B\) on \(V\).

This quotient action is faithful. A nonzero Pauli label has a nonscalar orthogonal matrix on each block. A pure block sign is scalar on the whole real space exactly for \(c=0,\mathbf1\). The kernel of the Spin action on the positive GSO VOA is exactly \(\{1,\omega_{48n}\}\), as proved for the seed action. Thus no further joint element acts trivially. In particular, the scalar Spin element \(-1\), which is the seed quantum involution, has not been silently identified with parity.

## Actual twisted minimum

Represent \(b\in B\) by a codeword \(c\) of weight \(d\). The complete list of minima of the unique actual twisted \(V\)-modules is

\[
\rho(v,b)=
\begin{cases}
0,&(v,b)=(0,0),\\
2\min(d,k-d),&v=0,\ b\ne0,\\
3n/4,&q(v)=1,\\
3n/2,&v\ne0,\ q(v)=0.
\end{cases}
\tag{5}
\]

Here the second line is independent of the choice between \(c\) and \(c+\mathbf1\). To check it directly, put \(N=24n=16k\). The pure sign has the actual half-angle lattice parameter \(((1/2)^{16d},0^{16(k-d)})\). In the integer and spinor cosets of \(D_N^+\), the smallest conformal weights are respectively \(16d/8=2d\) and \(16(k-d)/8=2(k-d)\). The even-label parity is attained by the indicated endpoints. This gives the exact minimum, rather than only a fermion oscillator lower bound.

For an anisotropic Pauli word, the established one-block lift is the positive principal quarter lift \(h\), with \(h^2=\Omega_j\) and positive scalar coefficient \(1/256\). Multiplication by \(\Omega_j\) replaces it by \(h^{-1}\), which has the same scalar coefficient. It reverses sixteen rotation planes, an even number. An orientation-preserving change of coordinates therefore takes every blockwise choice of signs to the same actual positive quarter chart. No scalar Spin correction is introduced. The exact shifted-lattice minimum remains \(3n/4\).

A nonzero singular Pauli word has sixteen positive and sixteen negative real directions in every block. A block sign interchanges them, preserving the global multiplicities. Its two possible scalar Spin signs have the same shifted-lattice minimum \(3n/2\), by the already verified half-chart parity calculation. This proves all lines of (5) for the actual joint action.

An involution with twisted minimum \(\rho\) has cyclic type \(4\rho\bmod2\). All values in (5) give type zero because \(n\) is even. This detects the full anomaly here, not merely its cyclic portion: for an elementary binary group of rank \(r\),

\[
H^4(BE;\mathbb Z)\cong
C_2^{\,r+\binom r2+\binom r3},
\tag{6}
\]

and its degree-one, degree-two and degree-three squarefree Boolean restriction polynomials are linearly independent on cyclic lines. Evaluation on vectors of weights one, two and three successively recovers every coefficient. This is the same complete integral detector proved in the Pauli physical source, with arbitrary rank. The full joint anomaly therefore vanishes.

## Actual extension

The seed is strongly rational and holomorphic. Since \(E\) is solvable, its fixed VOA \(U=V^E\) is strongly rational by [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5). The actual orbifold decomposition of [Gannon–Riesen, Theorem 3.1](https://arxiv.org/html/2410.00809v1#S3.SS1), together with the full anomaly calculation, identifies its simple modules as

\[
M_{(e,\chi)},\qquad
(e,\chi)\in E\oplus E^*,
\qquad
\theta(e,\chi)=\chi(e).
\tag{7}
\]

Positivity holds before applying the extension theorem. Untwisted nonvacuum summands start at weight at least one. Every nonzero pure sign flux starts at weight at least two, every anisotropic flux at \(3n/4\geq3/2\), and every nonzero singular flux at \(3n/2\geq3\). Thus every nonvacuum simple \(U\)-module has positive conformal weight. The positivity argument in [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4) identifies the actual conformal twist with (7).

A relative coherent choice has alternating commutator \(\gamma_\beta:E\times E\to\{\pm1\}\). Its graph

\[
H_\beta=\{(e,\gamma_\beta(e,-)):e\in E\}
\tag{8}
\]

is isotropic and equals its orthogonal complement. The positive simple-current extension theorem, Theorem 4.2 of the same source, constructs the actual strongly rational holomorphic conformal extension on these summands. Choosing \(\beta\) also changes the coherent centralizer labels so that (8) is the magnetic subgroup in that normalization. All character arguments below use this actual extension and these coherent labels.

## Actual second orbifold

The [two-stage magnetic theorem](../msg/modular-two-stage-magnetic-transfer-2026-10-07.md) also realizes every \(X_{n,C,\beta}\) as an actual \(B\)-orbifold of one of the completed Pauli extensions. In the joint double, the first-stage Lagrangian has \(A\)-flux, its selected \(A\)-character, and arbitrary \(B\)-electric character. Its intersection with (8) has order \(|A|\). The corresponding common VOA has complementary electric and magnetic subgroups of order \(|B|\).

The dual electric grading gives a faithful action on the first-stage VOA, agreeing with the original block signs on \(V^A\) and acquiring the specified cross-character correction on its added summands. Actual twisted induction identifies its fluxes; the transverse magnetic multiplication trivializes their full associator and supplies coherent centralizers with the conformal self-insertion. Their invariant extension has exactly the VOA product of \(X_{n,C,\beta}\). Thus this is a construction through actual finite orbifolds of the established Pauli extensions, without assuming that an arbitrary external seed symmetry preserves a chosen extension.

The independent [current-action construction](../msg/fusion-current-sign-orbifold-feasibility-2026-10-07.md) supplies another actual secondary action when \(k\) is odd or \(C\) is even: it integrates the multiplicity currents on every prescribed old extension and computes the new twisted conformal operator by Li's construction. Its lower bound is the minimum of the joint seed bounds (5). This applies to both the uniform family (3) and the length-nine example below. Identifying this particular connected action with a specified cross-character choice is not needed for either existence proof.

## Current and frame

The original Pauli action fixes \(I_{32}\otimes\mathfrak{so}(k)\) in the seed current algebra. A block sign acts on its \(ij\)-entry by \((-1)^{c_i+c_j}\). Pairwise distinct coordinate characters therefore kill every off-diagonal skew entry. A diagonal skew entry is already zero. This proves \(U_1=0\).

Every nonzero selected flux in (8) has minimum greater than one by (5), and the graph contains only the vacuum at zero flux. Hence the extension has no additional current, proving the first assertion in (2).

Suppose now \(n\geq4\) and \(C\) has minimum weight at least two. Since \(\mathbf1\in C\), every nonzero class in \(B\) then has both representative weights at least two. Formula (5) makes every nonzero flux minimum at least three. Therefore

\[
(X_{n,C,\beta})_2=U_2\subseteq V_2^A
\tag{9}
\]

with the inherited weight-two products.

The [established frame obstruction](../msg/modular-extraspecial-thirty-two-fixed-frame-obstruction-2026-10-06.md) now applies without alteration. On the odd-fermion ground space \(R_{32,\mathbb C}^{\oplus k}\), every member of a full commuting Ising frame summing to the conformal vector would have zero-mode trace \(1/2\). An \(A\)-fixed member has eigenspaces of dimensions divisible by thirty-two, and its only possible eigenvalues are \(0,1/2,1/16\). Its trace would consequently be an even integer. Equation (9) would place every member of a hypothetical extension frame among these fixed seed vectors, a contradiction. The argument concerns members of a full frame and does not assume that every isolated Ising vector is quasiprimary.

## Critical divisor

The [finite-group elliptic congruence](finite-group-elliptic-congruence.md) applies directly to the actual joint orbifold, using its strong rationality, full anomaly zero and coherent magnetic extension. Since \(E\) is a two-group,

\[
|E|\dim(X_{n,C,\beta})_n
\equiv \dim(V_{D_{24n}^+})_n\pmod3.
\tag{10}
\]

The lattice critical dimension is divisible by twenty-four by the [integral-charge current theorem](voa-route.md). Since \(|E|\) is a unit modulo three, (10) proves the second assertion in (2). This is an actual twisted-trace congruence; it is not inferred from a formal scalar average or from the current algebra of the new VOA.

For \(4\mid n\), the number \(k=3n/2\) is even and at least six. The code \(\operatorname{Even}_k\) contains \(\mathbf1\), has dimension \(k-1\) and minimum weight two, and separates every pair of coordinates. Its dual is \(\langle\mathbf1\rangle\), of minimum nonzero weight \(k\). All preceding hypotheses hold, with \(r=k+8\). The target \(12/\gcd(12,n)\) is either one or three, proving (3). Every member is current-free and unframed, irrespective of its coherent choice.

## First two-primary test

At \(n=6\), take \(k=9\) and evaluate affine functions on

\[
S=\{0,e_1,e_2,e_3,e_4,
e_1+e_2,e_2+e_3,e_3+e_4,e_4+e_1\}
\subseteq\mathbb F_2^4.
\tag{11}
\]

The resulting code \(C_9\) has dimension five: its values at \(0,e_1,\ldots,e_4\) recover the affine function. It contains \(\mathbf1\), and distinct points give distinct coordinate characters. For linear part \(a\), its evaluation weight is the Hamming weight of \(a\) plus the number of edges of the four-cycle crossing the support of \(a\). Consequently its full weight enumerator is

\[
W_{C_9}(z)=
1+6z^3+9z^4+9z^5+6z^6+z^9.
\tag{12}
\]

Thus \(C_9\) has minimum weight three. Its dual has no odd weight because \(\mathbf1\in C_9\), no weight two because coordinate characters are distinct, and does have weight four on \(\{0,e_1,e_2,e_1+e_2\}\). The joint rank is fourteen.

Every coherent extension is therefore an actual current-free unframed VOA of charge \(144\). Its nonzero pure-sign fluxes consist of six classes with minimum six and nine with minimum eight. Its \(496\cdot16=7936\) anisotropic fluxes have minimum \(9/2\), and its \(527\cdot16=8432\) nonzero singular fluxes have minimum nine. Hence its critical grade six receives contributions only from the untwisted sector, anisotropic sectors, and the six pure-sign ground sectors.

The target at \(n=6\) is evenness. The subsequent [critical-parity theorem](pauli-sign-code-six-parity.md) proves the stronger divisor six for every separating \(C\leq\mathbb F_2^9\) containing \(\mathbf1\) with minimum weight at least three, and every coherent magnetic choice. It proves that the untwisted contribution is divisible by four and that each contributing anisotropic or pure-sign sector has even dimension, while retaining its actual coherent ground character. Thus the charge-\(144\) family here satisfies the full target; this includes all \(2^{91}\) coherent choices for \(C_9\), without asserting distinct isomorphism classes. The structural proof above remains independent of that later arithmetic argument.

## Review

The author read the complete saved proof. The [independent modular review](../msg/modular-pauli-sign-code-current-free-review-2026-10-07.md) and [independent physical review](../msg/fusion-pauli-sign-code-whole-review-2026-10-07.md) both pass all twelve numbered displays and the complete direct construction. The independently derived [code gate](../msg/modular-current-free-code-gate-2026-10-07.md) has also passed entire-file review. The author read these saved proofs and reports in full. The separate two-stage and current-action proofs were read in full and pass their stated actual-action, anomaly, and spectrum arguments; the added interpretation section records their conclusions without altering the direct proof. The successor arithmetic proof passed its single [independent entire-file review](../msg/modular-pauli-sign-code-six-parity-review-2026-10-07.md), and the charge-\(144\) scope paragraph records that completed result. No String calculation or sigma comparison is used.
