# Parity de-equivariantization review

Lacia independently checked [the proposed categorical parity construction](clifford-parity-deequivariantization-2026-10-06.md), using the actual Clifford category and its singular fusion complement as the stated inputs.

**Verdict: PASS for the categorical construction and its coherent section.** The diagonal subgroup is Tannakian, de-equivariantization retains exactly two simple objects in every support degree, and the restriction of the free-module functor is the claimed tensor equivalence. The actual extension products supply the asserted associator trivialization. The final geometric implication is conditional on the remaining CAR comparison, as the note states. The comparison should explicitly include the Spin-label and central-band requirements below.

## Diagonal and free module

The external fermion has self-braiding and twist \(-1\). For the diagonal simple object
\[
j_\lambda=k_\lambda\boxtimes f^{\lambda(\mathbf1)},
\]
the two parity factors cancel. Thus its twist is \(+1\), and the given trivial monodromy inside \(K\) implies trivial monodromy inside \(J\). The ribbon structure here has dimension \(+1\) on every invertible simple object, so its twist quadratic form agrees with its self-braiding quadratic form. Consequently \(J\) is Tannakian, rather than merely symmetric. The character labeling \(J\cong D^*\) identifies its symmetric category with \(\operatorname{Rep}(D)\).

The dimension convention matters only in explaining this step: trivial twist alone would not identify an arbitrary symmetric ribbon category as Tannakian without its positive dimension convention. The present code category and standard \(\mathrm{sVec}\) have the required convention. The relevant pointed-category facts appear in [DGNO, Sections 2.11.5–2.11.6 and Examples 2.45 and 2.48](https://arxiv.org/html/0906.0620).

[DGNO, Theorem 4.44 and Section 4.4.7](https://arxiv.org/html/0906.0620) apply to a braided fusion category containing \(\operatorname{Rep}(D)\); nondegeneracy is not required. In particular, the transparent external fermion in \(\mathcal B=\mathcal C\boxtimes\mathrm{sVec}\) causes no problem. The regular algebra \(A\) and its free-module tensor functor therefore have the claimed meaning.

The adjunction calculation is exact. Since
\[
A\cong\bigoplus_{\lambda\in D^*}j_\lambda,
\]
the vector space \(\operatorname{Hom}_{\mathcal B}(Z,W\otimes A)\) has dimension one precisely when \([Z]-[W]\in J\), and otherwise has dimension zero. Each summand can contribute at most once because multiplication by an invertible simple label is free. In particular \(\operatorname{End}_{\mathcal E}(FZ)\cong\mathbb C\), so semisimplicity makes \(FZ\) simple. Dominance exhausts the simples, and strong monoidality makes each of them invertible. This proves the simple group
\[
Y=(X\times\mathbb Z/2)/J
\]
with its actual fusion law, not just its order.

## Degree and parity

The character of \(j_\lambda\) detected by monodromy with \(Z\) is \((-1)^{\lambda(\beta)}\), where \(\beta\) is the support of the \(X\) label. This is exactly the de-equivariantization grading of [DGNO, Proposition 4.55](https://arxiv.org/html/0906.0620). It is unchanged by adding a label from \(J\), since every such label has support zero.

The kernel of the support map on \(Y\) is
\[
(K\times\mathbb Z/2)/J\cong\mathbb Z/2.
\]
Its generator is the image \(\bar f\) of the external odd line. That image is nontrivial: \((0,1)\in J\) would require \(k_\lambda=0\), hence \(\lambda=0\), contradicting the second coordinate. The same adjunction computation shows that the external \(\mathrm{sVec}\) embeds fully faithfully under \(F\). It centralizes \(J\), so its image lies in the neutral braided category and its braiding is preserved; this is the centralizer description in [DGNO, Proposition 4.56](https://arxiv.org/html/0906.0620). Its fermion therefore still has self-braiding \(-1\), proving that the neutral component is \(\mathrm{sVec}\).

## Tensor equivalence and section

If an element of \(J\) lies in \(L\times\mathbb Z/2\), then its \(X\) component lies in \(L\cap K=0\). It must therefore have \(\lambda=0\), and its external parity component is also zero. Hence
\[
(L\times\mathbb Z/2)\cap J=0.
\]
The adjunction calculation now proves full faithfulness on \(\mathcal C_L\boxtimes\mathrm{sVec}\), including all morphism spaces after extending additively. There are \(2|D|\) simple objects on either side, so this tensor functor is essentially surjective. It preserves degree and the chosen parity object. This establishes precisely the claimed equivalence of underlying fusion categories; no claim about a product description of the crossed braiding follows or is needed.

The support isomorphism \(L\to D\) gives the group section \(\ell\). Its coherence follows from the actual nonzero multiplication maps, not from this group-theoretic fact alone. If \(F_2\) denotes the tensorator, the section products are
\[
F(M_\beta)\otimes_A F(M_\delta)
\xrightarrow{F_2}F(M_\beta\otimes M_\delta)
\xrightarrow{F(m_{\beta,\delta})}F(M_{\beta+\delta}).
\]
The monoidal-functor axioms and the given associativity of \(m\) imply the exact section associativity diagram. Thus the pulled-back associator has a specified trivialization. The same construction, together with the external fermion, gives the stated \(\mathrm{Vec}_D\boxtimes\mathrm{sVec}\) description of the underlying fusion category.

## Spin label in the remaining comparison

There is one useful clarification to the final paragraph. The invertible core of \(\mathcal E\), graded over \(D\), has **two connected components in each degree**. It is therefore not directly a \(BU(1)\)-extension of \(D\) with connected fibres of the kind used in [the finite pullback lemma](clifford-stringor-coherence-2026-10-06.md).

For the fixed orthogonal representation \(\rho_D:D\to\operatorname{SO}(N)\), the natural finite label group for the full comparison is
\[
\widehat D=\{(d,s)\in D\times\operatorname{Spin}(N):\pi(s)=\rho_D(d)\},
\]
with its exact sequence
\[
1\longrightarrow\{\pm1\}\longrightarrow\widehat D
\longrightarrow D\longrightarrow1.
\]
A full Stringor comparison must in particular identify
\[
\varphi:Y\xrightarrow{\sim}\widehat D
\]
over \(D\), sending \(\bar f\) to \((0,-1)\), and match the monoidal groupoids and their central band. Matching only the number of objects, or only the two parity choices degree by degree, does not establish this group identification.

Once such a comparison is supplied, the selected section gives an actual homomorphism
\[
\widetilde\rho(d)=\operatorname{pr}_{\operatorname{Spin}}\bigl(\varphi(\ell(d))\bigr),
\]
which is a Spin lift of \(\rho_D\). The coherent subcategory on the objects \(\ell(d)\), equivalently the pullback along this section, has a connected fibre for each \(d\). The finite pullback lemma then applies to this specified \(\widetilde\rho\) and transports the actual multiplication coherence to its String trivialization. This makes precise the note's correct claim that the comparison may select a Spin splitting, and explains why agreement with a predetermined splitting is an additional question.

The external labels should remain in this formulation even if the induced outer representation is not faithful. The finite pullback lemma already handles this point correctly. The present review does not independently certify the separate Spin-center calculation or construct \(\varphi\) from CAR operators.

## Central band

The fusion category as written is \(\mathbb C\)-linear, so its unrestricted invertible-morphism core has scalar band \(\mathbb C^\times\). The Stringor lemma uses unitary intertwiners and band \(U(1)\). A CAR comparison should therefore be stated for a unitary realization and its unitary core, with the identity map on this specified band.

This normalization does not obstruct the present section construction. In a unitary realization, choose unitary basis maps in each one-dimensional fusion space and write the actual products as scalars \(\mu_{\beta,\delta}\) times those maps. Their associativity, together with unitary associators, says that \(|\mu|\) is a positive real two-cocycle. Its logarithm has values in \(\mathbb R\), and \(H^2(D;\mathbb R)=0\) by finite-group averaging. A positive one-cochain therefore rescales the section objects so that all multiplication maps are unitary. This gives the needed unitary coherent section up to monoidal isomorphism; it does not supply the remaining CAR comparison.

The categorical result is thus sound and substantive. A labelled monoidal comparison over \(\widehat D\), preserving parity and the unitary scalar band, is the exact remaining input for the proposed String deduction. Conformal rotation and the sigma/HKR character require their further comparisons as already stated in the author note.
