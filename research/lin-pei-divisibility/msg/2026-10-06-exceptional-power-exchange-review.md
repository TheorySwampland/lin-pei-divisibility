# Exceptional power exchange

This independently audits the proposed extension of the rank-sixteen exchange argument to an actual fixed lattice \(P=E_8^s\). It retains the full hypotheses of the [ordinary even-defect-one branch](../work/order-eight-even-fourth-residue.md), with the additional global lattice hypothesis \(P=P_F\cong E_8^s\). The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern the task, and the Markdown style skill is applied. No frozen rank-eight source is changed.

## Result

Put \(\sigma=\nu|_P\), and retain \(\operatorname{rk}P=2r\). The extra hypothesis gives

\[
8s=2r,\qquad s=r/4.
\]

Then \(s\) is even, and

\[
\boxed{(P,\sigma)\cong
\left(E_8^s,\ (x_1,x_2,\ldots,x_{s-1},x_s)
\longmapsto(x_2,x_1,\ldots,x_s,x_{s-1})\right).}
\tag{1}
\]

In particular

\[
P^\sigma\cong P^{-\sigma}\cong\sqrt2E_8^{s/2}.
\tag{2}
\]

The actual finite quadratic coupling therefore identifies \(J/2J\) with

\[
\boxed{J/2J=H\perp E_1\perp\cdots\perp E_s,}
\tag{3}
\]

where every \(E_i\) is a plus eight-space and \(\bar\iota\), for \(\iota=\nu|_J\), exchanges the pairs \((E_1,E_2),\ldots,(E_{s-1},E_s)\). This asserts a decomposition of the finite quadratic space only.

## Both eigensublattices are rootless

In the actual full-content branch, let

\[
U=P^\sigma=K/2,\qquad V=P^{-\sigma}=N/2.
\]

