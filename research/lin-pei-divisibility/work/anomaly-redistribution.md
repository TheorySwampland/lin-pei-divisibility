# Anomaly-free redistribution of a quadratic trace

Status: a finite cokernel identifies exactly what anomaly-free corrections must accomplish. If their scalar profiles fill the zero-sum hyperplane, the enlarged mixed criterion is equivalent to Lin–Pei divisibility, given a complex normalization. That surjectivity is not proved in general. For actual Moonshine, it fails in the entire bracket-weight-seven class at every fixed pole bound: the correction profile has dimension at most \(R-2\), leaving at least one missing redistribution direction. General mixed bracket weights remain open. The results below passed independent review.

This note uses the [mixed bracket criterion](mixed-bracket-moment.md), [arithmetic square-span theorem](skew-square-span.md), and [actual Moonshine matrix realization](moonshine-matrix.md). Throughout, \(D_q=q\,d/dq\); it does not denote a matrix coefficient or the discriminant form \(\Delta\).

## The finite correction map

Fix an actual VOA under [the problem's hypotheses](../input/problem.md), with \(c=24n\) and \(f=Z_V\). Choose finitely many odd bracket-homogeneous states \(a_i\in V_{[k_i]}\), and write

\[
Q_i=o(a_i),\quad T_{ij}=\operatorname{Tr}_VQ_iQ_jq^{L_0-n},
\quad A_{ij}=Z(a_i[1]a_j).
\]

Fix a common multiplier pole bound \(R\). Let \(\mathcal D_R\) be the finite-dimensional vector space of symmetric matrices with

\[
C_{ij}\in M_{2-k_i-k_j}^!\cap q^{-R}\mathbb C[[q]].
\]

It has two linear maps:

\[
\begin{aligned}
\mathcal A(C)&=\sum_{i,j}C_{ij}A_{ij},\\
\beta_s(C)&=\sum_{i,j}[q^{n-s}]C_{ij}\,
\operatorname{Tr}_{V_s}(Q_iQ_j),\qquad 0\le s\le n+R.
\end{aligned}
\tag{1}
\]

Only grades with \(\dim V_s\ge2\) can have nonzero \(\beta_s\): all skew endomorphisms vanish on spaces of dimension zero or one. Denote this active set by \(I\), and define

\[
W_R=\beta(\ker\mathcal A)\subset\mathbb C^I,
\qquad H_I=\{x\in\mathbb C^I:\textstyle\sum_{s\in I}x_s=0\}.
\tag{2}
\]

**Lemma.** \(W_R\subset H_I\).

**Proof.** If \(\mathcal A(C)=0\), Zhu recursion gives \(B_C=\sum C_{ij}T_{ij}\in M_2^!\). Such a weakly holomorphic weight-two form has zero constant term, while \(\operatorname{CT}B_C=\sum_s\beta_s(C)\). ∎

Suppose a complex normalization \(C_0\in\mathcal D_R\) with \(\mathcal A(C_0)=2nf\) has been found. The scalar profiles of all normalizations in this same space are exactly

\[
\boxed{\beta(C_0)+W_R.}
\tag{3}
\]

Thus the exact scalar arithmetic condition is

\[
\boxed{[\beta(C_0)]\in\operatorname{image}
\left(2\mathbb Z^I\longrightarrow\mathbb C^I/W_R\right).}
\tag{4}
\]

This is a finite cokernel condition, not a proof that it holds. It retains all linear constraints imposed by the chosen actual contraction traces and modular multiplier space.

## What complete redistribution would mean

Assume no active grade in the chosen range has dimension four. Enlarge the state list, if necessary, by higher Zhu representatives and their odd bracket components, leaving every new multiplier row zero. This preserves (1)–(4) for the original multiplier space and makes the zero modes span each finite-grade skew space. The square-span theorem now identifies the finite matrix decomposition with \(\beta_s\in2\mathbb Z\) at every grade.

**Conditional theorem.** Suppose \(I\ne\varnothing\), a complex normalization \(C_0\) exists, and \(W_R=H_I\). Then some normalization in \(C_0+\ker\mathcal A\), with the zero-row enlargement just described, satisfies the mixed matrix criterion if and only if

\[
12\mid n\dim V_n.
\tag{5}
\]

**Proof.** The sum of the coordinates in (3) is fixed and equals

\[
\operatorname{CT}B_{C_0}
=\frac n6\operatorname{CT}(E_2f)
=\frac n6\dim V_n
-4n\sum_{m=1}^{n}\sigma_1(m)\dim V_{n-m}.
\tag{6}
\]

It is an even integer exactly when (5) holds. If all coordinates are even integers, their sum is even. Conversely, if that sum \(S\) is even, choose one active grade and the vector whose coordinate there is \(S\) and whose other coordinates vanish. It lies in \(2\mathbb Z^I\) and has the same sum as \(\beta(C_0)\). The assumed equality \(W_R=H_I\) supplies an anomaly-free correction with exactly their difference as profile. The square-span theorem completes every matrix decomposition. ∎

If \(I\) is empty, every profile is zero, and any existing normalization already gives the desired even constant term. A dimension-four grade requires the additional Pfaffian condition from the square-span theorem and is not included in the conditional statement.

This theorem locates a possible circularity. Full redistribution would make the criterion's existence equivalent to the desired arithmetic; it would not make that arithmetic follow from higher Zhu surjectivity or from the complex normalization alone. An independent construction producing even scalar profiles would still carry the number-theoretic content.

## A pole bound limits which states can help

For a nonzero multiplier entry, multiplying by \(\Delta^R\) gives a holomorphic modular form of weight \(12R+2-k_i-k_j\). Holomorphic modular forms of negative weight vanish. Therefore

\[
\boxed{C_{ij}\ne0\ \Longrightarrow\ k_i+k_j\le12R+2.}
\tag{7}
\]

In particular, a state of bracket weight greater than \(12R+1\) has an identically zero row at pole bound \(R\). For fixed \(R\), allowing every possible state still leaves a finite-dimensional multiplier and contraction problem: only finitely many finite-dimensional bracket grades can occur in a nonzero entry.

The very high weights supplied by higher Zhu interpolation can be used in the arithmetic rank-one decompositions, through zero-row augmentation. They cannot automatically increase the modular correction rank at this fixed pole bound. Enlarging the pole bound changes both the allowed weights and the set of contributing ordinary grades, so finite-grade interpolation alone does not prove eventual full redistribution.

## Exact Moonshine correction at bracket weight seven

Take the actual Moonshine VOA, with \(n=1\) and \(f=J=j-744\). Consider every possible finite family of odd bracket-weight-seven states, with arbitrary complex modular multipliers of pole at most \(R\). This includes symmetric off-diagonal matrices: polarization reduces their contractions and product traces to a finite linear combination of diagonal squares at the same bracket weight.

For such a state \(a\), let \(\alpha_a\) be the coefficient of \(q^{-1}\) in \(A_a\), and let \(t_a=\operatorname{Tr}_{V_2}o(a)^2\). The previously established formula is

\[
A_a=\Delta(\alpha_aH+12t_a),
\qquad H=j^2-1464j+142560.
\tag{8}
\]

Define the two universal quadratic trace functions

\[
W=E_2\Delta,
\qquad S=\frac\Delta{12}\bigl(E_2H+J D_qj\bigr).
\tag{9}
\]

**Lemma.** For every such state,

\[
\boxed{T_a=\alpha_aS+t_aW.}
\tag{10}
\]

**Proof.** The expression \(D_qj\) is a weakly holomorphic modular form of weight two. Consequently the right-hand side has precisely the anomaly \(E_2A_a/12\). Direct expansion gives

\[
E_2H=q^{-2}+O(q),\qquad J D_qj=-q^{-2}+O(q),
\]

so \(S=O(q^2)\), while \(W=q+O(q^2)\). The difference between the two sides of (10) is a weight-fourteen cusp form: skewness kills the vacuum, and \(V_1=0\). Since \(S_{14}=0\), the difference vanishes. ∎

Every scalar multiplier of weight \(-12\) and pole at most \(R\) is \(P(j)/\Delta\), with \(\deg P\le R-1\). For a family of such multipliers, aggregate its two polynomial coefficients as

\[
P_\alpha=\sum_i\alpha_iP_i,
\qquad P_t=\sum_i t_iP_i.
\]

Its anomaly vanishes exactly when

\[
P_\alpha H+12P_t=0.
\]

Since \(H\) is monic of degree two, this is equivalent to

\[
\boxed{P_\alpha=Q,\qquad P_t=-QH/12,
\qquad \deg Q\le R-3.}
\tag{11}
\]

For \(R\le2\), only \(Q=0\) is possible. Every permitted polynomial \(Q\) in (11) is realized using the actual pair \(a_0,a_1\) from the Moonshine construction, because their pairs \((\alpha_i,t_i)\) are linearly independent. No formal character is substituted for this VOA realization.

Equations (9)–(11) give the exact full quadratic trace of the correction:

\[
\boxed{B_Q=\frac{Q(j)}{12}J D_qj.}
\tag{12}
\]

In particular, even when several multiplier matrices realize the same \(Q\), they have the same scalar profile. This follows directly from (10): that profile depends only on the two aggregate polynomials in (11).

Writing \(S_m=[q^m]S\) and \(W_m=[q^m]W\), the exact profile is

\[
\gamma_s(Q)
=S_{s-1}[q^{1-s}]\frac Q\Delta
-\frac{W_{s-1}}{12}[q^{1-s}]\frac{QH}\Delta,
\qquad 2\le s\le R+1.
\tag{13}
\]

Thus this entire fixed-weight correction space is the explicit image of the polynomial space \(\mathbb C[j]_{\le R-3}\) under (13).

**Theorem.** For actual Moonshine and every fixed \(R\ge2\), anomaly-free corrections using only bracket-weight-seven states do not realize every zero-sum scalar redistribution on the contributing grades.

**Proof.** The active grades are \(2,\ldots,R+1\), a set of size \(R\). Their zero-sum hyperplane has dimension \(R-1\). Equation (11) bounds the correction profile dimension by \(R-2\), with dimension zero when \(R=2\). Hence the inclusion in that hyperplane is strict. ∎

This is a restriction on all bracket-weight-seven states, not merely on the original two-state choice, and it permits arbitrary complex coefficients. It does not include other bracket weights or assert an obstruction after arbitrary mixed-weight enlargement.

## The first nontrivial cokernel

At the optimal normalization pole \(R=2\), the correction profile is zero. The normalization profile is rigidly \((4,-8)\) on grades two and three.

At \(R=3\), \(Q\) is constant, and (13) gives

\[
\boxed{\gamma(Q)=Q(-129,192,-63).}
\tag{14}
\]

All normalized profiles at this pole bound are therefore

\[
(\beta_2,\beta_3,\beta_4)
=(4,-8,0)+Q(-129,192,-63).
\tag{15}
\]

Their two independent linear invariants are

\[
\beta_2+\beta_3+\beta_4=-4,
\qquad64\beta_2+43\beta_3=-88.
\tag{16}
\]

For example, the even vector \((0,0,-4)\) has the correct total but cannot be reached. The profiles in (15) are all even precisely when \(Q\in(2/3)\mathbb Z\). Hence an anomaly-free deformation can spoil or preserve the criterion's finite arithmetic, even though its total constant term is fixed throughout.

For larger \(R\), formula (13) is an exact finite matrix that can be computed from \(E_2,\Delta,j\). Its top coordinate for \(Q\) of degree \(R-3\), with leading coefficient \(q_{R-3}\), is

\[
\gamma_{R+1}(Q)
=-\frac{q_{R-3}}{12}\,R\tau(R),
\tag{17}
\]

where \(\Delta=\sum_{m\ge1}\tau(m)q^m\) and \(D_q\Delta=E_2\Delta\). Thus nonvanishing of \(\tau(3),\ldots,\tau(R)\) makes the profile map injective and its cokernel inside the zero-sum hyperplane exactly one-dimensional. No assertion of nonvanishing at every integer is made. The dimension upper bound and failure of full redistribution do not require it.

## Remaining question

The all-weight-seven correction module has now been computed exactly. Its persistent fixed-pole deficit prevents inferring redistribution from that complex contraction span. At mixed weights, the finite map (1) remains the precise target: establish its image on actual VOA contractions, or identify another invariant beyond total residue. Neither higher Zhu surjectivity nor the existence of a complex anomaly normalization establishes that image.

## Verification

Run

```sh
uv run research/lin-pei-divisibility/work/redistribution_check.py
```

The script checks (9), (13)–(17), the pole-three cokernel, and the correction ranks through pole twelve using exact arithmetic. Finite checks of \(\tau\) or the rank are not substituted for an assertion at every pole.

## Review

A focused independent review passed the finite cokernel, conditional equivalence, weight bound, universal bracket-seven trace formula, polynomial aggregation, and all exact finite calculations. It checked that polarization covers off-diagonal entries and that the arithmetic condition at pole three is exactly \(Q\in(2/3)\mathbb Z\). Its requested clarification distinguishing the unconditional dimension upper bound from the conditional exact rank has been incorporated. No claim of full redistribution for general mixed states is used.
