# Boundary index obstruction for the genus-three moment

Research date: 2026-10-28. Ordinary intersection theory and Riemann–Roch applied to the vacuum conformal-block bundle do not prove the selected genus-three integrality. There is a precise obstruction: at fixed central charge, that bundle, its ordinary jet bundles, and the Koszul classes of its vacuum sections have the same \(K\)-theory class for every holomorphic VOA. Their indices cannot recover the character-dependent triangle moment. Stack integration also does not turn an integral cycle into an integer degree without further hypotheses.

The [companion local calculation](boundary-normal-cone.md) identifies the actual quotient and excess-intersection geometry near three elliptic factors. It rules out obtaining the selected normalization merely by treating the triangle monomial as a transverse triple-node intersection. The results below are bounded structural obstructions, not a proof that every possible geometric index construction fails. The Lin–Pei proposition remains unresolved. New deductions have not received an independent review.

## Selected quantity

Retain the notation and actual complex form of the [genus-three calculation](genus-three-arithmetic.md):

\[
\begin{aligned}
c&=24n,&
Z_V&=\sum_{m\ge0}d_mq^{m-n},&
f_V&=\Delta^nZ_V,\\
\mathcal B_V&=\operatorname{CT}(E_2Z_V)
=d_n-24\sum_{r=1}^n\sigma_1(r)d_{n-r},&
\mathcal I_n(V)&=\frac{n^2\mathcal B_V^3}{144}.
\end{aligned}
\]

The established complex-analytic identity expresses \(\mathcal I_n(V)\) as the prescribed finite triangle Fourier functional of \(F_{V,3}\), and its integrality is equivalent to \(12\mid n d_n\). The question here is whether an existing integral geometric object has that functional as its degree or index. Replacing it with another rational characteristic-number expression would not answer the question.

## Vacuum bundle and boundary class

Let \(\mathcal L_{g,s}(V)\) denote the vacuum coinvariant line on \(\overline{\mathcal M}_{g,s}\). The dual convention gives the conformal-block line; the sign of the Hodge exponent changes under that convention and does not affect the following obstruction. For the coinvariant convention,

\[
\mathcal L_{g,s}(V)\simeq\lambda_{g,s}^{12n}.
\tag{1}
\]

