# Finite return detection and overorder interpolation

Research date: 2026-10-27. The [entry](../ENTRY.md) was read in full. This note continues the [maximal-overorder construction](maximal-coordinate-overorder.md) without rechecking it. For a maximal order over a DVR with finite residue field, every fixed finite weight block has a finite list of actual nonlinear vacuum-return expressions detecting all missing dual seeds. Completeness of the DVR is unnecessary; finite residue interpolation removes the variable old-state corrections.

Separately, every inclusion of actual normalized coordinate orders has a canonical interpolation by actual intermediate orders. An extension with unbounded grade conductors yields proper intermediate orders agreeing with the smaller order through any prescribed finite weight. This gives an exact equivalence between detecting every enlargement in one finite block and computing every overorder conductor in that block.

There is also a quantitative bridge: a global bound \(D\) on the number of seed occurrences needed in failed vacuum returns forces the uniform pairing conductor \(\pi^{D-1}A^\#\subseteq A\). The accepted absolute-bottom hypothesis implies such a global degree bound at a maximal order with finite residue field. Thus bounded nonlinear return degree is an intermediate sufficient condition for conductor control. No universal degree bound, residual bottom bound, or finite ordinary strong generation theorem is supplied.

## Actual setup

Let \(R\) be a characteristic-zero DVR with uniformizer \(\pi\), fraction field \(F\), and residue field \(k\). Let \(A\subset V_F\) be a normalized fully coordinate-stable vertex order with finite free grades, original conformal vector, and vacuum grade \(R\mathbf1\). Put

\[
U=A^\#.
\tag{1}
\]

The accepted actual adjoint identities make \(U\) a compatible \(A\)-module with \(U_0=R\mathbf1\). Every normalized coordinate overorder of \(A\) lies in \(U\). The accepted seed dichotomy says that a finite rational seed set either generates its least normalized overorder or generates all of \(V_F\); failure is witnessed by a finite actual expression returning a vacuum scalar outside \(R\).

A return expression below uses actual modes, supplied coordinate distributions, grading projections, fixed states in \(A\), and finitely many occurrences of the variable seed. The grading projections implement the requirement that the generated order is graded. They do not introduce a rational Virasoro or primary projection. A root in weight zero is identified with its scalar coefficient of \(\mathbf1\).

## Failure requires a nonlinear return

Fix a finite graded block

\[
E=U_{\le b},\qquad A_b=A_{\le b},\qquad d=\operatorname{rank}_R E.
\tag{2}
\]

For \(y\in E\), adjoining \(y\) means adjoining its homogeneous components. A fixed return expression is a polynomial

\[
P:E\longrightarrow F
\tag{3}
\]

in the coordinates of \(y\) in an \(R\)-basis of \(E\). A single expression tree with exactly \(r\) seed occurrences is homogeneous of polynomial degree \(r\), because modes are bilinear and the other operations are linear.

Every tree with zero or one seed occurrence has an integral vacuum return on all of \(E\). With zero occurrences, every state lies in \(A\). With one, the unique variable branch stays inside \(U\): an old state acting on it preserves \(U\), and a product with the variable state as field label can be rewritten by the integral skew-symmetry identity as old modes followed by Hasse translations. Coordinate distributions and grading projections preserve \(U\). The final state lies in \(U_0=R\mathbf1\).

Consequently every failed seed has a certificate containing at least two seed occurrences. Indeed, expand any finite failed expression into its trees. A sum outside \(R\) has a summand outside \(R\); its degree cannot be zero or one. Thus

\[
\boxed{\text{A failed dual seed is detected by an actual homogeneous vacuum polynomial of degree at least two.}}
\tag{4}
\]

This is why a finite table of old \(A\)-mode paths cannot detect the failure: those paths preserve \(U\). Newly generated labels, or equivalently the nonlinear dependence in (4), are essential.

## A finite interpolation lemma over the DVR

Assume now that \(k\) is finite of cardinality \(q\). No completeness assumption is made. Choose residue representatives

\[
r_0=0,r_1,\ldots,r_{q-1}\in R.
\]

For the base-\(q\) expansion \(n=\sum_jn_jq^j\), set

\[
\alpha_n=\sum_jr_{n_j}\pi^j.
\tag{5}
\]

These are finite sums. Their first \(s\) residue digits identify \(n\bmod q^s\). Therefore

\[
v_\pi\left(\prod_{j<n}(\alpha_n-\alpha_j)\right)
=w_q(n):=\sum_{s\ge1}\left\lfloor\frac n{q^s}\right\rfloor.
\tag{6}
\]

For any \(x\in R\), among \(\alpha_0,\ldots,\alpha_{n-1}\) each residue class modulo \(\pi^s\) occurs at least \(\lfloor n/q^s\rfloor\) times. Counting the valuation of the product by congruence depth gives

\[
v_\pi\left(\prod_{j<n}(x-\alpha_j)\right)\ge w_q(n).
\tag{7}
\]

Thus the Newton polynomials

\[
F_0(X)=1,\qquad
F_n(X)=\frac{\prod_{j<n}(X-\alpha_j)}
{\prod_{j<n}(\alpha_n-\alpha_j)}
\tag{8}
\]

are integer-valued on \(R\), with \(F_n(\alpha_m)=0\) for \(m<n\) and \(F_n(\alpha_n)=1\). If a polynomial \(f\in F[X]\) has degree at most \(D\), its Newton expansion in \(F_0,\ldots,F_D\) has coefficients in \(R\) whenever \(f(\alpha_0),\ldots,f(\alpha_D)\in R\), by triangular induction. The converse is immediate. Hence

\[
\boxed{f(R)\subseteq R\iff f(\alpha_j)\in R\quad(0\le j\le D).}
\tag{9}
\]

Tensoring the Newton bases gives the multivariable version: a polynomial of degree at most \(D\) in each of \(d\) variables is integer-valued on \(R^d\) if and only if it is integral on the grid

\[
\{\alpha_0,\ldots,\alpha_D\}^{d}.
\tag{10}
\]

All assertions are finite algebraic interpolation. No passage to a completed field or descent of maximality from a completion is used.

## A finite fixed return table on each block

Suppose \(A\) is maximal. Write

\[
\ell=\operatorname{length}_R(E/A_b).
\tag{11}
\]

The quotient has \(q^\ell\) elements. For every nonzero coset \(c\), choose a representative \(y_c\in E\) and one actual homogeneous failed return polynomial \(P_c\) as in (4), so

\[
P_c(y_c)\notin R,
\qquad D_c=\deg P_c\ge2.
\tag{12}
\]

Choose an \(R\)-basis \(a_1,\ldots,a_d\) of \(A_b\). If \(y\) represents the same coset as \(y_c\), there are \(t_i\in R\) with \(y-\sum_it_ia_i=y_c\). Thus the actual polynomial expression

\[
f_{c,y}(t_1,\ldots,t_d)
=P_c\left(y-\sum_it_ia_i\right)
\tag{13}
\]

has some nonintegral value. Its degree in every \(t_i\) is at most \(D_c\). By (10), it has a nonintegral value on the finite grid of that degree. Consequently, the fixed finite family

\[
Q_{c,\mathbf j}(y)
=P_c\left(y-\sum_i\alpha_{j_i}a_i\right),
\qquad0\le j_i\le D_c,
\tag{14}
\]

detects every missing seed in \(E\). The correction states in (14) are fixed actual elements of \(A_b\); they are not parameters depending on the tested seed. Conversely, if \(y\in A_b\), every argument in (14) belongs to \(A\), and every return is integral. We have proved

\[
\boxed{
A_b=\{y\in E:Q_{c,\mathbf j}(y)\in R
\text{ for every member of the finite table}\}.
}
\tag{15}
\]

If \(\ell>0\) and \(D=\max_cD_c\), the table has at most

\[
(q^\ell-1)(D+1)^d
\tag{16}
\]

expressions. When \(E=A_b\), the empty table suffices. Each expression in (14) can be expanded into finitely many trees in the seed and fixed old states. Its constant and linear parts are integral on \(E\), by the proof of (4). Dropping those parts and retaining all remaining trees therefore gives a finite family of actual homogeneous nonlinear vacuum returns with the same detection property. A bound of \(2^D\) times (16) counts all trees of these expansions, with repetition allowed.

The table also has a common finite residue depth. In an \(R\)-basis of \(E\), let \(m_Q\) be the minimum valuation of the nonzero coefficients of a table polynomial \(Q\). For \(x,z\in R^d\), the elementary binomial expansion gives

\[
Q(x+\pi^Nz)-Q(x)\in\pi^{N+m_Q}R.
\tag{17}
\]

Choose \(N\ge\max_Q\max(0,-m_Q)\). Integrality of every \(Q\), and the negative valuation of any failed return, are then constant on each residue ball modulo \(\pi^NE\). One may also increase \(N\) until \(\pi^NE\subseteq A_b\), so that each ball has a fixed membership status in \(A_b\).

Thus, once the finitely many representative certificates in (12) have been supplied, the entire block has an explicit finite residue table, bounded seed degree, and a common bound on all intermediate weights and operation counts occurring in the chosen expressions. The theorem does not bound the degrees \(D_c\), intermediate weights, or valuations in terms of the generic \(C_2\)-dimension. They may grow with \(b\). It is a finite block result, not a globally terminating maximality algorithm.

## Canonical interpolation of actual overorders

Let \(A\subseteq B\) now be any inclusion of normalized fully coordinate-stable vertex orders; finite residue field is no longer required. For a real number \(0\le t\le1\), define

\[
\boxed{
C_t(A,B)=\sum_{r\ge0}\pi^{-\lfloor tr\rfloor}
(A\cap\pi^rB).
}
\tag{18}
\]

This is an algebraic sum of submodules inside \(B\), not an infinite convergent sum. It contains \(A\) and is graded. Coordinate stability follows term by term. For the mode product, use

\[
(A\cap\pi^rB)_m(A\cap\pi^sB)
\subseteq A\cap\pi^{r+s}B
\tag{19}
\]

and

\[
\lfloor tr\rfloor+\lfloor ts\rfloor
\le\lfloor t(r+s)\rfloor.
\tag{20}
\]

Equations (19)–(20) put the product of any two summands of (18) back in (18). Since \(C_t\subseteq B\), each grade is finite free and its vacuum grade is exactly \(R\mathbf1\). The original conformal vector already lies in \(A\). Therefore every \(C_t\) is an actual normalized fully coordinate-stable vertex overorder.

The construction has an exact grade-wise formula. Choose a simultaneous Smith basis for one grade,

\[
A_h=\bigoplus_iRa_{hi},\qquad
B_h=\bigoplus_i\pi^{-d_{hi}}Ra_{hi},
\qquad d_{hi}\ge0.
\tag{21}
\]

For its \(i\)-th summand, the \(r\)-th term of (18) has denominator exponent

\[
\lfloor tr\rfloor-\max(0,r-d_{hi}).
\]

Its maximum over \(r\ge0\) is \(\lfloor td_{hi}\rfloor\), attained at \(r=d_{hi}\): below that value monotonicity applies, and above it the increase in \(\lfloor tr\rfloor\) is no larger than the integer increase in \(r\). Hence

\[
\boxed{(C_t)_h=\bigoplus_i\pi^{-\lfloor td_{hi}\rfloor}Ra_{hi}.}
\tag{22}
\]

In particular \(C_0=A\), \(C_1=B\), and \(C_s\subseteq C_t\) for \(s\le t\). Formula (18) shows that this interpolation is independent of the chosen Smith bases.

## Unbounded enlargement escapes every finite block

Suppose that \(B/A\) has no uniform conductor, so the integers \(d_{hi}\) in (21) are unbounded. For every \(t>0\), the integers \(\lfloor td_{hi}\rfloor\) are still unbounded. Thus

\[
A\subsetneq C_t(A,B),
\qquad C_t/A\text{ has unbounded conductor}.
\tag{23}
\]

For every fixed cutoff \(b\), however, the finitely many exponents with \(h\le b\) have a maximum \(d_b\). Taking \(0<t<1/d_b\) when \(d_b>0\), or any sufficiently small positive \(t\) when \(d_b=0\), gives

\[
\boxed{(C_t)_{\le b}=A_{\le b},\qquad C_t\ne A.}
\tag{24}
\]

Moreover, if \(0\le s<t\le1\), the differences
\(\lfloor td_{hi}\rfloor-\lfloor sd_{hi}\rfloor\) are unbounded, so every inclusion \(C_s\subsetneq C_t\) has unbounded conductor. The family tends to \(A\) in the sense that each fixed finite block is eventually equal to the block of \(A\) as \(t\downarrow0\).

This is an actual vertex-order mechanism for the failure of a global compactness inference. It uses all products and coordinates, rather than an auxiliary normed vector space. Its premise is the existence of an unbounded-conductor overorder; no such overorder of a maximal order exists, and no actual target example of this premise is asserted here.

## Exact finite detection criterion

For an overorder \(B\supseteq A\), write

\[
\delta_b(B/A)=\max_{h\le b,i}d_{hi},
\qquad
\delta(B/A)=\sup_{h,i}d_{hi}\in\mathbb Z_{\ge0}\cup\{\infty\}.
\tag{25}
\]

Fix \(b\). Consider the property

\[
\mathrm{FD}_b:\quad
B\supsetneq A\text{ a normalized coordinate overorder}
\Longrightarrow B_{\le b}\ne A_{\le b}.
\tag{26}
\]

The interpolation proves the exact equivalence

\[
\boxed{
\mathrm{FD}_b
\iff
\delta(B/A)=\delta_b(B/A)
\text{ for every normalized coordinate overorder }B\supseteq A.
}
\tag{27}
\]

For the forward direction, if some Smith exponent \(e\) of \(B/A\) exceeds \(\delta_b(B/A)\), choose \(t=1/e\). Formula (22) gives a proper \(C_t\) whose entire block through \(b\) equals that of \(A\), contradicting (26). The reverse direction follows because equal low blocks give \(\delta_b=0\), hence \(\delta=0\) and \(B=A\).

Since every overorder lies in \(U\), (27) also gives one conductor for all actual overorders whenever \(\mathrm{FD}_b\) holds:

\[
\boxed{
\pi^{\delta_b(U/A)}B\subseteq A
\quad\text{for every normalized coordinate overorder }B\supseteq A.
}
\tag{28}
\]

Here \(\delta_b(U/A)\) is the finite low-block dual exponent; \(U\) itself is not assumed to be a vertex order. Criterion (27) computes the conductor of each overorder in its own low block. It is stronger than merely asserting that some unspecified common conductor exists.

For a maximal \(A\), property (26) is vacuous for every \(b\), because its only overorder is \(A\). Therefore (27)–(28) do **not** bound \(U/A\) and do not imply the [absolute-bottom hypothesis](bounded-bottom-overorder.md#exact-residual-hypothesis). This distinction is essential: the dual is a module, while the interpolation and the finite seed obstruction concern actual vertex overorders.

## Return degree controls the dual conductor

For any integer \(e\ge0\), put

\[
J_e=A\cap\pi^eU.
\tag{29}
\]

This is a graded coordinate-stable two-sided \(A\)-ideal, since both lattices in the intersection are compatible \(A\)-modules; right stability again follows by integral skew symmetry. Its vacuum grade is \((J_e)_0=\pi^eR\mathbf1\).

Let \(e\ge s\ge1\), \(a\in J_e\), and \(y=\pi^{-s}a\in U\). A vacuum tree with \(r\ge1\) occurrences of \(y\) satisfies

\[
\boxed{P(y)\in\pi^{e-sr}R.}
\tag{30}
\]

Indeed, multiply the tree by \(\pi^{sr}\), thereby replacing each occurrence of \(y\) by \(a\). Every input now lies in \(A\), and the branch from any one occurrence of \(a\) stays in the ideal \(J_e\) up to the root. The vacuum output therefore lies in \(\pi^eR\). This proves (30), retaining every nonlinear product along the other branches. In particular,

\[
P(y)\notin R\quad\Longrightarrow\quad
r\ge\left\lfloor\frac es\right\rfloor+1.
\tag{31}
\]

Choose a Smith basis for \(A_h\subseteq U_h\), and let \(a\) be a primitive basis vector with dual exponent \(e\ge1\), so \(\pi^{-e}a\in U_h\). Then \(a\in J_e\), while \(y=a/\pi\in U_h\setminus A_h\). Every failed return for this one-step seed has more than \(e\) seed occurrences.

Suppose now that one integer \(D\ge1\) has the global property

\[
\text{Every homogeneous }y\in U\setminus A
\text{ has a negative vacuum return with at most }D
\text{ seed occurrences.}
\tag{32}
\]

The primitive Smith seeds just considered give

\[
\boxed{\delta(U/A)\le D-1,
\qquad\pi^{D-1}U\subseteq A.}
\tag{33}
\]

This implication does not require a finite residue field. It also supplies a lower bound on the degree of any finite table detecting every missing seed through weight \(b\): if \(\delta_b(U/A)>0\), its maximal seed degree is at least \(\delta_b(U/A)+1\). Unbounded dual conductor therefore forces unbounded nonlinear failure degree, regardless of the mode indices or intermediate weights allowed in a certificate.

At a maximal order, pointwise failed returns are already available, but (32) is new uniform information. The degree counts repeated uses of the tested seed, not the number of old fields, mode operations, or intermediate weights. Even a uniform bound on this degree gives (33); uniform control of all path lengths is unnecessary for that implication.

## The bottom bound supplies uniform return degree

Assume again that the residue field is finite and that \(A\) is maximal. Suppose the [absolute-bottom hypothesis](bounded-bottom-overorder.md#exact-residual-hypothesis) holds for the required residual category of \(A\), with bound \(b\). It supplies the accepted generation statement for every compatible integral module lattice:

\[
M=\langle M_{\le b}\rangle_{A\text{-mode},\,\mathrm{coordinate}}.
\tag{34}
\]

For a homogeneous \(y\in U\setminus A\), let \(M\) be the sum of \(A\) and the old \(A\)-mode and coordinate span of \(y\). This is a compatible graded module lattice inside \(U\), with finite free grades. If \(M_{\le b}=A_{\le b}\), equation (34) would imply \(M=A\), contrary to \(y\in M\setminus A\). Thus some actual old path \(w\), including its final grading projection, satisfies

\[
w(y)\in U_{\le b}\setminus A_{\le b}.
\tag{35}
\]

Choose the finite return table (15) on this one block and expand it into homogeneous trees as described after (16). It detects \(w(y)\). Replacing each occurrence of that seed by the old linear path \(w(y)\) preserves the number of occurrences of \(y\). The maximal degree \(D\) of this fixed table therefore works in (32) for every missing homogeneous seed of every weight. If the table is empty because \(U_{\le b}=A_{\le b}\), apply (34) directly to \(U\) to get \(U=A\); then (32) holds vacuously with \(D=1\).

We obtain the conditional chain

\[
\boxed{
\begin{gathered}
\text{Absolute bottom bound for the specified residual category}\\
\Longrightarrow\text{global bounded nonlinear vacuum-return degree}\\
\Longrightarrow\text{uniform pairing conductor }\pi^{D-1}A^\#\subseteq A.
\end{gathered}
}
\tag{36}
\]

The first implication uses maximality and finite residue field; the second uses the actual ideal (29) and holds without residue finiteness. The old path \(w\) in (35) can visit arbitrarily high intermediate weights and have unbounded length. Thus (36) does not manufacture a finite path cutoff. No converse from (32) or (33) to the absolute-bottom hypothesis is asserted.

## Remaining uniform requirement

The finite nonlinear table (15) is available on every finite block over a finite-residue DVR. Its construction supplies exact residue neighborhoods and keeps the whole actual return expression, including newly generated field labels. The ideal estimate (31) shows exactly why its nonlinear degree must grow when the dual conductor grows. A global degree bound, weaker than a uniform bound on all expression lengths and weights, would already control the dual conductor by (33).

The interpolation theorem makes that missing uniformity substantive. If an extension with unbounded conductor exists, its proper interpolants defeat every finite weight cutoff while retaining all vertex products, coordinates, and vacuum normalization. Conversely, a single cutoff detecting every actual enlargement forces every actual overorder conductor to be read in that cutoff by (27). Neither statement turns the form dual into an overorder, and maximality alone gives no information about the residual module bottoms.

The next needed input can therefore target the number of seed occurrences in nonlinear vacuum returns across all seed weights, without first bounding every path length, or connect actual mixed quotient relations to a finite residual module presentation. Generic finite strong generation and generic \(C_2\)-cofiniteness have not supplied that input here. No finite ordinary strong generation theorem for maximal orders, special-fiber cofiniteness theorem, or Lin–Pei divisibility proof is claimed.
