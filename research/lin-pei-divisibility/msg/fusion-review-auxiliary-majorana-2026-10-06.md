# Auxiliary Majorana bridge review

Lacia independently reviewed [the auxiliary-Majorana bridge](clifford-auxiliary-majorana-bridge-2026-10-06.md), [its component audit](pfaffian-even-net-final-audit-2026-10-06.md), and the cited comparison statements. The saved bridge was read again after incorporation of the opposite-braiding correction. A separate [bounded operator audit](fusion-algebra-auxiliary-majorana-2026-10-06.md) independently checked the localization, parity, and unitary-intertwiner argument.

**Verdict: PASS for the corrected tensor comparison and the resulting reference String lift.** The auxiliary fermion supplies an ordinary local net whose actual fixed-point extension realizes the required diagonal algebra. The localized Stringor functor is an equivalence onto its invertible twisted sectors, with both Spin endpoints and the identity map on the unitary scalar band retained. The actual framed multiplication therefore selects a Spin splitting and a coherent String trivialization. The result concerns this selected lift; it does not identify a previously prescribed splitting, a conformal rotation normalization, an affine vacuum convention, or a sigma/HKR Euler section.

One source-convention correction was necessary and is now present in the author note: the direct net comparison uses the **reverse-braided** code category. The original and reversed de-equivariantizations have the required tensor comparison through the actual singular section, without a claim that their full crossed braidings agree.

## Actual extension algebra

Write \(\mathcal F_N\) for the free-fermion VOSA and use the auxiliary factor \(\mathcal F_1\). The coordinate action commutes with parity. Its fixed vectors on the first factor are exactly the code summands with word in \(D^\perp=C\). Because \(\mathbf1\in D\), every such word is even. Consequently
\[
\bigl((\mathcal F_N\widehat\otimes\mathcal F_1)_{\mathrm{even}}\bigr)^D
=\bigl(V_C\widehat\otimes\mathcal F_1\bigr)_{\mathrm{even}}
=V_C\otimes\mathrm{Vir}_{1/2}.
\]
Faithfulness of the action on the even algebra is also correct: a nonzero coordinate sign word changes a mixed bilinear involving one changed coordinate and the auxiliary coordinate. In particular, passing to the even part does not quotient out the all-one word.

The ordinary coset indexed by \(\lambda\in D^*\) has parity \(\lambda(\mathbf1)\). The even condition therefore pairs it with the same parity in the auxiliary fermion. This gives the displayed vacuum decomposition into
\[
k_\lambda\boxtimes\psi^{\lambda(\mathbf1)}.
\]
It identifies the actual algebra, not only its object. Indeed, inside the Tannakian category \(\operatorname{Rep}(D)\), a connected commutative separable algebra is a finite transitive \(D\)-set algebra. Here its dimension is \(|D|\), so that transitive set has trivial stabilizer and is a \(D\)-torsor. Its algebra is therefore isomorphic to the regular algebra. This uses the actual commutative multiplication of the vacuum extension and explains the asserted uniqueness up to algebra isomorphism.

