# Regular tensor anomaly cancellation

Status: proved, independently reviewed, and frozen. The [sole whole-proof review](../msg/intrinsic-regular-tensor-anomaly-review-2026-10-07.md) passes all fourteen equations, the actual categorical input, and the stated scope. Author readback also passed.

An actual diagonal action can be stabilized to cancel its entire anomaly while retaining a transitive solvable action on the tensor factors. The proof includes every mixed and permutation contribution. It does not require a formula for the anomaly of a wreath product, and does not require the initial central charge to be divisible by \(24\).

## Actual action

Let \(F\) be a strongly rational holomorphic VOA of positive central charge, and \(G\le\operatorname{Aut}(F)\) a finite solvable group of order \(N\). Choose an integer \(M\ge2\) divisible by \(N\), and an integer \(a\ge7\). Define

\[
H=(C_M)^a,\qquad k=|H|=M^a,\qquad
V=\bigotimes_{x\in H}F_x,\qquad
K=G\times H.
\tag{1}
\]

Here \(G\) acts diagonally, and \(H\) acts by its regular translations on the labels \(x\). These are commuting actual VOA automorphisms, and their combined action is faithful. Indeed, for \(h\ne1\), a nonzero positive-weight state supported in \(F_x\) is sent to a state supported in the distinct factor \(F_{x+h}\), so \((g,h)\) cannot act trivially. If \(h=1\), faithfulness reduces to that of \(G\le\operatorname{Aut}(F)\). The group \(K\) is finite solvable. In the concrete application below \(N>1\), so one can and will take \(M=N\).

Finite solvable fixed-point regularity applies to these holomorphic VOAs and their intermediate tensor products; see [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5). Thus their actual twisted-module categories and anomaly classes are available. The claim is

\[
\boxed{\ \alpha(V,K)=0\in H^3(K,\mathbb C^\times).\ }
\tag{2}
\]

If extra positivity hypotheses are used in the chosen formulation of the orbifold category theorem, the concrete framed input below satisfies them directly for every group appearing in the argument.

## Tensor-product fact

For actual holomorphic VOA actions of a common finite group \(Q\), the anomaly is natural under subgroup restriction and additive under diagonal tensor product:

\[
\alpha(X^{\otimes b},Q_{\mathrm{diag}})
=b\,\alpha(X,Q).
\tag{3}
\]

