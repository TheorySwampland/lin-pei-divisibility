# Independent audit of the finite Thom-frame transition

Verdict: the finite transition calculation passes with the normalization in [the correction message](modular-zero-frame-normalization-correction-2026-10-06.md). With the derivative-normalized Spin Euler factor, the intrinsic local phase is \(k(t+\beta,t+u)\), before coordinate-frame gauges, with no added \(|\beta u|/4\). The original extra correction is not harmless: it can change the Clifford row polarization. No further finite scalar was found once every local complex lift is explicitly the lift of the same fixed Spin/String data. The existence, grading, and naturality of the partial-zero-section class itself remain with the separate topology audit.

The [partial-zero-section definition](modular-partial-zero-section-definition-2026-10-06.md), [intrinsic-frame proposal](modular-intrinsic-fixed-frame-2026-10-06.md), correction message, and relevant statements and formulas in the two passed complex dependencies were read. Their topology and full-complex comparison were not reopened.

## The degree-dependent constant

Put \(N=r/2\), and let \(q_{ab}\) count complex lines with pair holonomy \((a,b)\). The fixed complex block has dimension \(q_{00}\), so the ordered real fixed space has dimension \(2q_{00}\). The passed divisibility statements give
\[
8\mid N,\qquad 2\mid q_{ab},\qquad
4\mid q_{00}+q_{01}.
\tag{1}
\]
The last expression is the complex negative weight of \(\beta=t+g\).

