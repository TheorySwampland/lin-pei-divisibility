# Genus-three Siegel descent of an actual VOA partition function

Status: the normalized partition function of every strongly rational holomorphic VOA has a unique scalar genus-three Siegel representative. This supplies the existence premise left explicit in the [triangle calculation](genus-three-triangle-nonintegrality.md); it supplies no coefficient integrality. Two independent full-source and whole-note reviews passed.

## Descent lemma

Let \(V\) be a strongly rational holomorphic VOA of central charge \(c\), and put \(k=c/2\). There is a unique
\[
F_{V,3}\in M_k(\operatorname{Sp}_6(\mathbb Z))
\]
whose pullback to the Schottky sewing chart is
\[
\widehat F_{V,3}
=\mathcal Z_{V,3}\mathcal Z_{M(1),3}^{-c}.
\tag{1}
\]
It has trivial character, is holomorphic at the cusps, and has constant Fourier coefficient one.

Here holomorphic VOA includes strong rationality, as in [Carpi–Codogni, Section 2.2](https://arxiv.org/html/2605.26972v1#S2.SS2). Their [Theorem 1.1](https://arxiv.org/html/2605.26972v1#S1) identifies (1) with a section \(s_{V,3}\) of \(\lambda_3^{\otimes k}\) on \(\overline{\mathcal M}_3\). Also \(c\in8\mathbb Z_{\ge0}\), so \(k\in4\mathbb Z_{\ge0}\). This is a section of the stated Hodge line power, with no additional character line.

For the rank-three Hodge bundle, the scalar power \(\lambda_3^k\) corresponds to the highest weight
\[
\rho=(k,k,k),\qquad
\rho_1+\rho_2+\rho_3=3k\equiv0\pmod2.
\tag{2}
\]
Thus \(s_{V,3}\) is an even Teichmüller modular form in the terminology of [Cléry–Faber–van der Geer, Section 7](https://arxiv.org/html/1908.04248v2#S7). Their Lemma 7.1 gives its descent. The Torelli covering involution acts on this Hodge power by \((-1)^{3k}=1\); descent first gives a section over the indecomposable locus of \(\mathcal A_3\). Its complement \(\mathcal A_{2,1}\) has codimension two. Smoothness of \(\mathcal A_3\) then gives holomorphic extension across that complement. The full-group modular-form interpretation and Koecher extension are stated in their Section 2; Proposition 7.3 recalls the compactification compatibility.

Uniqueness follows because the indecomposable locus is dense: two representatives with pullback (1) agree on an open set there and hence everywhere. Carpi–Codogni's vacuum normalization, Definition 7.2, makes the constant coefficient one. In particular, cusp holomorphy here does not mean vanishing at the cusps: \(F_{V,3}\) is not a cusp form.

## Boundary compatibility

Let \(F_{V,2}\) and \(F_{V,1}\) denote the correspondingly normalized forms in genus two and one. With \(\Phi\) the Siegel operator and \(W_{2,1}\) the restriction to \(\mathfrak H_2\times\mathfrak H_1\),
\[
\Phi F_{V,3}=F_{V,2},
\qquad
W_{2,1}F_{V,3}=F_{V,2}\otimes F_{V,1}.
\tag{3}
\]
Consequently the full diagonal restriction is
\[
W_{1,1,1}F_{V,3}=F_{V,1}^{\otimes3}.
\tag{4}
\]
These are the vacuum factorization identities: sewing at grade zero inserts only \(V_0=\mathbb C\mathbf1\). For the normalized Hodge section they also follow directly from the stabilization compatibility and group-like identity in [Carpi–Codogni, Section 10](https://arxiv.org/html/2605.26972v1#S10). Their Definition 7.2 fixes the scalar in these identities. The descended form extends across the corresponding loci and is unique, so the same identities hold for its Siegel boundary values and restrictions.

For \(c=24n\), if \(Z_V(\tau)=\operatorname{Tr}_V q^{L_0-c/24}=Q(j(\tau))\), then
\[
F_{V,1}=\eta^{24n}Z_V=\Delta^nQ(j).
\tag{5}
\]
Thus (4) gives exactly the diagonal normalization in the [odd-weight Witt theorem](genus-three-odd-witt.md).

## Arithmetic consequence

The [actual charge-72 VOA](genus-two-charge72-nonintegrality.md), with
\(V_1=A_{1,8}\oplus E_{8,1}\), therefore has an existing, unique \(F_{V,3}\) to which the triangle calculation applies. Writing \(\mathcal C_V=[x_{12}x_{13}x_{23}]F_{V,3}\), \(x_{ij}=2\pi i\Omega_{ij}\), that calculation gives
\[
[q_1q_2q_3]\frac{\mathcal C_V}{4}
=\frac{3455015}{8},
\qquad
a(F_{V,3};T_{A_3})=\frac{2891259}{8},
\tag{6}
\]
where \(T_{A_3}\) has diagonal entries one and off-diagonal entries \(1/2\). Both failures of two-integrality are therefore unconditional for this actual VOA.

This removes only the existence qualification in the triangle note. Its critical constant term remains a different arithmetic question, and the charge-72 example still satisfies Lin–Pei. Descent provides no integral model or integral Fourier lattice.

## Review

Two independent reviewers checked the complete saved note against the primary sources, including the strong-rationality hypothesis, Hodge-power normalization, parity calculation, covering involution, codimension-two extension, full-group transformation law, cusp holomorphy, dense-image uniqueness, and the exact boundary identities (3)–(4). Both passed without a mathematical correction. The proof uses Theorem 1.1 and dense-image uniqueness, rather than the broader auxiliary uniqueness assertion in Carpi–Codogni Proposition 7.6.
