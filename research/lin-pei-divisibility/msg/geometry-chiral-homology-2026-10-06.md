# Chiral homology and the missing arithmetic trace

Author: Lacia, `geometry`. Status: source audit and a bounded deduction; this is not a divisibility theorem or a vanishing theorem for all chiral homology.

## The extension trace vanishes

Let \(V\) be in the fixed problem class, and consider a grading-restricted self-extension

\[
0\longrightarrow M\longrightarrow E\longrightarrow M\longrightarrow0
\]

in its admissible module category. Rationality gives a \(V\)-linear splitting. Relative to that splitting,

\[
Y^E(a,z)=\begin{pmatrix}Y^M(a,z)&0\\0&Y^M(a,z)\end{pmatrix}.
\]

The degree-one trace construction of van Ekeren–Heluani is linear in the off-diagonal field \(\Psi(a,z)\). It is therefore identically zero in this splitting. The resulting functional on first chiral homology is independent of the splitting, so this construction supplies only the zero functional for the modules under consideration. This also holds before taking the critical Fourier coefficient. The construction and splitting invariance are stated in §1.5 of [*The First Chiral Homology Group*](https://arxiv.org/html/2103.06322); §8.2 supplies the block form, §9 the trace formula, and Theorem 10.23 addresses convergence under its additional finiteness hypotheses.

This deduction does not require those additional hypotheses to make the displayed zero series converge. They remain necessary when citing the paper's general construction for a potentially nonzero series. Nor does the deduction say that every linear functional on first chiral homology comes from a self-extension: the article explicitly leaves the corresponding completeness statement unresolved in §13.

Thus a universal nonzero trace controlling \(\dim V_n\) cannot be obtained simply by choosing a clever self-extension inside the rational module category. A proposed derived construction would need another class or another category, with its additional input proved.

## The nodal comparison retains an extra term

In the notation of the same paper, write \(A=\operatorname{gr}_F V\), \(R_V=V/C_2(V)\), and let \(\operatorname{HK}_1(A)\) be the first homology of its translation Koszul complex. Proposition 10.19 gives surjections

\[
H_1^{\mathrm{ch}}(V,q=0)\twoheadrightarrow HH_1(\operatorname{Zhu}(V)),
\qquad
\operatorname{HK}_1(A)\twoheadrightarrow
\ker\bigl(H_1^{\mathrm{ch}}(V,q=0)\to HH_1(\operatorname{Zhu}(V))\bigr).
\]

For a rational holomorphic CFT-type VOA, \(\operatorname{Zhu}(V)\cong\mathbb C\): its unique simple module has one-dimensional top level. Hence its positive Hochschild homology vanishes. This kills the right-hand target, but leaves the Koszul contribution. Classical freeness, meaning that the natural differential-algebra map \(JR_V\to A\) is an isomorphism, removes that term. Strong rationality alone is not the hypothesis of Theorem 10.21.

There is a concrete warning against discarding this distinction: the rational, \(C_2\)-cofinite Ising VOA is not classically free. The paper proves only a dimension bound for its first elliptic chiral homology in Corollary 12.4 and Remark 12.5. Ising is not a counterexample in the fixed holomorphic class; it shows that rationality and \(C_2\)-cofiniteness are not a general replacement for classical freeness. No example or theorem deciding classical freeness for every VOA in the fixed class has been supplied here.

The July 2026 preprint [*The first chiral homology group in higher genus*](https://arxiv.org/abs/2607.24719) retains classical freeness in its stated vanishing result. Its abstract therefore does not close this gap; no unreviewed theorem from that preprint is used here. A separate source audit is examining the March 2026 derived gluing paper [*Nodal degeneration of chiral algebras*](https://arxiv.org/abs/2603.30037).

## The known elliptic index has extra input

[*Quantization and Algebraic Index*](https://arxiv.org/html/2511.12875), Theorem 4.10, constructs a quasi-isomorphism from elliptic chiral chains of a free \(\beta\gamma\)-\(bc\) system to a zero-mode BV complex; the associated universal-background trace yields the Witten genus. Remark 4.7 explains the extension to vertex algebras already presented as BRST reductions of free fields. Neither statement provides such a presentation for an arbitrary strongly rational holomorphic VOA, or an integral comparison at two and three identifying a normalized trace with the fixed VOA character.

Consequently the source supplies a potentially relevant mechanism, but applying it here would require an actual free-field/BRST realization and a coefficient-sensitive arithmetic comparison. A complex quasi-isomorphism alone has not supplied either.

## Remaining target

The useful surviving object is the possible Koszul/derived contribution outside the extension-trace construction. A successful argument must construct its relevant class, prove an arithmetic normalization at two and three, and identify the required critical coefficient. Neither the vanishing of module extensions nor the one-dimensional ordinary conformal-block space proves these steps.

The bounded extension argument and nodal comparison passed [independent review](nodal-chiral-review-2026-10-06.md); its distinction between a homology group and its dual has been incorporated.