The source hypotheses fit this application. [Carpi–Gaudio–Hillier, Proposition 6.2](https://arxiv.org/html/2304.14263v2) identifies compact fixed points under the VOSA/net correspondence. [Gui, Theorem 6.11, Corollary 6.16, Theorem 6.18, and Example 6.19](https://arxiv.org/html/2505.03235v3) apply to the unitary Ising tensor product and its ordinary VOA extensions: they compare the actual extension algebra and tensor structure and give the needed surjective representation functor. Thus the category and algebra entering the net argument come from the specified VOA extension.

## Reverse braiding and tensor transport

[Marín-Salvador, Remark 3.30](https://arxiv.org/html/2606.03623v3) explicitly uses the braiding opposite to Gui's on the neutral representation category. This is more than a possible change to a later numerical rotation convention: the braiding participates in the module tensor product. The original unreversed crossed-category identification could therefore not be obtained by simply composing the two quoted comparison theorems.

The ordinary tensor products agree under the identification on local bounded-vector representatives \([\xi\otimes\eta]\mapsto[\xi\otimes\eta]\). The defining inner products, local actions, and reassociation maps coincide at common physical intervals. Thus no reversal of tensor-factor order is hidden in this statement. The full comparison, with exact definition references, is recorded in [the independently checked reverse-braiding repair](pfaffian-reverse-braiding-repair-2026-10-06.md).

Let
\[
\mathcal B^+=\mathcal C\boxtimes\operatorname{Ising},
\qquad
\mathcal B^-=(\mathcal B^+)^{\mathrm{rev}},
\qquad \mathcal C=\operatorname{Rep}(V_C).
\]
Reversing a braiding leaves the tensor product, associator, morphisms, and algebra multiplication unchanged. The regular algebra remains commutative: \(m c_{A,A}=m\) implies \(m c_{A,A}^{-1}=m\). The net theorem thus applies to modules over this same actual algebra in \(\mathcal B^-\).

There is no additional left/right module obstruction. If \(\beta\) denotes the reversed braiding used for the net comparison and \(r:M\otimes A\to M\) is a right action, set
\[
\mu=r\beta_{A,M}:A\otimes M\longrightarrow M.
\]
The right action induced from this left action using the same convention is \(\mu\beta_{A,M}^{-1}=r\). Thus the usual right-module presentation of de-equivariantization and the left-module presentation of the net theorem describe the same relative tensor product after this explicit conversion.

Write \(\mathcal E^+\) for the original parity de-equivariantization and \(\mathcal E^-\) for the invertible part obtained with the reversed braiding. The free-module functors restrict to unitary tensor functors
\[
F^\pm:\mathcal C_L\boxtimes\mathrm{sVec}\longrightarrow\mathcal E^\pm.
\]
The adjunction proof in [the parity review](fusion-review-parity-deequivariantization-2026-10-06.md) applies to both: the intersection \((L\times\mathbb Z/2)\cap J\) is zero, and both targets have \(2|D|\) invertible simples. Each restriction is therefore a tensor equivalence. The category \(\mathcal C_L\boxtimes\mathrm{sVec}\) is symmetric, so its reversed restricted braiding is in fact the same braiding as well.

Choose a unitary monoidal quasi-inverse \(Q^+\) of \(F^+\). Then
\[
T=F^-Q^+:\mathcal E^+\xrightarrow{\sim}\mathcal E^-,
\qquad TF^+\cong F^-
\]
is the explicit tensor comparison needed here. The displayed monoidal natural isomorphism transfers the actual \(L\)-products, not merely their cohomology class. It preserves parity and scalar arrows. It preserves degree because the relevant monodromy eigenvalues are \(\pm1\), hence equal their inverses. This comparison can depend on the chosen \(L\); the reference-lift theorem already includes that actual section among its inputs. No assertion about equality of the two crossed braidings is required.

## Actual twisted category

[Marín-Salvador, Proposition 4.14, pages 34–35](https://arxiv.org/pdf/2606.06402v2) gives the crossed tensor equivalence from unitary modules over the actual fixed-point vacuum algebra to twisted representations. Its Remark 4.9 defers general non-fusion de-equivariantization terminology, not this proposition. In the present finite category the regular algebra and module category have already been specified independently, so the proposition has exactly the required input.

For completeness, the invertible-object count has no hidden splitting issue. For a simple \(x\boxtimes a\), tensoring by \(j_\lambda\) changes its \(\mathcal C\)-label to \(x+k_\lambda\). This action is free even when \(a=\sigma\). Free-module adjunction therefore makes every such free image simple. The images with \(a=1,\psi\) have dimension one; there are \(2|D|\) of them. The remaining \(|D|\) images have dimension \(\sqrt2\), so none is invertible. Dominance exhausts all simples. Their total squared dimension is \(4|D|\), as required.

There are exactly two invertibles in each degree. The neutral nontrivial invertible is the free image of the auxiliary vector fermion. This agrees with the vector sector of the full even CAR net under the actual module comparison.

## Localized Stringor functor

Fix a cut and a transition interval \(I\) avoiding it. A smooth Spin path, constant near its endpoints, extends constantly on both sides of \(I\). Its pointwise orthogonal action preserves CAR supports and parity. On any interval \(K\) whose closure avoids the cut, extend its restriction near \(\overline K\) to a smooth Spin loop. The complementary interval provides room to close the path. Its even Fock implementer produces a normal automorphism of the even local algebra on the even vacuum space.

Different extensions act identically on the CAR generators in \(K\), hence induce identical normal maps on that local algebra. This constructs a compatible automorphism of the algebraic punctured-circle union; it does not assume a single Fock implementer for the globally discontinuous function at the cut. It is the identity on the left and the specified coordinate symmetry on the right. Its inverse is obtained from the pointwise inverse path, and
\[
\theta_p\theta_q=\theta_{pq}
\]
holds first on generators and then on every local factor.

The target is the localized-endomorphism category in [Marín-Salvador, Definition 4.1 and Proposition 4.5](https://arxiv.org/html/2606.03623v3#S4). For paths with the same Spin endpoint, \(qp^{-1}\) is a supported Spin loop. The [KLW Stringor representation, Lemma 5.4 and Theorem 5.5](https://arxiv.org/html/2308.05139#S5), gives its even local implementer. Thus it lies in the even observable algebra and intertwines \(\theta_p\) with \(\theta_q\) on the whole punctured net. The crossed-module rule is exactly
\[
U\otimes V=U\theta_p(V).
\]
The representation sends the central scalar \(z\) to the same scalar \(z\). Restricting an even unitary to the even vacuum space preserves this scalar and is faithful on each local even factor. Hence both the monoidal structure and the specified \(U(1)\) band survive the restriction. A subsequent complex-linear unitary tensor equivalence does not conjugate the scalar band.

## Spin kernel and full faithfulness

A path ending at the central element \(-1\) projects to the nontrivial supported SO loop. A full rotation in one coordinate two-plane shifts one charged fermion mode across the NS polarization, so its implementer \(U\) is odd. Parity is constant under deformation of implementable loops, establishing the same conclusion for every representative of this component.

Since the loop is trivial outside \(I\), \(U\) commutes with complementary CAR generators. Therefore \(V=U\Gamma\) is an odd unitary in the graded commutant of that complementary algebra, hence belongs to the local CAR factor by twisted duality. On even observables, \(\operatorname{Ad}(U)=\operatorname{Ad}(V)\). The odd local unitary is not itself an observable unitary, so this does not make the sector trivial.

The following argument supplies an explicit proof of its nontriviality. On the full NS Fock space \(H=H_+\oplus H_-\), the quasilocal CAR algebra \(\mathfrak F\) is irreducible. Bounded strong approximation followed by parity averaging gives
\[
\bigl(\mathfrak F^{\mathrm{even}}\bigr)''
=B(H)^{\operatorname{Ad}\Gamma}
=B(H_+)\oplus B(H_-).
\]
The even algebra therefore has no nonzero off-diagonal intertwiner between its two parity representations. Since \(U\) is odd, its restriction identifies the twisted even-vacuum representation with the odd NS representation. That is the vector sector, and the displayed commutant calculation shows it is distinct from the vacuum. Separate irreducibility of the two parity representations alone would not have been enough; this stronger calculation proves their disjointness.

It follows that the two Spin endpoints over every orthogonal endpoint produce two distinct classes. They exhaust the two invertible classes in that degree. Equivalently, one can tensor any invertible degree-\(g\) object with the inverse of a chosen path object: the result is neutral and must be either the vacuum or the vector fermion. Both possibilities have already been realized.

On each nonempty arrow set, fix one image implementer \(U_0\). Any other unitary target intertwiner is \(zU_0\) for a unique \(z\in U(1)\), because the corresponding invertible object has scalar endomorphisms. The same scalar multiplies a source arrow and maps to \(zU_0\). This proves bijectivity on the arrow torsors. Distinct Spin endpoints give distinct target classes, while distinct coordinate endpoints are separated by the faithful grading. Full faithfulness and essential surjectivity therefore hold together with the actual monoidal functor.

## Label and reference lift

The resulting equivalence is
\[
\mathscr{String}\big|_{\widetilde D}
\simeq(\mathcal E^-)^\times.
\]
Its map on connected components is consequently a **group** isomorphism
\[
\widetilde D\cong Y=(X\times\mathbb Z/2)/J
\]
over \(D\), carrying \(-1\) to \(\bar f\). This is precisely the missing group identification required in the earlier parity review, now obtained from an actual monoidal functor. The coordinate representation is faithful, so the subgroup notation \(\widetilde D\subset\operatorname{Spin}(N+1)\) already retains the external \(D\)-labels; it is equivalent to writing the fibre product with \(D\).

The actual products \(m_{\beta,\delta}\) pass through \(F^-\) to a coherent section in \((\mathcal E^-)^\times\). In a unitary realization, their norm factors are a positive real two-cocycle. The vanishing of positive-degree real cohomology of a finite group permits a positive one-cochain rescaling to make these products unitary. This changes the presentation by monoidal isomorphism and retains the coherent section class.

Transport through the equivalence first gives the homomorphic Spin section \(\widehat\rho_L\), then lifts its products to arrows in the String extension. Associativity there follows by full faithfulness from the actual associativity diagram in the target. Thus the selected Spin lift has a coherent String trivialization, rather than only a vanishing obstruction class or a cardinality match between torsors.

This conclusion uses the chosen basic String model and its central convention. As in [the finite Stringor review](fusion-review-stringor-pullback-2026-10-06.md), the equivalence is one of labelled monoidal groupoids; no continuous quasi-inverse on the full path-object spaces is asserted. All section choices relevant to the finite group occur over finite discrete sets, so they give the finite pullback String trivialization. If the basic generator is named \(-\lambda\) instead of \(\lambda\), the same fixed sign convention must be used in translating its trivialization to the standard characteristic-class model.

Finally, the stabilizer of the auxiliary coordinate is \(\operatorname{Spin}(N)\). Its supported loop implementers are even and act as the rank-\(N\) implementer tensored with the auxiliary identity under graded Fock factorization. This identifies the restricted central extension with the original one, with the same scalar band, and agrees with \(\lambda(\rho_D\oplus\mathbb R)=\lambda(\rho_D)\). No cancellation of an auxiliary Euler factor or comparison of rotation operators follows from this stabilization argument.

## Separate algebraic review

The requested bounded review of [the integral \(c_2\) primitive](clifford-c2-cochain-2026-10-06.md) is also complete: [the independent cochain review](walsh-review-c2-cochain-2026-10-06.md) is **PASS**. It verifies the cup-homotopy sign, both primitive identities, the bicharacter ambiguity, and the nonlinear three-value certificate. The companion exact checker passes, and the certificate additionally has an independent rational calculation. This result still concerns its specified cochain presentation; it does not identify that presentation's bare commutator with the spectral Euler section.
