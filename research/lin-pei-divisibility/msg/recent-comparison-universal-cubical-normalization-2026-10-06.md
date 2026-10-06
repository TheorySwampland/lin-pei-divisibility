# Universal anomaly and cubical section

Date: 2026-10-06. Audit of [the specified cubical Euler recipe](modular-cubical-hkr-formula-2026-10-06.md), following [its independent spectral review](fusion-review-cubical-hkr-2026-10-06.md).

**Result:** there is an exact primary-source chain from a specifically normalized analytic determinant section to the AHS cubical section. The audited sources do not identify the independent Bunke/KLW String trivialization with that particular section normalization. Vanishing of \(H^3(BSU;\mathbb Z)\) can remove a universal *topological comparison* ambiguity; it does not supply the torus-section comparison.

## Exact source chain

* [Berwick-Evans–Tripathy, arXiv:1805.04146v2](https://arxiv.org/html/1805.04146v2), Lemmas 7.2/7.4, compares determinant lines **with their analytic sections** to sigma products. Proposition 7.30 and Theorem 7.32 identify their analytic extension with the twisted equivariant Euler section. Proposition 7.10 identifies the anomaly as \(\mathcal L(p_1/2)\otimes\omega^{-n}\). These are stronger statements than equality of characteristic classes, but the line isomorphisms and section normalization are part of the construction.
* [Berwick-Evans–Tripathy, arXiv:1908.02868](https://arxiv.org/html/1908.02868), Proposition 6.10 identifies the specified level-one Euler sections with normalized loop-group supercharacters. Theorem 7.11 identifies the resulting triple-difference Euler section with the AHS cubical section. Its uniqueness hypothesis is Definition 7.10: the completed section must be the prescribed AHS characteristic class. Definition 7.6 explicitly includes a trivialization near zero for twisted completion.
* [Bunke, arXiv:0909.0846v3](https://arxiv.org/pdf/0909.0846v3), Theorem 3.4 gives a canonical geometric identification of the relative Pfaffian line with transgressed \(\widehat p_1/2\). Theorem 4.14 and Corollary 1.4 give a unit section from chosen geometric String data, with its specified connection form. It is not the analytic Pfaffian section: the latter carries the spectral determinant norm. Their ratio requires the eta/determinant evaluation and an initial phase comparison.

The [Bunke normalization audit](stack-bunke-pfaffian-normalization-2026-10-06.md) records the exact norm and connection equations, relative-rank factor, and zero-mode limitation. No Bunke/KLW-to-AHS section comparison theorem was located in these sources.

## What universal uniqueness proves

The following elementary mapping-space argument makes the useful part of the proposed uniqueness route precise.

Let \(a_0,a_1:BSU(n)\to K(\mathbb Z,4)\) represent two universally defined anomaly cocycles with the **same signed integral class**. Their space of homotopies is nonempty; its components are a torsor for

\[
[BSU(n),K(\mathbb Z,3)]=H^3(BSU(n);\mathbb Z)=0.
\]

Thus the homotopy class of a universal comparison is unique. Pulling it back along \(BK\to BSU(n)\) gives a well-defined identification of the two sets of nullhomotopies, including their \(H^3(BK;\mathbb Z)\)-torsor structures. No arbitrary finite-group torsor translation can be inserted while retaining this fixed universal pullback construction.

This is a statement about a comparison of anomalies, not a universal String trivialization: the universal \(c_2\) is nonzero. It also assumes that the two actual constructions have already been shown to define the two universal anomaly maps under comparison. Equality of numerical levels without the identified center, sign, and naturality is less data.

In the usual characteristic-class convention,

\[
\frac{p_1(W_{\mathbb R})}{2}
=\frac{c_1(W)^2}{2}-c_2(W)
=-c_2(W)\quad\text{for an }SU\text{ bundle}.
\]

This sign is also present in BET's Proposition 7.10. Changing it negates the nullhomotopy torsor coordinate and conjugates its transgressed phase. Calling both classes “level one” does not resolve that convention.

## Explicit remaining ambiguity

Fix a representation \(\mathcal H\) of the energy-circle semidirect product \(S^1\ltimes\widetilde{LG}\). For any integer \(k\), tensor it with the energy-circle character \(\lambda\mapsto\lambda^k\), trivial on \(\widetilde{LG}\). This preserves the loop-group representation and its central extension, preserves implementers by conjugation on CAR operators, and preserves positive energy. Its trace changes by

\[
\operatorname{Str}_{\mathcal H\otimes\mathbb C_k}(q^{L_0}g)
=q^k\operatorname{Str}_{\mathcal H}(q^{L_0}g).
\]

This direct construction demonstrates why the extension alone cannot choose the energy normalization. It is not a counterexample after imposing the full vacuum/Diff-rotation and fusion normalization: those additional requirements can exclude the shift, and need to be checked.

Likewise, two identifications of an anomaly line can differ by a scalar function on the torus parameter space without changing its integral characteristic class. Even a constant unit scalar survives holomorphy and modular transformation laws until a rigidification is fixed. Topological \(H^3(BSU)=0\) does not address these automorphisms of the transgressed line.

BET makes its choice explicitly: equations (52) and (54) use the graded integer-mode spinor character

\[
\chi(q,y)=(y^{1/2}-y^{-1/2})
\prod_{n>0}(1-q^ny)(1-q^ny^{-1}),
\qquad
\sigma=\chi\prod_{n>0}(1-q^n)^{-2}.
\]

Thus the needed input is a specified spin-sector supertrace and its untwisted oscillator normalization, not an unspecified NS Fock trace. Bunke's relative line and invertible-locus formulas additionally require a compatible treatment of the untwisted zero modes on the odd-spin torus.

## Sufficient comparison

A short route would be to prove that the geometric construction, on the universal triple difference, gives a global nowhere-zero **holomorphic** section of the already identified \(\Theta^3J\), equal to the canonical rigid section when one input is zero. On each compact connected elliptic threefold, its ratio with the algebraic cubical section is a nowhere-zero holomorphic function, hence constant; the rigidification forces that constant to be one. Equivalently, verifying the full completed AHS germ places the construction directly under BET Theorem 7.11.

The source audit does not establish those properties for Bunke's unit section or the KLW localized representation. Proving them, or comparing the actual trace with BET's normalized determinant section, is the concrete remaining step. The already reviewed HKR recipe then evaluates whichever complex lift this universal comparison identifies; it does not by itself determine the lift or its analytic normalization.
