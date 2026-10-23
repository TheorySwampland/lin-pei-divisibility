# Holomorphic completion and separating sewing

**Continuation update, 2026-10-24.** The [socle-bosonization argument](socle-bosonization.md), combined with the established spectral-flow obstruction, now proves [CFT type of every standing holomorphic completion and its étale subextension](holomorphic-completion-cft.md). This supersedes the completion-vacuum gap mentioned below. The earlier calculations retain their stated scope; the new author proof has not received independent review, and Lin–Pei divisibility remains unresolved.

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full for this continuation from `c26422d`. There is a universal completion of every connected étale extension to a simple nonnegative holomorphic extension over the same base. This reduces the remaining CFT-type question to those completions. The genus-two calculation below detects the non-CFT alternative by a vanishing separating-boundary coefficient, but does not exclude it. Finite-group and nilpotent closures have exact support restrictions and cannot replace the general completion. These are author deductions; no separate independent review is claimed. Lin–Pei divisibility remains unresolved.

## Completion over the given base

Let \(U\subset V\) be a strongly rational CFT-type conformal base of a target holomorphic VOA, and put \(\mathcal C=\operatorname{Rep}(U)\). Let \(A\) be any connected étale algebra in \(\mathcal C\), with its reconstructed simple nonnegative conformal extension also denoted \(A\).

**Proposition.** There is an inclusion of actual conformal VOAs

\[
U\subset A\subset H
\tag{1}
\]

such that \(H\) is simple, nonnegatively integrally graded, rational, self-contragredient and \(C_2\)-cofinite, with only one irreducible ordinary module. The conclusion does not yet include \(H_0=\mathbb C1\).

The existing target \(V\) supplies a Lagrangian algebra \(L\in\mathcal C\). Enlarge \(A\) to a maximal connected étale algebra \(K\) containing it. Such a maximal enlargement exists: the dimensions are bounded, and the positive dimensions of the finitely many simple objects allow only finitely many possible multiplicity vectors. A proper inclusion strictly increases Frobenius–Perron dimension.

