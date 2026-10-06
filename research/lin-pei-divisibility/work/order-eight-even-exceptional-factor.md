# Even defect one with exceptional fixed factor

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this result, and the Markdown style skill is applied. This note proves the ordinary even-defect-one residue when the actual lattice \(P_F\) is an orthogonal sum of \(E_8\) factors. The action on those factors is derived from the actual hypotheses. The proof then applies the [lattice cusp lemma](order-eight-even-rank-eight.md) to each exchanged pair.

## Result

Let \(L\) be positive definite even unimodular of rank \(24n\), with \(n\) a positive odd integer. Let \(\nu\in O(L)\) have order eight, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in(L^\nu)\otimes\mathbb Q,
\]

have actual order eight and type zero, where \(\widehat\nu\) is a standard lift. Put

\[
K=L^\nu\ne0,\qquad N=L\cap\ker(\nu+1),\qquad
F=L^{\nu^2},\qquad Q=L^{\nu^4},
\qquad r=\operatorname{rank}K.
\]

Assume that \(K\) and \(N\) both have full bilinear pairing content eight, that the second glue excess

\[
e=\log_2|Q^*/Q|-4r
\]

is zero, that the scalar fourth-twisted defect is \(D_4=1\), and that \(K/\sqrt8\) is even. These are the complete hypotheses of the [ordinary-lattice residue theorem](order-eight-even-fourth-residue.md). They give \(F=2P_F\), with \(P_F\) even unimodular of rank \(2r\), and \(8\mid r\).

Assume additionally the global lattice isometry

\[
\boxed{P_F\cong E_8^{\,s},\qquad s=r/4.}
\tag{1}
\]

Then, for the actual canonical holomorphic orbifold,

\[
\boxed{12\mid\dim\left(V_L^{\operatorname{orb}(g)}\right)_n.}
\tag{2}
\]

Here \(s\) is positive and even, and \(m=n-s\) is a positive odd integer. The factor exchange needed below follows from the hypotheses; it is not an additional assumption on \(g\). The global decomposition (1) is retained throughout, and is not asserted for every higher-rank \(P_F\).

## Actual coupling

Write \(P=P_F\), and put

\[
A=L\cap\ker(\nu^2+1),\qquad J=A+2A^*.
\]

The residue theorem proves that \(J\) is even unimodular of rank \(24m\), and \(\iota=\nu|_J\) satisfies \(\iota^2=-1\). The action on \(P\) is an involution \(\sigma\). The [finite-coupling theorem](../msg/2026-10-06-even-fourth-finite-coupling.md) gives

\[
J/2J=H\perp E,
\qquad
f:P/2P\xrightarrow{\sim}E,
\qquad f\bar\sigma=\bar\iota f,
\tag{3}
\]

where \(f\) preserves the finite quadratic form \(q(\bar x)=x^2/2\bmod2\). Both \(H\) and \(E\) are stable. The exact dual is

\[
Q^*=\{(x/2,y/2):x\in P,\ y\in J,\ \bar y=f(\bar x)\}.
\tag{4}
\]

The [completed companion transfer](order-eight-even-companion.md) and [dual-theta identity](../msg/2026-10-06-arithmetic-even-dual-theta-gate.md) reduce (2) to

\[
\mathcal D:=\operatorname{CT}\left[
\eta(\tau)^{-24m}
\bigl(\Theta_{Q^*}(\tau)-\Theta_J(\tau)\bigr)
\right]\equiv0\pmod{16}.
\tag{5}
\]

The factor three required in the ordinary-lattice residue is already supplied by ordinary lattice divisibility. The proof will establish (5) from the actual coupling (3)–(4).

## Eigenlattice parity

Let

\[
U=P^\sigma=K/2,\qquad V=P^{-\sigma}=N/2.
\]

