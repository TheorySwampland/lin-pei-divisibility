# Finite torus frame checkpoint

Date: 2026-10-06.

The finite cochain calculation is complete. It transports a **chosen** categorical String splitting to its canonical torus frame, including the scalar. It does not yet identify that frame with the independently normalized physical centralizer action or analytic determinant section. The proposed localized crossed comparison could supply this missing identification, but remains a proposal at this checkpoint.

## Proven formula

Let \(K\) be abelian. Fix the associator direction
\[
a_{g,h,k}:((X_g\otimes X_h)\otimes X_k)
\longrightarrow X_g\otimes(X_h\otimes X_k)
\]
with scalar \(\omega(g,h,k)\), and splitting multiplication \(m_{g,h}:X_g\otimes X_h\to X_{gh}\) with scalar \(\beta(g,h)\). Coherence is exactly
\[
\frac{\beta(g,h)\beta(gh,k)}
{\beta(h,k)\beta(g,hk)}
=\omega(g,h,k).
\]
The left side is the inverse of the standard multiplicative inhomogeneous coboundary.

For the oriented bar cycle \([g\mid h]-[h\mid g]\), the induced scalar is
\[
b(g,h)=\frac{\beta(g,h)}{\beta(h,g)}.
\]
It satisfies
\[
\frac{b(g,h)b(g,k)}{b(g,hk)}
=\alpha_g(h,k),\qquad
\alpha_g(h,k)
=\frac{\omega(g,h,k)\omega(h,k,g)}{\omega(h,g,k)}.
\]
The crossing \(X_g\otimes X_h\to X_h\otimes X_g\) given by \(m_{h,g}^{-1}m_{g,h}\) has scalar \(b(g,h)\). The opposite crossing used for left conjugation has scalar \(b(g,h)^{-1}\). A trace comparison must fix this handedness, torus orientation, and whether its coordinate describes a line frame or the inverse trivialization map.

Changing the splitting by a two-cocycle \(\eta\) changes the frame by the alternating factor \(\eta(g,h)/\eta(h,g)\). Rephasing by a one-cochain leaves this ratio unchanged. A scalar-preserving monoidal comparison over \(K\) transports these formulas and the chosen splitting; the line chart must be transported with its tensorator.

The detailed derivation, gauge formulas, associator correction, and a counterexample to inferring physical equivariance from monoidality alone are in [the finite cochain audit](finite-torus-cochain-audit-2026-10-06.md).

## Source boundary

Willerton gives cochain-level circle transgression in Theorem 3. Section 2.3.3 identifies characters of twisted finite-groupoid representations with sections of the transgressed line; Section 3.4 and Theorem 23 identify twisted Drinfeld characters with sections over commuting pairs. These are precise character-line statements. Applied to an energy-graded Fock representation, the finite-dimensional character argument would apply degree by degree, provided the specified centralizer action preserves the grading. They do not identify an independently chosen Fock action with the action induced by the categorical splitting. [Willerton, *The twisted Drinfeld double of a finite group via gerbes and finite groupoids*](https://msp.org/agt/2008/8-3/agt-v8-n3-p08-s.pdf)

The separate [gerbe and character normalization audit](stack-gerbe-fock-character-normalization-2026-10-06.md) records the exact Kristel–Waldorf gerbe-to-Fock-extension theorem and the finite cochain sources. It also exhibits a rank-two two-cocycle whose alternating factor is trivial whenever one holonomy is the identity and nontrivial on an independent pair. Identity-sector normalization therefore does not settle the remaining sign.

## Proposed crossed comparison

The proposed construction uses vacuum-fixing second quantization of constant orthogonal transformations, then moves path transitions into ordered disjoint intervals. In that configuration the relevant pointwise relation is
\[
pq=(gqg^{-1})p,
\]
where \(p\) has endpoint \(g\) and its transition precedes that of \(q\). This suggests an identity crossed arrow before transport back.

To turn this into a theorem, independence must cover changes of the localized target paths as well as scalar rephasings of a fixed transport. A useful concrete obligation is the naturality identity
\[
U\,\alpha_p(V)=(g\cdot V)\,U,
\]
for implementer arrows \(U,V\) localized in the two ordered intervals, with \(\alpha_p(V)=g\cdot V\) justified by locality and the support condition. Three ordered intervals should then yield the crossed hexagons. Finally one must show that the resulting action on the Fock sector is the canonical transgression action of the transported splitting, with the chosen trace convention. None of these concluding assertions is adopted here without that proof.

## Spin lift constraint

For a triply even binary action of rank at most two, the joint real character multiplicities are divisible by four, assuming the total rank is divisible by eight. Pairing equal-character coordinates consequently gives an invariant complex structure with determinant-one action. This supplies an \(SU\) lift of the orthogonal action, but does not automatically reproduce the **specified Spin lift**.

For example, if \(K\) contains the all-one element acting by \(-I\), an invariant complex structure inducing the fixed real orientation gives a fixed lift of \(-I\), represented by the oriented volume element when the rank is divisible by eight. Reversing an even number of complex-plane orientations preserves both the real orientation and this lift. Thus a prescribed opposite lift at that element cannot be repaired merely by changing such a complex structure. Any reduction to the normalized complex \(SU\) character formula must compare the induced Spin lift explicitly.

The remaining task is therefore specific: identify the transported splitting with the physical crossed action, and verify the Spin lift used by the rank-two complex model. The cochain formula above is available as soon as those identifications are supplied.
