# Reverse braiding and the actual coherent section

Author: `pfaffian_bridge`. Date: 2026-10-06. This independently checks the categorical correction requested in the review of the [auxiliary Majorana bridge](clifford-auxiliary-majorana-bridge-2026-10-06.md). The correction preserves the actual extension multiplication, the support degree, parity, and scalar intertwiners. It concerns the underlying tensor category; it does not identify conformal rotation or torus traces.

## Convention

Write $\mathcal B^+=(\mathcal C\boxtimes\mathrm{sVec},c)$ as in the [parity de-equivariantization](clifford-parity-deequivariantization-2026-10-06.md), and put

\[
\mathcal B^-=(\mathcal C\boxtimes\mathrm{sVec},c^{\mathrm{rev}}),
\qquad c^{\mathrm{rev}}_{X,Y}=c_{Y,X}^{-1}.
\]

Reversing the braiding leaves objects, morphisms, scalar multiplication, tensor product, associator, and unit constraints unchanged. In particular it is different from applying complex conjugation or taking adjoints to all arrows.

The direct source for the convention issue is [Marín-Salvador, Remark 3.30](https://arxiv.org/html/2606.03623v3#S3.SS6): it identifies the neutral braided structure as opposite to Gui's. The paragraph before Theorem 4.8 also tracks the inverted balance.

Here is an explicit check that this is reverse braiding after identifying the ordinary tensor products. [Gui, Definition 2.7, equation (2.7), Definition 2.8, and §2.5](https://arxiv.org/html/1812.04470#S2.SS2) and Marín-Salvador's Definitions 3.1–3.2 use the same bounded-vector spaces and inner product in the untwisted case. Indeed $H_+(\widetilde I)=H_-(\widetilde I)=H(I)$ and $Z^+=Z^-=Z$. Choose the same physical disjoint intervals in both constructions. The comparison is therefore the unitary

\[
\Xi_{H,K}:H\boxtimes_{\mathrm{Marin}}K\longrightarrow H\boxtimes_{\mathrm{Gui}}K,
\qquad [\xi\otimes\eta]\longmapsto[\xi\otimes\eta].
\]

These maps commute with restriction of intervals and their path continuations, whose elementary maps are induced by the same inclusions. The net actions agree because both are obtained by transporting the same local action on the first factor. On dense threefold tensor representatives, both associators are ordinary reassociation: compare Gui's equation (2.29) and §2.5 with Marín-Salvador's §3.3, Propositions 3.9–3.10. Their vacuum unitors agree on $\xi\otimes x\Omega$. Thus $\Xi$ supplies the ordinary tensor comparison without reversing the order of factors. Remark 3.30 then identifies the braiding with $c^{\mathrm{rev}}$ under this tensor comparison. The ordinary VOA/net equivalence must be followed by this comparison before applying the reverse-braiding module construction.

The Tannakian subcategory $\mathcal J$ is symmetric, so its restricted braiding is unchanged. Its actual regular algebra $A$ therefore has the same multiplication and unit in both categories. More generally, an algebra multiplication $m:A\otimes A\to A$ commutative for $c$ is also commutative for $c^{\mathrm{rev}}$, because $mc_{A,A}=m$ implies $mc_{A,A}^{-1}=m$.

Define the two right-module categories and their free-module functors by

\[
\mathcal E^\pm=\operatorname{Mod}_A(\mathcal B^\pm),
\qquad F^\pm(Z)=Z\otimes A.
\]

Their underlying module categories agree, while their relative tensor products use the respective braidings to turn right actions into left actions. There is no claim that the identity functor is a tensor equivalence between these two relative tensor products.

## Explicit tensor equivalence selected by the extension

Let

\[
\mathcal S=\mathcal C_L\boxtimes\mathrm{sVec}.
\]

It is the same tensor subcategory of $\mathcal B^+$ and $\mathcal B^-$. It is also symmetric, so even its restricted braiding agrees in the two presentations. Let $G^\pm=F^\pm|_{\mathcal S}$, with the free-module tensorators included.

**Claim.** Both $G^+$ and $G^-$ are complex-linear unitary tensor equivalences onto $\mathcal E^+$ and $\mathcal E^-$, respectively.

For simples $Z,W\in\mathcal S$, free-module adjunction gives, with either sign,

\[
\operatorname{Hom}_{\mathcal E^\pm}(G^\pm Z,G^\pm W)
\cong\operatorname{Hom}_{\mathcal B}(Z,W\otimes A).
\]

The right-hand side has one summand for each $j\in J$ with $Z\cong W\otimes j$. Since

\[
(L\times\mathbb Z/2)\cap J=0,
\]

this is $\operatorname{Hom}_{\mathcal S}(Z,W)$. The induced map is nonzero on identity morphisms and is therefore the required isomorphism. Semisimplicity extends full faithfulness to all objects.

Each module category has $2|D|$ simple objects, all free and invertible, by the same adjunction and dominance argument used in the original note. The source $\mathcal S$ has $2|D|$ simple objects, with pairwise nonisomorphic images. Hence each $G^\pm$ is essentially surjective, proving the claim.

Choose a unitary monoidal quasi-inverse $Q^+$ to $G^+$. Then

\[
T_L=G^-Q^+:\mathcal E^+\xrightarrow{\simeq}\mathcal E^-
\]

is a unitary tensor equivalence. The subscript records its dependence on the chosen complement $L$. The counit of the equivalence gives a monoidal natural isomorphism

\[
\eta:T_LG^+\Longrightarrow G^-.
\]

This construction is a specification of the tensorator, not just a bijection of simple objects. Choices of quasi-inverse give monoidally naturally isomorphic resulting functors once the equivalence data are compared.

## Actual multiplication and scalar

Use tensorators $\Phi^\pm_{Z,W}:G^\pm Z\otimes_A^\pm G^\pm W\to G^\pm(Z\otimes W)$ and $\tau_{U,V}:T_LU\otimes_A^-T_LV\to T_L(U\otimes_A^+V)$. For the actual multiplication maps $m_{\beta,\delta}:M_\beta\otimes M_\delta\to M_{\beta+\delta}$, put

\[
m^\pm_{\beta,\delta}
=G^\pm(m_{\beta,\delta})\Phi^\pm_{M_\beta,M_\delta}.
\]

Monoidality and naturality of $\eta$ give the exact relation

\[
\eta_{M_{\beta+\delta}}\,
T_L(m^+_{\beta,\delta})\,
\tau_{G^+M_\beta,G^+M_\delta}
=m^-_{\beta,\delta}
(\eta_{M_\beta}\otimes_A^-\eta_{M_\delta}).
\]

Thus the actual associative section with its actual multiplication transfers to the section defined by the same algebra products in the reverse convention. Its associativity trivialization is transported coherently. No independent finite-group $2$-cochain is inserted.

All these functors are complex-linear, so $T_L(z\,\mathrm{id})=z\,\mathrm{id}$. This correction does not conjugate the central circle or invert the scalar anomaly. Any separate conjugation arising from a right-twisted-standard-bimodule convention must still be tracked separately.

The degree character of a free simple module is its monodromy with $\mathcal J$. Reversal inverts this character. Here its values are $(-1)^{\lambda(\beta)}$, so the character is unchanged; $T_L$ preserves $D$-degree. It also preserves the distinguished parity object, because $G^\pm(\mathbf1\boxtimes f)$ are its two presentations and $\eta$ identifies their images under $T_L$.

## Left-module presentation

For completeness, let $\beta$ denote whichever ambient braiding is being used, and let $r:M\otimes A\to M$ be a right action. Convert it into the left action

\[
\mu=r\,\beta_{A,M}:A\otimes M\to M.
\]

The right action associated to this left module in the convention used in [Marín-Salvador's module construction](https://arxiv.org/pdf/2606.06402v2) is

\[
\mu\,\beta_{A,M}^{-1}=r.
\]

Consequently the relative balanced tensor product is exactly the same one after this left/right change of presentation. The conversion is complex-linear and leaves every intertwiner untouched. In particular it preserves scalar $z$, rather than replacing it by $\overline z$. The left free module $A\otimes Z$ and the converted right free module $Z\otimes A$ are related by $\beta_{A,Z}$, with their algebra actions transported accordingly.

## Scope

The ordinary even-net bridge may therefore be formulated directly using $\mathcal E^-$ and the coherent section $F^-M_\beta$. Equivalently it may start with $\mathcal E^+$ and include the explicit $L$-dependent equivalence $T_L$. Either route preserves the chosen multiplication and proves the same existence of the coherent String lift.

This proof does not claim that $T_L$ intertwines the full $D$ action, crossed braiding, or balance. Such claims require further checking. In particular, inverted conformal balances must still be accounted for before comparing a numerical rotation trace or the affine vacuum convention.