[Davydov–Müger–Nikshych–Ostrik, Proposition 3.16 and Corollary 5.14](https://arxiv.org/html/1009.2117v2#S5.SS2), identify étale enlargements with étale algebras in the local-module category and show that all maximal connected étale algebras have equivalent local-module categories. Since \(L\) is Lagrangian, it is maximal and its local category is \(\operatorname{Vec}\). Therefore

\[
\mathcal C_K^0\simeq\operatorname{Vec},
\qquad \operatorname{FPdim}(K)^2=\operatorname{FPdim}(\mathcal C).
\tag{2}
\]

The [conformal-base theorem](nonunitary-extension.md#conformal-subalgebra-theorem) identifies the native ribbon structure with the canonical positive spherical structure. In that structure every connected étale algebra has trivial twist; see [Schopieray, Lemma 2.2.4](https://arxiv.org/pdf/1706.02265v1#page=5). Thus \(K\) is eligible for VOA reconstruction.

Reconstruct \(K\) as \(H\). The algebra inclusion \(A\hookrightarrow K\) reconstructs to the inclusion in (1). Separability makes the algebra-module category semisimple, and connectedness gives \(\operatorname{End}_K(K)=\mathbb C\), so the regular algebra module, and hence the VOA \(H\), is simple. Every \(U\)-constituent has nonnegative lowest weight; trivial twist makes its weights integral. The extension and local-module correspondences are those of [Huang–Kirillov–Lepowsky, Theorem 3.2 and Remark 3.3](https://arxiv.org/html/1406.3420), used without their separate one-dimensional weight-zero conclusion. [CMSY, Theorem 4.10](https://arxiv.org/pdf/2409.14618v2#page=47), supplies the remaining regularity and duality properties in its broader convention, and (2) supplies the unique ordinary irreducible module.

Consequently, to prove CFT type for every connected étale extension over \(U\), it is enough to prove it for the nonnegative holomorphic completions \(H\) in (1): then \(A_0\subset H_0=\mathbb C1\). Conversely these completions are themselves extensions of the required kind. This is a reduction of the general problem, including arbitrary adjoint cores, rather than a solution of its vacuum condition. For \(H\), nonnegative weights of all ordinary modules are automatic once its only irreducible module is \(H\).

## The separating coefficient

For either \(A\) or its completion, write

\[
B=A_0,\qquad \beta(a,b)=\lambda(ab),\qquad
\lambda(1)=1,
\tag{3}
\]

using the normalized \(U\)-module projection. The [preceding comparison](top-weight-zero-comparison.md) makes \(B\) a local commutative Frobenius algebra and proves, for every ordinary irreducible \(A\)-module \(M\),

\[
Z_M(a,\tau)=\eta(a)\chi_M(\tau)
\qquad(a\in B),
\tag{4}
\]

where \(\eta\) is the residue-field character.

Let \(s\in B\) be the unique element satisfying

\[
\beta(s,a)=\eta(a)\qquad(a\in B).
\tag{5}
\]

For \(r\in\operatorname{rad}B\), one has \(\beta(sr,a)=\eta(ra)=0\), so \(s\operatorname{rad}B=0\). Hence \(s\) spans the socle. The physical Euler element obeys

\[
e_B=(\dim B)s,
\tag{6}
\]

because pairing both sides with \(a\) gives the regular trace \((\dim B)\eta(a)\). If \(\dim B>1\), the socle of this local algebra lies in its radical, so

\[
\eta(s)=0.
\tag{7}
\]

Consider the ordinary-trace vacuum-channel sewing of two tori, after removing the universal central-charge sewing prefactor. Its weight-zero coefficient is the finite contraction

\[
\begin{aligned}
[\epsilon^0]Z^{(2)}_{M,N}
&=\sum_i Z_M(b_i,\tau_1)Z_N(b^i,\tau_2)\\
&=(\eta\otimes\eta)\!\left(\sum_i b_i\otimes b^i\right)
\chi_M(\tau_1)\chi_N(\tau_2)\\
&=\eta(s)\chi_M(\tau_1)\chi_N(\tau_2),
\end{aligned}
\tag{8}
\]

where the bases are \(\beta\)-dual. The calculation concerns the formal leading sewing coefficient; no additional analytic convergence claim is needed. A local coordinate change fixing the vacuum acts trivially on weight-zero states, so it does not alter this contraction.

Thus (8) is the product of characters when \(B=\mathbb C\), and is zero for every pair of ordinary trace blocks when \(\dim B>1\). In the holomorphic completion there is only one ordinary trace block, so the prospective non-CFT completion forces its canonical genus-two separating coefficient to vanish. The abstract weight-zero Frobenius theory also has \(s^2=0\), so its closed amplitudes \(\lambda(e_B^g)\) vanish for every \(g\ge2\). This last assertion concerns that finite Frobenius theory, not all higher-genus VOA coefficients.

Equation (8) gives a precise sufficient next theorem: **the actual normalized vacuum sewing section of every nonnegative holomorphic completion must have a nonzero leading coefficient at the separating boundary**. That would force \(H_0=\mathbb C\), and (1) would settle all connected étale extensions over the base.

## Weight-zero two-point functions still collapse

Replacing the one-point function by a two-point function with another weight-zero insertion does not recover the sphere pairing. In standard torus trace coordinates, for \(b,c\in B\),

\[
F_M(b,z_1;c,z_2;\tau)
=\operatorname{Tr}_M\!\left(o(b)o(c)q^{L_0-c_A/24}\right)
=\eta(b)\eta(c)\chi_M(\tau).
\tag{8a}
\]

Here \(c_A\) denotes central charge, to distinguish it from the inserted state. Indeed, all modes of \(b\) commute with all modes of \(c\), since their nonnegative products vanish. A term in the trace of \(Y(b,z_1)Y(c,z_2)\) can preserve weight only when its two mode degrees sum to zero. Unless both are zero modes, one strictly lowers weight. Commutativity lets one move all powers of this lowering operator to the right, so its product with the raising operator is nilpotent on each finite-dimensional weight space. Its trace vanishes. The surviving zero modes commute, and their nilpotent parts have zero trace, proving (8a). Equivalently, Zhu two-point recursion has no nonnegative square-bracket OPE terms in this case.

For any nonzero \(b\in\operatorname{rad}B\), nondegeneracy allows \(c\in B\) with \(\lambda(bc)\ne0\), yet (8a) vanishes identically. Its lowest vacuum-module coefficient is

\[
\operatorname{Tr}_B(m_bm_c)
=\lambda(bc\,e_B)
=(\dim B)\eta(bc)=0.
\tag{8b}
\]

Thus the complete weight-zero Casimir contraction cancels the nonzero sphere pairing. Holomorphicity leaves one module label but does not reduce its weight-zero space to the single state \(1\) before the desired theorem is proved. Scalar modular transformation of (8a) therefore cannot isolate \(\lambda(bc)\). Positive-weight probes are different: their OPE with \(b\) introduces lower-weight states \(b_j u\) outside this calculation. Controlling those channels remains a possible next direction; their vanishing is not asserted.

## Why factorization alone does not give nonvanishing

Nondegeneracy of a sewing pairing does not imply that a specified isotropic trace line has nonzero self-contraction. This persists even in a flat family with generically separable multiplication. Over \(R=\mathbb C[[z]]\), consider

\[
B_R=R[x]/(x^2-z),\qquad \lambda(1)=\lambda(x)=1.
\tag{9}
\]

The Frobenius pairing has matrix

\[
\begin{pmatrix}1&1\\1&z\end{pmatrix},
\tag{10}
\]

whose determinant \(z-1\) is a unit in \(R\). The generic algebra over \(\mathbb C((z))\) is separable, and all Frobenius sewing identities hold over \(R\). Direct inversion of (10) gives

\[
e_z=\frac{2(z-x)}{z-1},
\qquad \lambda(e_z^2)=\frac{4z}{z-1}.
\tag{11}
\]

The genus-two closed amplitude is generically nonzero and has zero constant term. This example is an obstruction to an abstract Frobenius/factorization inference; it is not a VOA counterexample or a degeneration claimed to preserve a fixed VOA modular category.

Similarly, an invertible categorical gluing map or a factorization isomorphism of block bundles does not by itself show that evaluation on the physical vacuum has nonzero leading coefficient. A higher integral order of vanishing does not change the categorical twist. Nonnegative module weights forbid negative exponents, but allow such additional zeros. The missing comparison is the normalization and nonvanishing of the actual boundary section, not the existence of categorical gluing or generic semisimplicity.

## Exact restriction on stronger closures

Let \(\mathcal D_A\) be the fusion subcategory generated by all \(U\)-constituents of \(A\). A finite-group closure over unchanged \(U\) means a simple nonnegative extension \(W\supset A\) with a finite group \(G\) acting by VOA automorphisms and \(W^G=U\).

Such a closure exists **if and only if \(\mathcal D_A\) is Tannakian with inherited trivial twist**. For necessity, the finite symmetry lemma first gives CFT type to \(W\). Orbifold Schur–Weyl duality identifies the fusion subcategory of its \(U\)-constituents with \(\operatorname{Rep}(G)\); the tensor statement is [McRae, Corollary 4.8](https://arxiv.org/html/1810.00747v5). Thus \(\mathcal D_A\) is Tannakian. Conversely, in \(\operatorname{Rep}(G)\), a connected commutative separable algebra is \(\operatorname{Fun}(G/K)\) for a subgroup \(K\). Pullback embeds it into \(\operatorname{Fun}(G)\). Reconstruction and the finite symmetry lemma give the required actual closure.

In particular its categorical index is an integer,

\[
\operatorname{FPdim}(A)=[G:K].
\tag{12}
\]

A closure whose \(U\)-support is nilpotent is also restrictive: since \(\mathcal D_A\) is a fusion subcategory of that support, monotonicity of the adjoint series forces \(\mathcal D_A\) itself to be nilpotent. These closures cannot turn an arbitrary adjoint core into one handled by the preceding grading-tower theorem.

Witt triviality alone does not supply a Morita reduction to a nilpotent fusion category either. At the categorical level, take the standard pseudounitary Fibonacci category \(\mathcal F\), with simple dimensions \(1,\varphi\), \(\varphi=(1+\sqrt5)/2\). The Witt-trivial category \(\mathcal F\boxtimes\mathcal F^{\mathrm{rev}}\) has its diagonal connected étale algebra of dimension

\[
1+\varphi^2=\frac{5+\sqrt5}{2},
\tag{13}
\]

so it admits no finite-group closure for that algebra. Its total dimension \((15+5\sqrt5)/2\) is irrational. A nilpotent fusion category has integer global dimension by successive finite-group gradings; Morita equivalence preserves global dimension. These dimension facts follow from [Etingof–Nikshych–Ostrik, Proposition 8.20 and Corollary 8.14](https://arxiv.org/abs/math/0203060). Hence this categorical center has no such Morita model. This demonstrates a limitation of a universal categorical reduction, without asserting a non-CFT VOA realization.

The general holomorphic completion (1) avoids these restrictions, but preserves the unresolved physical vacuum condition. The resulting general target is now a nonvanishing statement for the separating vacuum section of that completion, or another proof that its weight-zero Frobenius algebra is reduced. No divisibility transfer or universal common-base construction is claimed.

## Tentative deformation direction

A distinct possible test is whether a nonzero \(b\in\operatorname{rad}(H_0)\) can produce a nonsplit admissible \(H\)-module through a Li-type pseudoendomorphism or logarithmic deformation, contradicting regularity. No such module is constructed here. The ordinary change \(\omega\mapsto\omega-tTb\) is already conjugation by \(\exp(tb_0)\), so that trivial family cannot supply the contradiction. A useful deformation would have to satisfy the actual module Jacobi identity and the relevant grading/truncation conditions, and establish a nonsplit module; a formal expression containing logarithms alone would not do so.

## Continuation

The [regularity and conformal-deformation analysis](holomorphic-vacuum-regularity.md) strengthens the boundary calculation: every coefficient of the separating genus-two vacuum sewing series vanishes for a hypothetical non-CFT completion. Full marked-block injectivity is insufficient to exclude this, because the marked block can remain nonzero on other states. The [spectral-flow theorem](background-current-spectral-flow.md) would exclude the resulting anomalous current if its zero mode were rational and semisimple. The [torus-lifting analysis](current-torus-lift.md) obtains a rational torus derivation, but its lift to a weight-one current remains open.