The [full-content structure](order-eight-fixed-lattice.md#first-discriminant-glue) makes both forms twice integral unimodular forms of rank \(r\). Since \(P\) is unimodular,

\[
[P:U\perp V]=2^r.
\]

The map

\[
P/(U\perp V)\longrightarrow V/2V,
\qquad [p]\longmapsto(1-\sigma)p\bmod2V
\]

is injective: if \((1-\sigma)p=2v\), then \(p-v\in U\). Its source and target both have order \(2^r\), so it is onto. The image of \(1-\sigma\) already contains \(2V\), hence

\[
(1-\sigma)P=V.
\tag{6}
\]

The fixed rescaling \(U/\sqrt2=K/\sqrt8\) is even. For \(v\in V\), choose \(p\in P\) as in (6), and set \(u=(1+\sigma)p\in U\). Then

\[
u^2+v^2=4p^2,
\qquad
\frac{v^2}{2}=2p^2-\frac{u^2}{2}\in2\mathbb Z.
\tag{7}
\]

Thus \(V/\sqrt2\) is even as well. Both \(U\) and \(V\) have minimum squared norm at least four, so neither contains a root. Negative rootlessness is a consequence of the actual first glue and fixed parity.

## Factor exchange

The roots of \(E_8^s\) lie in individual factors, and its irreducible root components intrinsically identify those factors. The involution \(\sigma\) therefore permutes them in cycles of length one or two.

Suppose one factor is preserved, with restricted involution \(t\). Its fixed space contains no root, because such a root would lie in \(U\). A generic vector in the negative eigenspace of \(t\) avoids every root hyperplane: otherwise a root would be perpendicular to the entire negative eigenspace and would be fixed by \(t\). The root automorphism \(-t\) fixes that regular vector and hence its Weyl chamber. It permutes the chamber's simple roots, but the \(E_8\) diagram has no nonidentity symmetry. Thus \(-t=1\), and \(t=-1\). Every root of the preserved factor would then lie in \(V\), contradicting (7).

All factors therefore occur in exchanged pairs. On each pair the action is

\[
\sigma(x,y)=(a y,a^{-1}x),\qquad a\in O(E_8).
\]

Conjugating on that pair by \((x,y)\mapsto(a^{-1}x,y)\) gives the ordinary swap. The pairs are disjoint, so these conjugacies can be performed simultaneously:

\[
\boxed{(P,\sigma)\cong
\bigperp_{j=1}^{s/2}(E_8\perp E_8,\mathrm{swap}).}
\tag{8}
\]

Transporting the actual map \(f\) through this lattice isometry gives

\[
J/2J=H\perp E_1\perp\cdots\perp E_s,
\tag{9}
\]

where every \(E_i\) is a plus eight-space and \(\bar\iota\) exchanges \(E_{2j-1},E_{2j}\). This is a finite quadratic decomposition. It imposes no global splitting of \(J\) and introduces no new discriminant extension.

## Coset contraction

Put \(q=e^{2\pi i\tau}\), and use the [full coset formulas](order-eight-even-rank-eight.md#full-coset-theta-series)

\[
B(\tau)=\vartheta_2(2\tau)^4/16,
\qquad C(\tau)=\vartheta_3(2\tau)^4-8B(\tau),
\qquad \mathcal A=CB.
\]

For \(a\in E_8/2E_8\), let \(\theta_a\) be the theta series of \(a+2E_8\). The exact identities are

\[
\theta_a(\tau)=
\begin{cases}
E_4(4\tau),&a=0,\\
2\mathcal A(\tau),&q(a)=1,\\
16B(\tau)^2,&a\ne0,\ q(a)=0.
\end{cases}
\tag{10}
\]

Write \(\vartheta_{J,b}(\tau)=\sum_{y\in b+2J}q^{y^2/2}\). Equation (4) becomes

\[
\Theta_{Q^*}(\tau)
=\sum_{a_1,\ldots,a_s\in E_8/2E_8}
\left(\prod_{i=1}^s\theta_{a_i}(\tau/4)\right)
\vartheta_{J,f(a_1,\ldots,a_s)}(\tau/4).
\tag{11}
\]

A nonzero singular label supplies a factor sixteen. For the remaining terms, let \(\mathcal T_a\) sum the \(J\)-coset theta series over tuples with exactly \(a\) anisotropic entries and all other entries zero. Such tuples contribute

\[
2^a\mathcal A(\tau/4)^aE_4(\tau)^{s-a}\mathcal T_a(\tau/4).
\tag{12}
\]

Each tuple occurs once, and injectivity of \(f\) makes its coset disjoint from the others. Their union is \(\iota\)-stable, since the action permutes the factor pairs and preserves the number of anisotropic entries. For \(a>0\), it contains no zero vector. Every nonzero vector has a free four-element \(\iota\)-orbit, so \(\mathcal T_a\) is coefficientwise divisible by four. Hence every term with \(a\ge2\) in (12) vanishes modulo sixteen.

The zero-label term is \(E_4(\tau)^s\Theta_J(\tau)\), congruent to \(\Theta_J\) modulo sixteen. For each exchanged pair, put

\[
\mathcal F_j(\tau)=
\sum_{\substack{a\in E_{2j-1}\\q(a)=1}}
\vartheta_{J,a}(\tau),\qquad1\le j\le s/2.
\]

The sum on \(E_{2j}\) equals \(\mathcal F_j\) under \(\iota\). Thus \(\mathcal T_1=2\sum_j\mathcal F_j\). Using \(E_4\equiv1\pmod{16}\) in (12) yields

\[
\boxed{
\Theta_{Q^*}(\tau)-\Theta_J(\tau)
\equiv4\mathcal A(\tau/4)
\sum_{j=1}^{s/2}\mathcal F_j(\tau/4)\pmod{16}.
}
\tag{13}
\]

This is a coefficientwise congruence in the common integral fractional-power ring. The finite label specifies the full class in \(J/2J\); no extra sum over the \(H\)-component is added.

## Cusp coefficient

For each \(j\), the pair \(E_{2j-1}\perp E_{2j}\) is nondegenerate and exchanged by the actual fourvolution. Its orthogonal complement

\[
H_j=H\perp\bigperp_{i\notin\{2j-1,2j\}}E_i
\]

is stable. The [lattice cusp lemma](order-eight-even-rank-eight.md#actual-opposite-cusp) therefore applies to the same \(J\), same \(\iota\), and same positive integer \(m\), separately for every pair. It requires only the exchanged plus eight-spaces and places no further restriction on \(H_j\).

Explicitly, \(\beta_j=\mathcal F_j/2\) has integral coefficients by antipodal pairing. Its weight-\(12m\) coset expansion is

\[
\beta_j=\sum_{\substack{1\le\ell\le6m-1\\\ell\text{ odd}}}
b_{j,\ell}C^{6m-\ell}B^\ell,
\qquad b_{j,\ell}\in\mathbb Z.
\]

The cusp lemma proves \(2\mid b_{j,4m-1}\). Its [critical-coefficient calculation](order-eight-even-rank-eight.md#critical-coefficient) consequently gives

\[
\operatorname{CT}\left[
\Delta(4\tau)^{-m}\mathcal A(\tau)\beta_j(\tau)
\right]\in2\mathbb Z.
\tag{14}
\]

This is a lattice coefficient theorem applied to each pair inside \(J\). It constructs no separate VOA or orbifold for a factor pair.

Taking the constant coefficient in (13), and making the constant-coefficient-preserving substitution \(\tau\mapsto4\tau\), gives

\[
\mathcal D\equiv
8\sum_{j=1}^{s/2}
\operatorname{CT}\left[
\Delta(4\tau)^{-m}\mathcal A(\tau)\beta_j(\tau)
\right]\equiv0\pmod{16}.
\tag{15}
\]

This proves (5). The dual-theta identity, companion transfer, and ordinary-lattice residue theorem prove (2) under the additional global hypothesis (1).

## Review

The [complete initial extension](../msg/2026-10-06-exchanged-e8-factor-extension-review.md), [factor-exchange audit](../msg/2026-10-06-exceptional-power-exchange-review.md), and [independent coset audit](../msg/2026-10-06-beta-e8-power-coset-review.md) received independent full-proof and saved-file PASS. They check negative-eigenlattice parity, the derived pair exchange, every theta-label stratum, and the separate application of the established cusp theorem to each pair.

The author freshly read this complete assembled file and its cited committed cusp proof. The [new structure readback](../msg/2026-10-06-glue-exceptional-formal-readback.md) and [new full-proof review](../msg/2026-10-06-beta-exceptional-formal-review.md) then independently read and passed the entire formal file, including all fifteen equations, the complete result hypotheses, and the return to the actual VOA divisor. A further focused reviewer independently passed the same complete formal file and committed cusp theorem. The arithmetic supervisor freshly read and passed the full assembled proof and both new reviews, and the [research lead](../msg/root-higher-coset-cusp-review-2026-10-06.md) independently read and passed the complete initial extension and formal proof. No mathematical correction was requested. Local references, equation labels, display delimiters, and whitespace pass. Final saved-file review: **PASS**. This note is frozen.
