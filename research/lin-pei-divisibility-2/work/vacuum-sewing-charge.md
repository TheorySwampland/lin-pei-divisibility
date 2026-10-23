# Vacuum sewing and the global charge condition

Research date: 2026-10-23. This continuation from `be338b4` reread the [entry](../ENTRY.md) in full and develops the empty-vacuum sewing alternative from [the regularity note](holomorphic-vacuum-regularity.md). It proves an all-genus strengthening of the previous genus-two vanishing and identifies why Virasoro transport, a change of pants decomposition and the rank-one block condition do not themselves force a nonzero vacuum value. The derivations below are not a separate review. The general CFT-type conclusion and Lin–Pei divisibility remain open.

## Hypothesis and deformation

Let \(H\) be the hypothetical non-CFT holomorphic completion in the preceding note. Thus \(H\) is simple, regular, self-contragredient, \(C_2\)-cofinite and nonnegatively integrally graded, with finite-dimensional grades. Its weight-zero algebra \(B=H_0\) is local Frobenius, with invariant functional \(\lambda(1)=1\), and \(\dim B>1\). The construction there supplies a socle element \(b\) and a weight-one current \(u\) satisfying

\[
b^2=0,\qquad \lambda(b)=1,\qquad
D=u_0,\qquad Db=-b,\qquad
\omega_t=\omega+tT^2b.
\tag{1}
\]

The grading operator \(L_0\) is independent of \(t\). At \(t=\tfrac12\), write \(\omega_*\), \(\beta_*\) and \(\lambda_*\) for the resulting conformal vector and invariant form. Then

\[
D\omega_*=0,\qquad L_1^*u=1,\qquad
\lambda_*(1)=0,
\qquad
\beta_*(Dx,y)+\beta_*(x,Dy)=-\beta_*(x,y).
\tag{2}
\]

For \(r=1-2t=e^{-s}\ne0\), the conformal isomorphism \(\phi_s=e^{sD}:(H,\omega)\to(H,\omega_t)\) fixes the vacuum and transports the form by

\[
\beta_t(\phi_sx,\phi_sy)=r\beta_0(x,y).
\tag{3}
\]

Every finite-grade Gram matrix and its inverse is polynomial in \(t\), including at \(r=0\). This is the established finite-grade regularity statement: the reconstructed form is polynomial, is nondegenerate for every complex \(t\), and consequently has a nonzero constant determinant. Coordinate changes for sewing are polynomial on every finite grade as well.

## Every higher-genus vacuum series vanishes

Take any connected formal sewing graph built from sphere blocks, or from sphere and ordinary vacuum-module torus blocks. Remove the common central-charge prefactors. Let \(V_0\) be the number of sphere vertices, \(V_1\) the number of torus vertices and \(E\) the number of internal edges. Its resulting genus is

\[
g=V_1+E-(V_0+V_1)+1=E-V_0+1.
\tag{4}
\]

Under (3), a sphere functional contributes a factor \(r\), because it contains one invariant vacuum functional. A torus trace functional contributes no factor. An inverse-form sewing tensor contributes \(r^{-1}\). Therefore the scalar vacuum sewing series obeys, coefficient by coefficient,

\[
\boxed{Z_{g,t}=r^{V_0-E}Z_{g,0}
=(1-2t)^{1-g}Z_{g,0}.}
\tag{5}
\]

This also covers a sphere with several pairs of punctures sewn into handles. All external vacuum insertions are fixed by \(\phi_s\).

For every fixed coefficient, the left side is regular at \(t=\tfrac12\): it is a finite contraction of the polynomial finite-grade forms, their inverses and the vertex/coordinate operators. For \(g\ge2\), the right side has a pole unless that coefficient of \(Z_{g,0}\) is zero. Hence

\[
\boxed{Z_{g,0}\equiv0\qquad(g\ge2).}
\tag{6}
\]

The conclusion holds for every such formal sewing construction, with no analytic convergence claim required. It strengthens the preceding genus-two result to every higher genus. Genus zero instead has the allowed factor \(r\), and genus one is invariant under the deformation.

