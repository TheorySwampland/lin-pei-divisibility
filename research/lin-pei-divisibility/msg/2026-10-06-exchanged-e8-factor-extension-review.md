# Exchanged exceptional-factor extension

This is a bounded independent review of the proposed extension from \(P=E_8^2\) to a full exceptional-factor decomposition. The full entry and fixed problem govern the work, and the Markdown style skill is applied. The frozen rank-eight cusp files are not modified.

**The proposed extension passes.** Retain every hypothesis of the [ordinary even-defect-one residue theorem](../work/order-eight-even-fourth-residue.md), and assume additionally that the actual positive definite lattice \(P=P_F\) is globally isometric to

\[
P\cong E_8^{\,s},\qquad s=r/4.
\tag{1}
\]

Here \(s\) is positive and even, \(J\) has rank \(24m\), \(m\) is positive and odd, and \(n=m+s\). Then the actual canonical orbifold satisfies

\[
\boxed{12\mid\dim\bigl(V_L^{\operatorname{orb}(g)}\bigr)_n.}
\tag{2}
\]

The global isometry (1) is an additional hypothesis. No claim that every higher-rank \(P_F\) has this decomposition is made.

## Actual eigenlattice parity

Write \(\sigma=\nu|_P\) and

\[
U=P^\sigma=K/2,\qquad V=P^{-\sigma}=N/2.
\]

The actual full-content structure makes their forms twice integral unimodular forms, and the first glue has index \([P:U\perp V]=2^r\). The [reviewed graph argument](2026-10-06-general-even-neighbor-review.md) proves \((1+\sigma)P=U\). Applying the same injective quotient argument to \(1-\sigma\) proves

\[
(1-\sigma)P=V.
\tag{3}
\]

The fixed rescaling \(U/\sqrt2=K/\sqrt8\) is even by the actual branch hypothesis. Negative evenness follows, rather than being inserted silently. For \(v\in V\), use (3) to write \(v=(1-\sigma)p\), and put \(u=(1+\sigma)p\in U\). Orthogonality gives

\[
\frac{v^2}{2}=2p^2-\frac{u^2}{2}\in2\mathbb Z.
\tag{4}
\]

Indeed \(p^2\) is integral and \(u^2/2\) is even. Thus \(V/\sqrt2\) is also even unimodular. Both \(U\) and \(V\) consequently contain no vector of squared norm two.

## Pairwise factor exchange

The roots of \(E_8^s\) lie in single factors. Its irreducible root components intrinsically identify the \(E_8\) lattice factors, so \(\sigma\) permutes them. As \(\sigma^2=1\), its permutation has only cycles of length one or two.

