# Root review of the partial-Thom phase proof

The root has read the [corrected global candidate](modular-global-phase-proof-candidate-2026-10-06.md), the [partial-zero-section definition](modular-partial-zero-section-definition-2026-10-06.md), and the [normalization correction](modular-zero-frame-normalization-correction-2026-10-06.md). The new argument passes this independent mathematical review, using the proved complex comparison, matched complex restriction, sigma change-of-lift theorem, and actual Clifford realization in their stated scopes. The additional outside review requested from the geometry branch remains a separate gate before canonical promotion.

## Intrinsic class

The map \(BH^F\to BH^{F\oplus N}\) is a genuine map of Thom spaces induced by the zero section of the normal summand. Pullback of the fixed sigma Thom class, followed by the ordered suspension framing of the trivial representation \(F\), gives a class in degree \(r-f\). HKR evaluation of this class is defined independently of a complex description. This does not divide by the zero Euler factor of \(F\).

In a matched complex description, all normal characters are nontrivial at the character point. Their Euler factors are units after the character localization, while the sigma Thom section is a unit section. Thus the partial value is nonzero. The trivial character contributes its suspension/derivative unit, rather than its zero Euler value. The degree of the displayed theta product is the same \(r-f\), so taking their ratio makes sense even though \(f\) varies between pairs.

The original String data are restricted first. A matched complex structure then computes that same Thom class. This order is essential: an arbitrary complex structure or an independently chosen String trivialization would not supply the required compatibility. No VOA-to-net comparison is needed for this particular topological construction.

## Normalization

The derivative-normalized factor must be retained as \(i\theta_1/\eta^3\) in the coordinate \(2\pi iz\). There are \(N-q_{00}\) nontrivial complex lines. The half-period contribution is \(i^{q_{01}}\), so their combined phase is

\[
i^{N-q_{00}+q_{01}}=1.
\]

Indeed \(8\mid N\), \(q_{01}\) is even, and \(q_{00}+q_{01}=|t+g|/2\) is divisible by four. The cube exponential cancels the half-period exponential exactly as in the proved complex calculation. Hence the partial phase is \(k(g,h)\) in the induced complex frame. The initially proposed additional \(|\beta u|/4\) correction must not be retained with this normalization.

All four real multiplicities on a pair subgroup are divisible by four: the \(11\) multiplicity is \((|g|+|h|-|g+h|)/2\), and the other three follow by subtraction and the rank condition. This justifies every integrality and evenness assertion used above, including dependent pairs.

## Frame transport

The fixed subspace at \((t+\beta,t+u)\) is exactly the coordinate subspace on \(\operatorname{supp}(\beta u)\). Reordering its basis changes its suspension identification by the degree of the real sphere map, namely the determinant. Thus a coordinate permutation contributes precisely \(q_\pi(\beta u)\). Reversing the complex orientation of a paired plane contributes minus one precisely when the plane lies in that fixed subspace; choosing one coordinate of each reversed plane writes this as \(\eta_\gamma(\beta,u)=\gamma\cdot(\beta u)\).

The normal zero-section map is a map of the actual underlying Thom spaces; no normal orientation scalar is to be inserted a second time. Total orientation and the normalized Spin lift must already be matched by the chosen permutation and plane reversals. One can, if useful for exposition, choose an even pairing permutation by exchanging the two entries within one equal-character plane, then match the Spin splitting by an even number of reversals. The more general determinant formula in the candidate also records an initial orientation correction.

Different complex descriptions therefore give the same intrinsic partial value when expressed in the original fixed frame. This establishes the missing compatibility at zero Euler pairs, rather than merely agreement of scalar zero values.

## Global normalization and finite law

Before a vacuum twist, the local complex identities imply

\[
k(t+\beta,t+u)=k(\beta,u)+\lambda(\beta)+\lambda(u),
\qquad \lambda(x)=k(t,x)=k(x,t).
\]

The frame corrections vanish when \(\beta=0\). Testing on \(\langle t,u,v\rangle\) proves that the intrinsic global vacuum row is one linear functional with \(\lambda(t)=0\). A single alternating form \(A\) satisfying \(A(t,u)=\lambda(u)\) cancels both affine linear terms on every restriction. Changing the global String structure multiplies the Thom class, and hence its partial pullback, by that torsion character; the correction is not chosen independently on different subgroups.

Each remaining identity has at most three codeword inputs besides \(t\), so the matched rank-four complex theorem applies. Polarizing \(q_\pi(\beta u)\) changes the paired row cocycle to the original ordered one. Polarization in \(\beta\) similarly changes the zero paired fusion correction to

\[
E_{\mathrm{orig}}(\beta u,\delta u)+|\beta\delta u|/2.
\]

The plane-reversal term is bilinear and has zero contribution to either polarization. Both frame corrections vanish at \(u=t+\beta\), proving the integral-weight condition; they also vanish in the vacuum row and at \(u=0\). These are the complete finite Clifford conditions already required by the actual realization theorem.

## Consequence and final gate

Subject to the separate outside review and a final saved-file audit, the candidate supplies an actual global reference section with the sigma signs on every nonzero Euler term. The existing symmetric-bilinear relative-section argument then reaches each actual extension, and the established HKR trace normalization yields the framed character comparison. This is a general framed result; no step constructs a corresponding representation or sigma class for an arbitrary unframed VOA.

The eventual theorem should record the corrected normalization prominently and cite this review together with the outside and author audits. The historical candidate files should remain marked as superseded where they retain the extra intersection correction.