Carpi–Codogni, [arXiv:2605.26972v1, §§5.3 and 6.3](https://arxiv.org/html/2605.26972v1#S6.SS3), gives the rank-one statement and identifies the line with \(\lambda^{c/2}\), including extension over the boundary. The vacuum section is extra data inside this fixed line. No unitarity is used.

Damiolini–Gibney–Tarasca, [arXiv:1910.01658v3, §5.1](https://arxiv.org/html/1910.01658v3#S5.SS1), gives rank one and first Chern class \((c/2)\lambda\) for holomorphic VOAs. In their [stable-graph formula, §§4.2–4.4](https://arxiv.org/html/1910.01658v3#S4), every edge labelled by a simple module \(W\) has the factor

\[
\frac{1-\exp\!\bigl(a_W(\psi_h+\psi_{h'})\bigr)}
{\psi_h+\psi_{h'}}.
\tag{2}
\]

For a holomorphic VOA the only simple module is \(V\), its conformal dimension is zero, and all vertex ranks are one. Thus (2) vanishes for every edge, while the graph with no edge contributes

\[
\operatorname{ch}\mathcal L_{g,s}(V)=\exp(12n\lambda_{g,s}).
\tag{3}
\]

In particular, neither the full Chern-character CohFT nor any of its ordinary tautological intersections contains a graded dimension \(d_m\). Nodal factorization sums over simple modules, not over the graded pieces \(V_m\). Descendants appearing in analytic sewing must not be substituted for extra labels in (2).

For a fixed stable graph \(\Gamma\), pullback under its clutching morphism preserves this loss of information. Its Hodge line is the tensor product of the component Hodge lines; the graph's toric contribution to the Hodge bundle is constant and has trivial determinant as a line-bundle class. Consequently the pullback of (1) depends on \(n\) and \(\Gamma\), but not on the character.

## Obstruction for an ordinary index

**Proposition.** Fix \(n\), a proper smooth Deligne–Mumford stack \(X\) over \(\mathbb C\), and fixed morphisms from \(X\) to stacks of stable curves. Consider a perfect complex \(\mathcal K(V)\) whose class is formed by a fixed finite recipe, with integer multiplicities independent of \(V\), using sums, tensor products, duals, exterior powers, fixed proper pushforwards, and fixed derived pullbacks from:

* vacuum coinvariant lines of a central-charge-\(24n\) holomorphic VOA;
* fixed geometric vector bundles;
* Koszul complexes of sections of bundles whose \(K\)-classes are formed by those operations.

Then \([\mathcal K(V)]\in K_0(X)\), and therefore \(\chi(X,\mathcal K(V))\), is independent of \(V\). The same holds for ordinary characteristic-number constructions from this data.

**Proof.** Replace every vacuum line by (1). All the listed operations are operations on \(K\)-classes. If \(s\) is a section of a vector bundle \(E\), its Koszul complex has class

\[
[K(E,s)]=\lambda_{-1}(E^\vee)
=\sum_j(-1)^j[\wedge^jE^\vee],
\tag{4}
\]

regardless of its differential and hence regardless of \(s\). This includes derived zero loci when the zero is not regular. Proper Euler characteristic is a homomorphism \(K_0(X)\to\mathbb Z\). ∎

The same argument includes ordinary principal-parts bundles: the jet filtration has associated quotients \(\operatorname{Sym}^r\Omega_X^1\otimes L\). Along a regular embedding, normal jets have corresponding quotients \(\operatorname{Sym}^rN^\vee\otimes L\). Their classes do not depend on which section is being differentiated. Applying a jet evaluation as a differential in a Koszul complex still leaves (4) unchanged.

For a nonzero vacuum section \(s_V\), its Cartier zero divisor satisfies

\[
[\operatorname{div}(s_V)]=12n\lambda.
\tag{5}
\]

Intersecting (5) with fixed boundary or tautological classes therefore cannot recover \(\mathcal I_n(V)\). The actual support of the zero divisor can vary; its total intersection class does not. A localized portion of an intersection may vary, but then one must supply that localization and account for all discarded portions. The integer index of the complete Koszul complex does not automatically identify one localized summand as an integer.

This obstruction distinguishes actual VOAs, not merely arbitrary modular sections. At \(n=1\), the already-used VOA \(V_{E_8}^{\otimes3}\) has character \(j\), while the moonshine VOA has character \(j-744\), as recalled in the [Carpi–Codogni introduction](https://arxiv.org/html/2605.26972v1#S1). Their vacuum lines are both \(\lambda^{12}\), but the inherited moment formula gives, respectively,

\[
\mathcal I_1=\frac{720^3}{144}=2592000,
\qquad
\mathcal I_1=\frac{(-24)^3}{144}=-96.
\tag{6}
\]

This pair is used only to exclude dependence on the common bundle class. It is not a new divisibility survey. The proposition does not exclude a complex built from additional finite graded state spaces, the actual OPE tensor, or a section-dependent relative boundary condition.

## Stack degree and inertia correction

An integral zero-cycle on a stack need not have integer degree. For a finite group \(G\),

\[
\deg[BG]=\frac1{|G|},
\qquad
\chi(BG,\mathcal O)=1.
\tag{7}
\]

Thus a degree and an Euler index are different even in dimension zero. Edidin, [arXiv:1205.4742v2, §4.1.1 and Theorem 4.19](https://arxiv.org/html/1205.4742v2#S4), states the weighted degree convention and the Riemann–Roch formula on the full inertia stack. The latter includes the eigenvalue-weighted restriction of the bundle and the inverse normal Euler class on every inertia component.

The finite-group case makes the missing condition explicit. For a genuine representation \(W\), the projector

\[
P_G=\frac1{|G|}\sum_{g\in G}g
\]

has image \(W^G\), so

\[
\chi(BG,W)=\dim W^G
=\frac1{|G|}\sum_{g\in G}\operatorname{Tr}(g\mid W)\in\mathbb Z.
\tag{8}
\]

The identity contribution alone is \(\dim W/|G|\); it is generally nonintegral. Consequently an argument identifying the triangle expression with only one sector or one boundary contribution would still have to show that the other terms vanish or combine integrally. The existence of (8) does not prove that claim.

At a generic ordered triple of elliptic factors the automorphism group contains \(\mu_2^3\); the central diagonal \(\mu_2\) acts trivially on the Siegel base, leaving an effective group of order four in the transverse chart. Forgetting labels introduces a separate permutation factor. These stack factors are fixed by geometry, and do not supply a VOA-dependent multiple \(n\). Rigidification or passage to a cover changes pushforward normalizations; it is not a proof that the selected \(n/2\) normalization is an integer index.

There is also no hidden character information in the vacuum line's elliptic inertia. The Hodge character at the elliptic stabilizers has order dividing \(2\), \(4\), or \(6\); raising it to \(12n\) makes that character trivial. Vacuum-line inertia corrections therefore remain functions of the fixed geometry and \(n\), as required by the proposition.

## Triangle jet and geometric normalization

The [companion calculation](boundary-normal-cone.md) keeps three different objects separate:

* the smooth marked Siegel transverse chart with coordinates \(x_{12},x_{13},x_{23}\);
* its effective sign quotient with invariant generators \(a=x_{12}^2\), \(b=x_{13}^2\), \(c=x_{23}^2\), \(d=x_{12}x_{13}x_{23}\) and relation \(d^2=abc\);
* the ordinary normal cone to the decomposable locus in the coarse quotient, whose associated graded equation is \(d^2=0\).

The coarse normal cone has generic multiplicity two. This fact concerns the cycle of the cone; it does not impose divisibility on the coefficient of its nilpotent jet generator \(d\). That coefficient is arbitrary in an invariant local function. In particular, \(d\) is itself a trivial representation of the effective sign group, so averaging over the group fixes \(d\) and gives no coefficient divisibility. The factor four in the Fourier-orbit computation is a separate consequence of an integral Fourier lattice, which is unavailable universally.

At the compact-type curve consisting of a rational component with three elliptic tails, the leading period coordinates satisfy \(x_{ij}=u_{ij}t_it_j\), with units \(u_{ij}\). Thus the triangle pulls back to a unit times \((t_1t_2t_3)^2\). The product-locus ideal pulls back to \((t_1t_2,t_1t_3,t_2t_3)\), rather than the ideal of a transverse codimension-three boundary. The companion note supplies the primary source and the full excess calculation. Its normalization data are ordinary geometric data and contain no \(d_m\).

In the labelled equivariant residual-intersection convention, the three axis contributions leave a star coefficient of \(-4\). This is an integer virtual contribution relative to those axis terms, not an effective isolated component of the zero scheme. It supplies a genuine excess-intersection calculation, but has no dependence on the partition section or \(n\), and therefore is not the selected moment.

There is a second limitation on interpreting the raw triangle coefficient as a cycle. A sign-equivariant coordinate change

\[
x'_{12}=x_{12}+\alpha x_{13}x_{23}
\]

changes the coefficient of \(x_{12}x_{13}x_{23}\) by \(-2\alpha Q_{12}\) when the original expansion contains \(Q_{12}x_{12}^2\). Thus the raw coefficient needs a choice of period chart or a prescribed jet splitting. It is not an intrinsic projection from the full third jet to a line when lower jets are nonzero.

This does not invalidate the selected scalar: its definition uses the fixed period normalization. The [triangle transformation calculation](genus-three-arithmetic.md#triangle-derivative) gives a corrected modular coefficient \(G\), and the residue calculation annihilates both \(G\) and the intermediate derivative terms. The nonzero selected moment is produced by the diagonal derivative correction. An intrinsic cycle-degree claim must reproduce that correction; merely naming the triangle stratum does not do so.

## Arithmetic boundary

The genus-one form \(f_V\) is integral, and its divisor is a legitimate arithmetic object. That observation alone cannot provide the target. For odd \(n\), the formal character \(j^n+6\) gives an integral \(f\), its ordinary divisor class, and even an integral genus-two lift, while failing the target. These [inherited countermodels](genus-geometry.md#an-integral-genus-two-countermodel-for-the-missing-bit) obstruct an inference from those arithmetic objects. They do not assert a VOA realization.

The higher-genus vacuum theorem is over \(\mathbb C\). It gives no integral model of the selected relative jet or perfect complex at two and three. In addition, the actual central-charge-72 example in the [genus-three note](genus-three-arithmetic.md#why-full-fourier-integrality-is-false) rules out obtaining that model by simply requiring the whole normalized Siegel form to be integral.

Passing to an arbitrary finite-type ring of definition does not repair this point: such a ring may invert two or three. An integral arithmetic construction needs control specifically at those primes, in a normalization compatible with the actual vacuum section and its period derivative.

## Remaining index requirement

A geometric proof would need extra data beyond the standard vacuum-bundle CohFT. One concrete sufficient interface is an actual integral class \(\kappa_V\in K_0(X)\), for a proper stack or proper-support theory, with the following two properties:

* its construction retains the finite graded state spaces and actual VOA sewing/OPE operations, rather than inserting the rational number \(\mathcal I_n(V)\) as a scalar coefficient;
* a complete index calculation identifies \(\chi(X,\kappa_V)\) with the selected finite Fourier functional, including the period correction, Heisenberg normalization, and every nonidentity inertia contribution.

The proposition shows that a class assembled only from the vacuum line and ordinary section Koszul complexes cannot serve this purpose. The local calculation shows that the missing class is not supplied merely by the product-locus fundamental cycle or its multiplicity two. Neither obstruction excludes an index from a finite graded complex or a secondary relative invariant, but neither known construction above produces it.

The same distinction applies to a fractional finite-energy determinant: the ordinary vacuum line has exponent \(12n\) and forgets \(d_n\). It supplies no canonical twelfth root of a determinant whose rotation character is \(n d_n\). Any claimed root or descent must be constructed from the additional graded data; it cannot be inferred from (1) or from the existence of integer vacuum-line Euler characteristics.