With \(y=e^{2\pi iz}\), the product normalization in [Berwick-Evans–Tripathy, equation (54)](https://arxiv.org/html/1908.02868#S6.SS2) has linear term \(2\pi iz\) and is
\[
f(z)=(y^{1/2}-y^{-1/2})\prod_{n>0}
\frac{(1-q^ny)(1-q^ny^{-1})}{(1-q^n)^2}
=i\frac{\theta_1(z)}{\eta^3}.
\tag{2}
\]
The product formula, rather than the source's differently normalized exponential-series notation for its coordinate, is what fixes the constant used here.

The passed theta calculation supplies the sign \((-1)^k\), the cancelling holonomy exponential, and the residual theta phase \(i^{q_{01}}\). In the partial zero section only \(N-q_{00}\) Euler factors are evaluated. Thus (2) supplies the additional factor
\[
i^{N-q_{00}}=(-1)^{q_{00}/2}.
\]
Meanwhile (1) gives
\[
i^{q_{01}}=(-1)^{q_{01}/2}=(-1)^{q_{00}/2}.
\]
Their product is one. Consequently, in the induced complex suspension frame, the corrected partial value has phase
\[
(-1)^{k(g,h)}.
\tag{3}
\]
The common sign ambiguity from simultaneously reversing the invariant differential convention also has no residual effect here: \(N-q_{00}\) is even. This calculation assumes the zero-block suspension uses the same derivative normalization as (2), as stipulated in the correction message.

The old correction \(\chi(\beta,u)=|\beta u|/4\pmod2\) would be appropriate for a different bare-theta frame convention, but cannot be retained in addition to (2). It has polarization
\[
\chi(\beta,u+v)+\chi(\beta,u)+\chi(\beta,v)
=\frac{|\beta uv|}{2}\pmod2.
\tag{4}
\]
This can be nonzero. For the length-16 code obtained by repeating each coordinate of \(\operatorname{RM}(1,3)\) twice, take \(\beta=x_1,u=x_2,v=x_3\). The triple intersection has size two, so (4) equals one. In paired coordinates the required row polarization is also one for this triple. Adding the old correction to the corrected phase would cancel it and give an incorrect row.

## The permutation determinant

Fix the convention that \(\pi(i)\) is the new position of old coordinate \(i\). Let
\[
q_\pi(z)=\sum_{i<j,\ \pi(i)>\pi(j)}z_i z_j\pmod2.
\]
The determinant of the induced permutation of the selected coordinates \(\operatorname{supp}z\), ordered before and after by their ambient orders, is exactly \((-1)^{q_\pi(z)}\). The fixed subspace of the pair has selected word
\[
z=(t+g)(t+h)=\beta u.
\]
Thus changing the real suspension frame contributes precisely
\[
q_\pi(\beta u).
\tag{5}
\]
This statement concerns a determinant of a real coordinate permutation, so it introduces no unspecified square root.

For the ordered Clifford form \(E(a,b)=\sum_{i>j}a_i b_j\), let \(E_\pi\) denote its expression after applying \(\pi\). Directly,
\[
E_\pi(a,b)+E(a,b)
=q_\pi(a+b)+q_\pi(a)+q_\pi(b).
\tag{6}
\]
Taking \(a=\beta u,b=\beta v\) proves that (5) changes the row polarization by exactly the required difference of ordered Clifford forms. Taking \(a=\beta u,b=\delta u\) proves the same assertion for the fusion correction; the half-intersection term is unchanged by permutation. The gauge vanishes at \(u=0\), at \(\beta=0\), and at \(u=t+\beta\), preserving row normalization, the vacuum row, and integral weight respectively.

The gauges also compose exactly:
\[
q_{\pi\circ\sigma}(z)=q_\sigma(z)+q_\pi(\sigma z).
\]
This is the determinant-composition law on the selected coordinate space. There is no additional scalar at the level of these finite frame transitions.

## Plane reversal

Let \(S\) be the set of reversed complex planes, with character \(p\) assigned to each plane including multiplicity. A reversed plane changes the real orientation of the fixed suspension precisely when \(p(g)=p(h)=0\). Since every occurring character satisfies \(p(t)=1\), its indicator is
\[
(1+p(g))(1+p(h))=p(\beta)p(u).
\]
The total frame change is therefore
\[
\eta_S(\beta,u)=\sum_{p\in S}p(\beta)p(u).
\tag{7}
\]
Choose one real coordinate in each reversed plane; its indicator vector is a \(\gamma\) satisfying \(\eta_S(\beta,u)=\gamma\cdot(\beta u)\). Thus (7) is exactly a coordinate-functional gauge. It is symmetric bilinear and satisfies
\[
\eta_S(v,t+v)=0,
\]
term by term. Consequently it changes neither row polarization nor fusion correction nor integral weight, and it vanishes on disjoint pairs.

When the reversal preserves an already matched Spin splitting, \(\sum_{p\in S}p=0\). It then also satisfies \(\eta_S(t,u)=\eta_S(u,u)=0\): in this matched case the gauge is alternating and has \(t\) in its radical. The even number of reversals follows by evaluating that character sum at \(t\). For an initial Spin-matching adjustment, the more general symmetric coordinate-functional expression (7) is the appropriate one; the finite identities above remain valid.

Coordinate pairings can be chosen so that their ordered real basis has the fixed orientation; if a sorting permutation initially has odd sign, swapping the two members of one equal-character pair corrects its parity. Plane reversal and permutation signs should be recorded relative to that chosen oriented pairing, so the same orientation change is not counted twice.

## Local row coherence

Here \(k_J\) must mean the complex phase for the lift mapping to the restriction of the one fixed global String structure. If a cubical presentation initially constructs \(k_{J,0}\) for a different lift, its discrete-torsion correction must be included in \(k_J\). The passed matching theorem provides this lift; it is not permissible to reset to independently normalized cubical reference lifts on different subgroups.

For a rank-at-most-four subgroup \(K\) containing \(t\), the corrected local expression in the original coordinate frame is
\[
T_\beta(u)=k_J(t+\beta,t+u)
+q_\pi(\beta u)+\eta_S(\beta,u).
\tag{8}
\]
Let \(\lambda_J(u)=k_J(t,u)=k_J(u,t)\). The passed complex identities imply that this is linear and vanishes at \(t\), and that
\[
k_J(t+\beta,t+u)
=k_J(\beta,u)+\lambda_J(\beta)+\lambda_J(u).
\tag{9}
\]
In particular, unnormalized rows need not yet satisfy \(T_\beta(0)=0\); their constant term is \(\lambda_J(\beta)\). This is removed by the stated global vacuum normalization, not by a separate adjustment of each row.

Assuming the partial Thom value is intrinsically defined and restricts naturally, its vacuum row gives one global function \(\lambda(u)=T_0(u)\). Restriction to \(\langle t,u,v\rangle\) and (9) prove its additivity, and \(\lambda(t)=0\). Choose one global alternating bilinear \(A\) with \(A(t,u)=\lambda(u)\), and change the global String structure once. Under affine holonomy this contributes
\[
A(t+\beta,t+u)=A(\beta,u)+\lambda(\beta)+\lambda(u),
\]
so the normalized local rows become
\[
k_J(\beta,u)+A(\beta,u)+q_\pi(\beta u)+\eta_S(\beta,u).
\tag{10}
\]
The first two terms have the passed paired-coordinate row polarization, zero paired fusion correction, and required integral-weight value. Equations (5)–(7) transport these to the original ordered Clifford formulas. Each row identity is testable on \(\langle t,\beta,u,v\rangle\); each fusion identity is testable on \(\langle t,\beta,\delta,u\rangle\). Both have rank at most four. Thus the finite local-to-global verification is sufficient once the global partial value and fixed-lift comparison have been supplied.

The extra bilinear \(B_\pi\) in the independently reconstructed explicit Clifford reference section is not a mandatory determinant factor in (8). Transporting an already specified row gives the gauge \(q_\pi(\beta u)\) by (6). Reapplying a particular reference-section algorithm after reordering also resets its basis values and produces \(B_\pi\). These are different comparison operations. An unrecorded change of local String lift would similarly add a torsion form; the fixed-lift condition preceding (8) is what prevents that mismatch here. The finite calculation alone does not establish that topological condition.

## Focused verification and scope

An exact independent binary check used the twofold \(\operatorname{RM}(1,3)\) code, one coordinate transposition, and a four-plane reversal whose character sum is zero. It checked all 4096 triples for row polarization and fusion after the gauges, plus all row-zero and integral-weight conditions. It also exhibited the nonzero polarization in (4). This was a targeted new check, not a rerun of the frozen script inventory. The general proofs are (4)–(10), rather than this finite sample.

The audit therefore passes the corrected finite formula and its gauge coherence. It rejects the original extra intersection correction under normalization (2). It does not independently certify that the partial-zero-section class lands in the claimed graded character line or that two matched complex descriptions identify the same framed class; those are the separately assigned topological and grading questions. No new canonical theorem, comparison result, or divisibility consequence is promoted by this message alone.