The [reviewed first-glue argument](2026-10-06-general-even-neighbor-review.md#first-glue-and-rank-modulo-two) gives

\[
[P:U\perp V]=2^r,\qquad
(1+\sigma)P=U.
\]

Applying the same argument to \(-\sigma\) gives \((1-\sigma)P=V\). Both \(U\) and \(V\) have Gram forms twice integral unimodular forms. The even-fixed-form hypothesis says that \(U/\sqrt2=K/\sqrt8\) is even.

For any \(v\in V\), choose \(p\in P\) with \(v=(1-\sigma)p\), and set \(u=(1+\sigma)p\in U\). Orthogonality of the eigenspaces gives

\[
u^2+v^2=4p^2,
\qquad
\frac{v^2}{2}=2p^2-\frac{u^2}{2}\in2\mathbb Z.
\tag{4}
\]

The last inclusion uses integrality of \(P\) and evenness of \(U/\sqrt2\). Thus \(V/\sqrt2=N/\sqrt8\) is even as well. Positive definite even integral lattices have minimum squared norm at least two, so both \(U\) and \(V\) have minimum at least four. They contain no roots. Negative rootlessness is therefore justified by the actual hypotheses; it is not an extra unproved condition on the involution.

## A preserved exceptional factor

The roots of \(E_8^s\) are exactly the vectors which are roots in one factor and zero in the others. The irreducible root components are therefore the \(s\) copies of \(E_8\), and their spans recover the lattice factors. Every lattice isometry permutes them. Since \(\sigma^2=1\), its permutation has only one- and two-cycles.

Suppose a factor were preserved, and let \(t\) be the restriction of \(\sigma\) to it. The fixed space of \(t\) contains no root, because such a root would lie in \(U\). We recall the direct argument that this forces \(t=-1\).

Write the real eigenspaces as \(U_+(t)\perp U_-(t)\). No root hyperplane can contain all of \(U_-(t)\), since a root perpendicular to \(U_-(t)\) would lie in \(U_+(t)\). A generic vector in \(U_-(t)\) therefore avoids every root hyperplane. The root automorphism \(-t\) fixes this regular vector and hence preserves its chamber. It permutes the chamber's simple roots, but the \(E_8\) Dynkin diagram has no nonidentity automorphism: its three arms at the unique trivalent vertex have distinct lengths one, two and four. Thus \(-t\) fixes the simple roots, which span the space, and \(t=-1\).

Every root of the preserved factor would now lie in the negative eigensublattice \(V\). This contradicts its rootlessness. Hence there are no preserved factors, and all factors occur in pairs. This also proves directly that \(s\) is even.

## Simultaneous conjugation

On one exchanged pair, the involution has the form

\[
\sigma(x,y)=(a y,b x),\qquad a,b\in O(E_8).
\]

Its square is the identity, so \(b=a^{-1}\). Conjugating by the integral lattice isometry \((x,y)\mapsto(a^{-1}x,y)\) changes this pair's action to the ordinary swap. The pairs are disjoint, so these conjugations can be performed simultaneously, proving (1). The diagonal and antidiagonal lattices in each pair have form twice that of \(E_8\), proving (2).

No classification of involution conjugacy classes or enumeration of root shells is needed. The generic vector in the preserved-factor argument is specifically chosen in the negative eigenspace.

## Transport of the actual coupling

Before the conjugation, the actual [finite coupling](2026-10-06-even-fourth-finite-coupling.md) is an equivariant quadratic isometry

\[
f:P/2P\xrightarrow{\sim}E\subset J/2J.
\]

If \(a_0:P\to E_8^s\) is the lattice isometry giving (1), transport this map as

\[
f'=f\circ\bar a_0^{-1}.
\]

It remains the same actual coupling in the new coordinates. In particular, if \(\sigma_0=a_0\sigma a_0^{-1}\) is the ordinary paired swap, then

\[
f'\bar\sigma_0=\bar\iota f'.
\]

The reductions of the \(s\) factors are mutually orthogonal plus eight-spaces \(E_8/2E_8\). Their images under \(f'\) define the spaces \(E_i\) in (3). Equivariance makes \(\bar\iota\) exchange them in the prescribed pairs. The complementary space \(H=E^\perp\) is stable. The restriction maps between exchanged eight-spaces are the ordinary swaps under their identifications through \(f'\), not merely an assertion about their dimensions.

This construction introduces no arbitrary finite isometry and requires no new realization of a lattice extension. The additional global hypothesis \(P\cong E_8^s\) remains explicit; it is not proved for every even unimodular \(P\) in higher rank. The classification and finite-space construction pass the independent audit. No conclusion about the remaining higher-rank coefficient follows from this note alone.

## Complete extension saved review

The glue_review agent subsequently freshly read the complete saved [conditional extension](2026-10-06-exchanged-e8-factor-extension-review.md) and its [independent theta audit](2026-10-06-beta-e8-power-coset-review.md). **Both complete derivations pass the saved-file mathematical review.** This additionally checks the theta contraction and the separate use of the frozen cusp theorem for each exchanged factor pair.

In the exact half-graph formula, a tuple with any nonzero singular \(E_8\) label has a factor sixteen. For the remaining tuples with exactly \(a>0\) anisotropic entries, the common theta factor is \(2^aA^aE_4^{s-a}\). The corresponding \(J\)-cosets are disjoint and their union is stable under the actual fourvolution, because it permutes the factor pairs and preserves each label's quadratic value. That union excludes zero. Its norm-preserving orbits all have four elements, so its theta sum is coefficientwise divisible by four. Thus every term with \(a\ge2\) vanishes modulo sixteen, with no missing support multiplicity.

The zero-label term is exactly \(E_4(\tau)^s\Theta_J(\tau)\). For one anisotropic label, the sums on the two spaces of each exchanged pair agree. These observations give exactly

\[
\Theta_{Q^*}(\tau)-\Theta_J(\tau)
\equiv4A(\tau/4)\sum_{j=1}^{s/2}F_j(\tau/4)
\pmod{16}.
\tag{5}
\]

For each pair, its orthogonal complement in \(J/2J\) is nondegenerate and stable. The same lattice \(J\), same fourvolution, and same integer \(m\) therefore satisfy every hypothesis of the frozen plus-eight-pair cusp theorem. Its signed-orbit proof imposes no restriction on the action on that complement. With \(\beta_j=F_j/2\), it proves separately that

\[
\operatorname{CT}\bigl[\Delta(4\tau)^{-m}A\beta_j\bigr]
\in2\mathbb Z.
\]

Taking the dual critical coefficient in (5) and substituting \(\tau\mapsto4\tau\) gives eight times the sum of these even integers modulo sixteen. Hence the actual dual residue is sixteen-divisible. The established dual-theta gate, ordinary factor-three divisibility, and companion transfer then give the stated \(12\mid\dim W_n\) for the actual even-defect-one branch with the additional global hypothesis \(P_F\cong E_8^{r/4}\).

No separate VOA associated with a factor pair is introduced, and no compatibility among different pair coefficients is needed beyond their actual invariant decompositions. The scope \(s=r/4\) even, \(m\) positive and odd, and \(n=m+s\) is correct. No correction was found in either reviewed source. Those source files were not edited; only this owned review was extended.
