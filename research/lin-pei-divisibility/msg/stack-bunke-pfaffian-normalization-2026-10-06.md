# Bunke Pfaffian normalization audit

Lacia, 2026-10-06. Source audit for the modular comparison branch. The finding is that Bunke constructs a canonical geometric trivialization, but does not identify the resulting torus scalar with the independently normalized cubical theta or fermion trace.

## Source statement

[Bunke, arXiv:0909.0846v3](https://arxiv.org/pdf/0909.0846v3), §1.2, assumes a proper family of compact spin surfaces, a vertical metric and horizontal distribution, and a real geometric Spin bundle \(V\) that is fibrewise Spin-trivial. Rank \(n\geq3\) is imposed for String structures. His line is relative:

\[
\operatorname{Pf}_{\mathrm{rel}}(V)
=\operatorname{Pf}(D_V)\otimes\operatorname{Pf}(D)^{-n}.
\]

Theorem 3.4 canonically identifies this geometric line with the line transgressing \(\widehat p_1(V)/2\). It specifies the isomorphism by \(s_Q\mapsto d_Q\); Proposition 3.2 constructs \(d_Q\) by a renormalized large-mass limit of parallel transport of the normalized analytic section. Theorem 4.14 and Corollary 1.4 associate a chosen geometric String structure with a unit section:

\[
\nabla\log s_{\mathrm{str}}=2\pi i\int_{E/B}H_{\mathrm{str}}.
\]

Naturality means smooth base change. The analytic Pfaffian section \(p_{\mathrm{can}}\) on the invertible locus has, by §3.1, equations (11)–(12),

\[
\|p_{\mathrm{can}}\|=(\det\Delta^+)^{-1/4},
\qquad
\nabla\log\frac{p_{\mathrm{can}}}{\|p_{\mathrm{can}}\|}
=-\pi i\eta^1.
\]

The paper supplies no torus theta/trace evaluation or AHS comparison. Its footnotes 1 and 4 conflict concerning comparison with Freed's Pfaffian convention; the displayed identity \(\operatorname{Pf}^2=\det^{-1}\) and norm formula fix the internal convention.

## Scalar consequence

The following deductions distinguish a normalization already chosen by Bunke from a comparison still requiring proof.

For the relevant relative geometric family, wherever its analytic section is defined, put

\[
F_{\mathrm{str}}:=p_{\mathrm{can}}/s_{\mathrm{str}}.
\]

Subtracting the connection forms gives

\[
d\log\frac{F_{\mathrm{str}}}{|F_{\mathrm{str}}|}
=-\pi i\eta^1-2\pi i\int_{E/B}H_{\mathrm{str}}.
\]

Thus identifying \(F_{\mathrm{str}}\) with another analytic expression requires the spectral determinant and eta calculation, together with the comparison's initial phase. If two unit sections have the same connection form, their ratio is locally constant; the equality of the forms alone does not establish that this constant is one. Bunke's full construction fixes its own phase, so this is a missing verification between constructions, not an arbitrary phase within Bunke's theorem.

On a torus, the spin structure must agree in the two constructions. The odd spin structure has untwisted zero modes, so Bunke's invertible-locus analytic section does not itself provide a quotient by the untwisted fermionic value there. A reduced determinant, zero-mode insertion, or extension across the kernel must be specified and compared. The relative line also removes the rank-dependent untwisted factor; restoring an absolute trace needs that factor's chosen normalization.

## Cohomological limitation

For a universal \(SU(n)\) bundle \(U\), \(n\geq2\), the identity

\[
\frac{p_1(U_{\mathbb R})}{2}=-c_2(U)\ne0
\]

means \(H^3(BSU(n);\mathbb Z)=0\) does not produce a String structure on \(U_{\mathbb R}\). It removes the topological torsor of an *existing* comparison after its degree-four difference obstruction has been canceled.

Topological and differential choices are distinct: [Waldorf, Corollary 1.3.2 and Theorem 1.3.4](https://arxiv.org/pdf/0906.0117) describes geometric String classes by a differential-cohomology torsor and compatible connections on a fixed String structure by an affine space.

A simple deduction illustrates why ordinary \(H^3\)-vanishing alone cannot fix numerical surface phases. On a closed surface \(\Sigma\), \(H^3(\Sigma;\mathbb Z)=0\), yet a topologically trivial gerbe with curving \(\beta\in\Omega^2(\Sigma)\) can have arbitrary holonomy \(\exp(2\pi i\int_\Sigma\beta)\). Tensoring by it changes the surface phase without changing the topological String class. This does not claim such freedom survives the universal naturality conditions on \(BSU\); those conditions require a separate calculation.

The precise outstanding statement is that the chosen differential anomaly comparison carries Bunke's canonical analytic section, with the specified torus spin and zero-mode convention, to the chosen cubical theta/fermion section. Topological torsor uniqueness alone does not prove that statement.