## The charge is preserved by sewing

At the critical conformal vector, a sphere functional \(F_0\) has total external \(D\)-charge \(-1\), whereas an ordinary torus trace functional \(F_1\) has total charge zero:

\[
F_0\!\left(\sum_iD_i\,\cdot\right)=-F_0,
\qquad
F_1\!\left(\sum_iD_i\,\cdot\right)=0.
\tag{7}
\]

The first identity follows from (2) and the derivation property. The second is the trace of a commutator, since \(D\) commutes with the critical \(L_0\). If \(C\) is an inverse-form tensor on any sewing grade, (2) gives

\[
(D\otimes1+1\otimes D)C=-C.
\tag{8}
\]

More generally suppose each vertex of a connected graph carries a genus-\(g_v\) block of charge \(g_v-1\). Moving the internal \(D\)-actions onto the \(E\) tensors in (8) shows that the sewn block has external charge

\[
\sum_v(g_v-1)+E
=\sum_vg_v+E-V+1-1=g-1.
\tag{9}
\]

Thus every resulting marked block satisfies

\[
\boxed{\mathcal F_g\!\left(\sum_iD_i\,\cdot\right)
=(g-1)\mathcal F_g.}
\tag{10}
\]

The graph count depends only on the genus, so changing the decomposition or performing a handle slide preserves the same selection rule. At the critical conformal vector the vacuum has charge zero, and (10) kills its scalar value for \(g\ne1\). This includes the critical sphere value \(\lambda_*(1)=0\).

## Virasoro transport cannot create the missing value

Since \(D\omega_*=0\), one has \([D,L_n^*]=0\) for every \(n\). Every Virasoro descendant of the vacuum therefore has charge zero. Correlators with any number of those insertions vanish at genus \(g\ne1\) by (10). Coordinate changes and the Virasoro connection preserve this charge subspace, so derivatives with respect to the sewing or moduli parameters do not turn the zero vacuum section into a nonzero charged section.

This is an obstruction to a proposed method, not vanishing of the full marked block. For one external copy of \(H\), a nonzero block can factor through

\[
H/(D-(g-1))H.
\tag{11}
\]

The entire connection-generated vacuum subspace lies in \(\ker D\), which maps to zero in (11) when \(g\ne1\). Simplicity of the VOA does not imply that arbitrary local vertex modes act on a fixed global coinvariant quotient. If \(Da=\alpha a\), then

\[
a_n(D-\gamma)=(D-\gamma-\alpha)a_n;
\tag{12}
\]

an arbitrary charged mode changes the required charge instead of preserving the annihilating subspace. A proof through VOA cyclicity would need a new global descent statement for those modes.

## Rank one retains an invariant-form line

The tensor-categorical genus formula makes the remaining distinction explicit. Let

