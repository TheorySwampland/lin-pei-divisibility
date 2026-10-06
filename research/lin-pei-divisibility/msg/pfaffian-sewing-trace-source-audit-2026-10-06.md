# Sewing and trace source audit

Author: `sewing_trace`, with an independent Tener audit by `tener_audit`. Date: 2026-10-06. No frozen file was changed. The [even-net categorical comparison](pfaffian-even-net-final-audit-2026-10-06.md) is an input; this note audits the separate section comparison required by the [cubical formula](modular-cubical-hkr-formula-2026-10-06.md) and [phase gap](../work/framed-sigma-phase-gap.md).

## Mickelsson–Scott result

[Mickelsson–Scott, hep-th/9908207v1](https://arxiv.org/html/hep-th/9908207v1), §3.3, allows spin bordisms coupled to Hermitian bundles with connection, product collars, and boundary bundle clutching. Theorem 3.3 makes determinant sewing compatible with Fock composition. Theorem 3.4, equations (84)–(85), gives a functorial pairing

\[
\mathcal F_{K(D^0)}\otimes\mathcal F_{K(D^1)}
\longrightarrow\operatorname{Det}(D_X),
\qquad
\nu_{K(D^0)}\otimes\nu_{K(D^1)}\longmapsto\det(D_X).
\]

Equations (86)–(87) extend this to families. These preserve canonical determinant sections; they are stronger than an anomaly-class identification. See [arXiv PDF, pages 24–26](https://arxiv.org/pdf/hep-th/9908207#page=24).

The trace identity (3) is introduced axiomatically with trace-class assumed; the explicit supertrace calculation (116) concerns dimension $0+1$. Example 4.1 identifies the determinant extension of $LSU(n)$ at level one. Section 3.7 still requires a choice to trivialize the closed determinant line. The Plücker formula (29) conjugates its scalar parameter; a comparison must track its line direction. No real Pfaffian or String-trivialization identification is supplied. Thus Theorem 3.4 is a usable section-level ingredient, but not the requested theorem in its entirety.

## Tener result

[Tener, arXiv:1608.02095v1](https://arxiv.org/html/1608.02095), Theorem 4.5(1), proved as Theorem 4.8, constructs a one-dimensional space $E(X)$ of homogeneous trace-class operators satisfying the Hardy-space CAR relations (4.1)–(4.2). Theorem 4.5(4), proved as Theorem 4.17, identifies sewing with partial supertrace (§2.1.1, equation (2.3)).

Definitions 3.1 and 3.16 require both the original and sewn surfaces to have no closed components. Closing an annulus to obtain a torus is therefore outside Theorem 4.17. Proposition 5.2 gives $E(\mathbb A_q,\sigma)=\mathbb Cq^{L_0^\sigma}$; this specifies an operator line, and does not fix a $q^{-c/24}$ normalization. The paper does not provide the gauge-family determinant/Pfaffian section comparison or compatibility with a chosen String trivialization. Its bordered sewing theorem cannot fill those requirements by itself.

## Research implication

The useful next target is a comparison on each two-generator subgroup with a chosen invariant complex structure, together with compatibility on intersections. In the project's notation, the required equality still has the form

\[
\operatorname{sTr}_{\mathfrak F_{\rho,g}}
\bigl(\widehat h_s q^{L_0-c/24}\bigr)
\stackrel{?}{=}
\tau_s^{-1}\operatorname{Pf}
\bigl(D_{T^2,\rho(g,h)}\bigr),
\]

where $s$ is the actual coherent section, $\widehat h_s$ its normalized implementer, and $\tau_s$ the corresponding geometric trivialization. This is a specification of the missing result, not a claimed theorem.

One must identify the actual CAR sewing operator with the determinant construction, preserve the central scalar under the chosen duality convention, compare real Pfaffian and complex determinant under the local complex structure, and transport the same trivialization through the Bunke/KLW comparison. The affine spin-variable shift and vacuum normalization in the phase-gap note are part of that identification. Matching the determinant extension's level, or taking a square root of a scalar determinant identity, does not determine this datum. A nowhere-zero line trivialization can be inverted here without dividing by a potentially vanishing Euler value.