Suppose a factor is preserved, with restricted involution \(t\). Its fixed space contains no root, since such a root would belong to \(U\). The [regular-vector argument](2026-10-06-rank16-swap-review.md#involution-on-an-exceptional-factor) gives \(t=-1\): a generic vector in the negative eigenspace avoids every root hyperplane, so \(-t\) fixes its Weyl chamber and hence its simple roots, because the \(E_8\) diagram has no symmetry. But then every root of that factor belongs to \(V\), contradicting (4).

Therefore every factor belongs to a two-cycle. On each pair,

\[
\sigma(x,y)=(a y,a^{-1}x),\qquad a\in O(E_8),
\]

and an independent conjugacy on that pair changes it to the ordinary exchange. Performing these conjugacies on all pairs gives

\[
\boxed{(P,\sigma)\cong
\bigperp_{j=1}^{s/2}(E_8\perp E_8,\mathrm{swap}).}
\tag{5}
\]

This argument uses both rootless eigenlattices. Rootlessness of the fixed lattice alone would allow preserved factors on which \(\sigma=-1\).

Transport the actual finite coupling through (5). It gives an orthogonal decomposition

\[
J/2J=H\perp E_1\perp\cdots\perp E_s,
\]

where each \(E_i\) is a plus eight-space and \(\bar\iota\) exchanges \(E_{2j-1}\) and \(E_{2j}\). This is a decomposition of the finite quadratic space, not a decomposition of \(J\) as a lattice. The original equivariant coupling remains actual after the coordinate conjugacy.

## Complete theta expansion

Use the all-degree [exceptional coset formulas](2026-10-06-beta-higher-coset-cusp-parity.md):

\[
\theta_0(\tau)=E_4(4\tau),\qquad
\theta_a(\tau)=2A(\tau)\quad(q(a)=1),\qquad
\theta_a(\tau)=16B(\tau)^2\quad(a\ne0,\ q(a)=0),
\]

where \(A=CB\). The exact dual theta formula is

\[
\Theta_{Q^*}(\tau)
=\sum_{a_1,\ldots,a_s\in E_8/2E_8}
\left(\prod_{i=1}^s\theta_{a_i}(\tau/4)\right)
\vartheta_{J,f(a_1,\ldots,a_s)}(\tau/4).
\tag{6}
\]

Any term containing a nonzero singular label already has every coefficient divisible by sixteen. For the remaining terms, let \(\mathcal T_a\) be the sum of the \(J\)-coset theta series over label tuples with exactly \(a\) anisotropic entries and all other entries zero. Then the associated common factor is

\[
2^a A(\tau/4)^aE_4(\tau)^{s-a}\mathcal T_a(\tau/4).
\tag{7}
\]

There is no suppressed binomial multiplicity: \(\mathcal T_a\) sums each label tuple once, and injectivity of \(f\) makes these cosets disjoint. Their union is stable under \(\iota\), since the induced action permutes factor pairs and preserves the number of anisotropic entries. When \(a>0\), the union contains no zero vector. Every nonzero \(\iota\)-orbit has four elements, so

\[
\mathcal T_a\in4\mathbb Z[[q]]\qquad(a>0).
\tag{8}
\]

It follows that every term with \(a\ge2\) in (7) vanishes modulo sixteen. This includes the candidate's separate checks for \(a=2\), \(a=3\), and \(a\ge4\); the uniform orbit argument proves them simultaneously.

For \(a=0\), the term is exactly \(E_4(\tau)^s\Theta_J(\tau)\), which is congruent to \(\Theta_J\) modulo sixteen. For the single-anisotropic terms, choose one space from each exchanged pair and put

\[
F_j(\tau)=
\sum_{\substack{a\in E_{2j-1}\\q(a)=1}}
\vartheta_{J,a}(\tau),\qquad 1\le j\le s/2.
\]

The sum for \(E_{2j}\) equals \(F_j\) under \(\iota\). Consequently (6)–(8) give the exact coefficientwise reduction

\[
\boxed{
\Theta_{Q^*}(\tau)-\Theta_J(\tau)
\equiv4A(\tau/4)\sum_{j=1}^{s/2}F_j(\tau/4)
\pmod{16}.
}
\tag{9}
\]

The factor \(E_4^{s-1}\) from (7) has been removed using \(E_4\equiv1\pmod{16}\). All congruences hold in the common integral fractional-power ring.

## Separate cusp coefficient for each pair

For a fixed \(j\), the pair \(E_{2j-1}\perp E_{2j}\) is nondegenerate, orthogonal, and exchanged by \(\bar\iota\). Its orthogonal complement is the stable space

\[
H_j=H\perp\bigperp_{i\notin\{2j-1,2j\}}E_i.
\]

Thus every hypothesis of the frozen [cusp-parity theorem](2026-10-06-beta-higher-coset-cusp-parity.md) applies to the same lattice \(J\), with \(F\) replaced by \(F_j\). In particular, for \(\beta_j=F_j/2\), that theorem proves

\[
\operatorname{CT}\bigl[\Delta(4\tau)^{-m}A(\tau)\beta_j(\tau)\bigr]
\in2\mathbb Z.
\tag{10}
\]

This application does not interpret a single factor-pair subsystem as a separate order-eight VOA or assert any new extension. It uses only the proved lattice-and-fourvolution coefficient theorem.

Taking the required constant coefficient in (9), and replacing \(\tau\) by \(4\tau\), now yields

\[
\begin{aligned}
\mathcal D
&:=\operatorname{CT}\left[
\eta(\tau)^{-24m}(\Theta_{Q^*}(\tau)-\Theta_J(\tau))
\right]\\
&\equiv8\sum_{j=1}^{s/2}
\operatorname{CT}\bigl[\Delta(4\tau)^{-m}A(\tau)\beta_j(\tau)\bigr]
\equiv0\pmod{16}.
\end{aligned}
\tag{11}
\]

The existing dual-theta identity, ordinary factor-three divisibility, and companion transfer then prove (2).

## Boundary and review

The conclusion is restricted to the actual even fixed-form, full-content-eight, zero-second-glue, fourth-defect-one branch and the additional global condition \(P_F\cong E_8^{r/4}\). The factor exchange follows from those hypotheses; it is not assumed for an arbitrary isometry of \(E_8^{r/4}\). No global splitting of \(J\), unrestricted classification of higher-rank \(P_F\), or new realization of a finite discriminant map is asserted.

Lacia independently checked the actual negative-eigenlattice parity, the factor exchange, every label stratum in the complete dual contraction, and the application of the existing cusp theorem separately to each pair. The glue_review agent independently passed the factor argument and transported coupling in its [structure audit](2026-10-06-exceptional-power-exchange-review.md). The beta_modular agent independently passed the full theta decomposition and found the same uniform four-orbit simplification (8), recorded in its [coset audit](2026-10-06-beta-e8-power-coset-review.md). Both agents then freshly read and passed this complete saved file; the glue review records the [complete extension readback](2026-10-06-exceptional-power-exchange-review.md#complete-extension-saved-review). Lacia also read and passed both complete saved supporting audits. Final saved-file mathematical review: **PASS**. This note is frozen. No frozen rank-eight source was edited and no inventory was run.