\[
\mathscr L=\operatorname{Hom}_H(H,H')
\tag{13}
\]

be the one-dimensional line of invariant forms. The categorical description in [Gui–Zhang III, §0.6, equation (0.21)](https://arxiv.org/html/2503.23995v3#S0.SS6) uses the actual contragredient \(H'\), together with the corresponding handle object. After identifying \(\operatorname{Rep}(H)\) with vector spaces but retaining \(\mathscr L\), the object \(H'\) and the handle object both correspond to \(\mathscr L\). Consequently a vacuum-labelled genus-\(g\) block line is

\[
\operatorname{Hom}(\mathscr L^{\otimes g},\mathscr L)
\cong\mathscr L^{\otimes(1-g)}.
\tag{14}
\]

Rescaling an invariant form by \(a\) therefore rescales a chosen genus-\(g\) generator by \(a^{1-g}\), exactly the factor in (5). Rank one does not supply an automorphism-equivariant trivialization of \(\mathscr L\). The critical form character in (2) is compatible with the block charge \(g-1\), rather than contradicted by the categorical unit having dimension one. The [volume-line note](vacuum-volume-line.md) supplies the detailed source-backed categorical and connection argument.

## What full operator products still allow

The charge rule is compatible with an actual rational non-CFT lattice VOA, so the failure of the vacuum section cannot be excluded by universal OPE or sewing identities alone. For the rank-one lattice \(L=\mathbb Z\alpha\), \((\alpha,\alpha)=2\), shift the conformal vector by \(h=\alpha/2\). The resulting integer-graded VOA has

\[
\mathrm{wt}_*(e^{n\alpha})=n(n-1),\qquad
B=\operatorname{span}(1,e^\alpha),\qquad
D e^{n\alpha}=-n e^{n\alpha}.
\tag{15}
\]

Its critical invariant functional selects momentum \(\alpha\), so \(\lambda_*(1)=0\) and \(\lambda_*(e^\alpha)\ne0\). The genus-\(g\) state \(e^{-(g-1)\alpha}\) has exactly the required charge \(g-1\) and weight \(g(g-1)\). Its marked sewing block is nonzero already in the simultaneous zero-grade handle coefficient: each handle tensor contributes total momentum \(\alpha\), leaving total momentum \(\alpha\) after the external state is included. Vacuum evaluation instead has the wrong total momentum.

The [charged-probe note](charged-vacuum-probe.md) gives the full lattice calculation, its conformal deformation to nonzero vacuum norm, and the associated quadratic weight scale. This example is an obstruction model for the proposed geometric argument, not a target counterexample: it has another irreducible module of lowest weight \(-\tfrac14\), and is not holomorphic. Replacing it by a holomorphic lattice does not repair that defect. For a unimodular lattice, integral grading forces the shift into the lattice itself; a nonzero such shift produces a negative-weight state.

## Remaining mathematical input

Nonzero one-mark genus-\(g\) blocks imply that \(D\) has eigenvalue \(g-1\) in some finite grade. The invariant form then gives eigenvalue \(-g\) in the same grade. Thus the full marked theory forces an unbounded sequence of charges even though every higher-genus vacuum amplitude vanishes. This is a concrete global constraint; it is compatible with the lattice mechanism (15).

There is also a quantitative constraint. Since \(D\) preserves every finite conformal grade and \(C_2(H)\), choose a finite homogeneous generalized eigenbasis of \(H/C_2(H)\) and lift it within the corresponding generalized eigenspaces of \(H\). Let \(Q\) bound the absolute values of their eigenvalues. The derivation identity makes generalized eigenvalues additive under vertex modes; no semisimplicity of \(D\) is required. The non-CFT difference-one spanning theorem gives a monomial of length \(k\) conformal weight at least \(k(k-1)/2\), while its generalized charge has absolute value at most \(Qk\). Thus every charge eigenvalue \(q\) occurring at weight \(r\) satisfies

\[
|q|\le\frac Q2\bigl(1+\sqrt{1+8r}\bigr).
\tag{16}
\]

The first marked state visible at genus \(g\) must consequently have weight of order at least \(g^2\). The source and exact integer bound are given in the [charged-probe note](charged-vacuum-probe.md). The nonzero zero-grade handle coefficient in (15) shows that low internal sewing grades do not supply a conflicting linear upper bound on that external weight.

The empty-vacuum route now requires input that uses holomorphicity or the original positive CFT-type conformal base beyond the universal sewing/OPE identities. An equivariant trivialization of (13), or a theorem forcing vacuum evaluation to generate the one-mark line under these broader hypotheses, would supply such input. The dimension-one block statement, Virasoro connection, arbitrary pants decomposition and full local OPE identity do not provide it. The separate finite-automorphism and current-lifting routes address additional structure and are not assumed here.

## Continuation

The [conformal-base calculation](holomorphic-charged-sewing.md) proves a **conditional strict-positivity theorem**: if the base's four-point monodromy on zero-weight external modules is unitarizable, every nonvacuum base module has strictly positive lowest weight. This is an additional hypothesis, not a consequence asserted from pseudounitarity. The same note proves that projecting every handle onto the base vacuum module gives its nonzero vacuum sewing series, while categorical separability averaging does not preserve that scalar value. These comparisons identify a nonzero base component without resolving cancellation in the unrestricted holomorphic extension.