This is a statement about the actual twisted-module category. [Gannon–Riesen, *Orbifolds of Pointed Vertex Operator Algebras I*, Section 6, Lemma 6.1 and the following VOA diagonal-construction paragraph](https://arxiv.org/html/2410.00809v1#S6), identify the twisted category of the diagonal tensor action with the graded Deligne product

\[
\operatorname{TwMod}_{Q}(X^{\otimes b})
\simeq
\bigoplus_{q\in Q}\operatorname{TwMod}_{q}(X)^{\boxtimes b}.
\tag{4}
\]

In the holomorphic case there is one simple twisted object in each degree. If chosen multiplication intertwiners have associator cocycle \(\alpha\), their tensor products have associator cocycle \(\alpha^b\), because associativity in a Deligne product is componentwise. This proves (3). Restricting to degrees in a subgroup restricts this same cocycle. Although Lemma 6.1(b) is stated for a normal subgroup, restriction to any subgroup gives the needed crossed category directly: retain only its degrees and its own action, whose conjugations preserve those degrees. In particular, the diagonal subgroup need not be normal. The holomorphic identification with \(\operatorname{Vec}_{Q}^{\alpha}\) is the actual orbifold theorem in the same paper, Section 3.1.

Only these operations on independent tensor factors are used below. No assertion about the unknown cocycle on the full permutation semidirect product is made.

## Detection lemma

For any discrete group \(G\) and any groups \(H_1,\ldots,H_a\), the coordinate subgroups

\[
G\times H_S,\qquad
H_S=\prod_{i\in S}H_i,\qquad |S|\le3,
\tag{5}
\]

jointly detect \(H^3(G\times\prod_iH_i,\mathbb C^\times)\), with trivial coefficients.

To prove this including all torsion contributions, let \(C(Q)\) denote the normalized integral chains of the simplicial classifying space \(BQ\). There is one vertex, and the degree-one boundary is zero, so there is a natural chain decomposition

\[
C(Q)=\mathbb Z[0]\oplus\overline C(Q),
\qquad \overline C(Q)_0=0.
\tag{6}
\]

The first summand is the image of the trivial subgroup. The tensor chain complex consequently splits as

\[
C(G)\otimes\bigotimes_{i=1}^a C(H_i)
=\bigoplus_{S\subseteq[a]}D_S,
\qquad
D_S=C(G)\otimes\bigotimes_{i\in S}\overline C(H_i),
\tag{7}
\]

where each omitted factor is \(\mathbb Z[0]\). The differential preserves this direct sum. The complex \(D_S\) starts in degree \(|S|\), and therefore contributes no degree-three homology if \(|S|>3\).

The natural Eilenberg–Zilber chain equivalence identifies the homology of (7) with the integral homology of \(G\times\prod_iH_i\). It respects coordinate inclusions. For a given \(S\), the coordinate tensor complex is \(\bigoplus_{T\subseteq S}D_T\), so the image of \(H_3(G\times H_S;\mathbb Z)\) contains the entire contribution \(H_3(D_S)\). It follows that

\[
H_3\!\left(G\times\prod_iH_i;\mathbb Z\right)
=\sum_{|S|\le3}
\operatorname{im}\!\left[
H_3(G\times H_S;\mathbb Z)
\longrightarrow
H_3\!\left(G\times\prod_iH_i;\mathbb Z\right)
\right].
\tag{8}
\]

Since \(\mathbb C^\times\) is divisible and hence an injective abelian group, the universal coefficient theorem naturally identifies \(H^3(-,\mathbb C^\times)\) with \(\operatorname{Hom}(H_3(-;\mathbb Z),\mathbb C^\times)\). Equation (8) proves the detection statement. This chain proof does not discard any Künneth \(\operatorname{Tor}\) term.

## Full cancellation

Set \(\beta=\alpha(V,K)\). For \(S\subseteq[a]\) with \(s=|S|\le3\), the regular \(H\)-set decomposes under \(H_S\) into \(M^{a-s}\) cosets. Each coset carries the same regular \(H_S\)-action and the same diagonal \(G\)-action. Hence the restricted actual VOA action is a diagonal tensor product of \(M^{a-s}\) identical actions:

\[
\operatorname{Res}^{G\times H}_{G\times H_S}\beta
=M^{a-s}\,\beta_S,
\qquad
\beta_S=\alpha\!\left(F^{\otimes M^s},G\times H_S\right).
\tag{9}
\]

For any finite group \(Q\), its order kills \(H^j(Q,\mathbb C^\times)\) for \(j>0\): restrict to the trivial subgroup and apply corestriction, whose composite is multiplication by \(|Q|\). In the present case,

\[
|G\times H_S|=NM^s
\ \mid\ M^{s+1}
\ \mid\ M^{a-s},
\qquad
a\ge7,\quad s\le3.
\tag{10}
\]

Thus every restriction in (9) vanishes. The detection lemma proves (2). In particular, mixed classes between \(G\) and \(H\), classes involving several \(H\) coordinates, and the ordinary permutation anomaly all vanish together. Increasing \(a\) supplies arbitrarily large \(k\) without changing the argument.

## Framed input

The [actual tensor-code base](../msg/modular-tensor-code-transitive-framed-base-2026-10-07.md) supplies a strongly rational holomorphic \(F\), a finite \(2\)-group \(G\), and a conformal Ising frame of length \(R\), with

\[
F_1=0,\qquad
F_2=\operatorname{span}\{e_1,\ldots,e_R\},\qquad
G\text{ transitive on }\{e_1,\ldots,e_R\}.
\tag{11}
\]

For its fixed parameter \(m=9\), the base has \(c_F=2^{13}=8192\), \(R=2^{14}\), and \(|G|=2^{1486}\).

The same construction proves a uniform bound for the actual nontrivial twisted modules:

\[
\rho(F(g))\ge\frac12\qquad(1\ne g\in G).
\tag{12}
\]

Here is the precise source verification needed for that bound. The code construction has a kernel \(E=L^*\) and pointed module group \(D^{32}\), with \(L=L^\perp\). For \(1\ne g\in E\), [Yamauchi, Section 3.1 and Theorem 3.2](https://arxiv.org/pdf/math/0211255v3), constructs the actual twisted induction whose restriction is \(\bigoplus_{\ell\in L}M_{x+\ell}\). Nondegenerate monodromy identifies \(D^{32}/L\) with \(E\); a nonidentity character therefore gives a coset without the vacuum. Every summand has weight at least \(1/2\). The inducing stabilizer is trivial, so each summand occurs once.

For \(g\notin E\), the frame permutation is a nonzero regular translation, consisting of \(R/2\) transpositions. [Barron–Dong–Mason, *Twisted sectors for tensor product vertex operator algebras associated to permutation groups*, Theorem 6.4(3) and the proof of Theorem 3.9](https://arxiv.org/pdf/math/9803118v2), classify the permutation-twisted Ising-frame modules and give the contribution \((\ell-\ell^{-1})/48\) from a cycle of length \(\ell\). Each transposition contributes \(1/32\), hence the lower bound \(R/64\). This remains valid when the actual automorphism has larger order than its frame permutation: restriction to the frame, split into spectral congruence classes, is an admissible twisted-frame module. These arguments prove (12) without assuming that all twisted modules are unitary.

## Low-weight control

Take the action (1) on this concrete base. Every element \((g,h)\) preserves the tensor-product Ising frame. If \(h\ne1\), regular translation moves every factor label, so every cycle on the \(kR\) frame axes has length at least two. A cycle of length \(\ell\ge2\) contributes at least \(\ell/64\) to the twisted ground weight. If \(h=1\) but \(g\ne1\), the twisted module is the tensor product of \(k\) copies of \(F(g)\). Consequently,

\[
\rho\!\left(V(g,h)\right)\ge
\begin{cases}
k/2,&h=1,\ g\ne1,\\[2mm]
kR/64=kc_F/32,&h\ne1.
\end{cases}
\tag{13}
\]

In particular, every nonidentity twisted module has lowest weight greater than two. These are actual frame restrictions and tensor-product modules; no phase choice in an anomaly trivialization affects the bound.

Because \(F_1=0\), there are no cross terms of the form \(F_1\otimes F_1\) in \(V_2\). The regular \(H\)-action on copies, together with the transitive \(G\)-action on each frame, gives

\[
V_1=0,\qquad
V_2^K=\mathbb C\,\omega_V.
\tag{14}
\]

Thus the anomaly cancellation retains precisely the low-weight fixed space needed for the subsequent holomorphic orbifold extension. The selection and reconstruction of that extension remain a separate step; (2) and (13) provide its full anomaly and low-weight input.

## Scope

The construction applies before cubing \(F\): its central charge need only be that of the actual holomorphic input. For \(M=N=2^{1486}\) and \(a=7\), the stabilized central charge is \(2^{10415}\). This note does not claim a general formula expressing a wreath anomaly as a seed term plus a permutation term. It instead proves that every possible contribution to the actual class vanishes for the specified action.
