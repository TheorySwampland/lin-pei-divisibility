# Candidate intrinsic frame at a zero Euler pair

Status: **superseded proposal**. The partial Thom construction is retained, but the added $|\beta u|/4$ term below omits the degree-dependent $i$ factor of the derivative-normalized Spin Euler frame. Use the [normalization correction](modular-zero-frame-normalization-correction-2026-10-06.md) and [corrected global candidate](modular-global-phase-proof-candidate-2026-10-06.md). The corrected phase has no additional intersection term. The historical derivation below is retained for provenance and must not be used as the final normalization.

Fix the ordered real coordinate representation, its normalized Spin lift, and one global String structure. At a character pair $(g,h)$, split the restricted representation into its trivial holonomy subspace $F$ and its nontrivial part $N$. The real coordinate basis orders and frames $F$. Its dimension is divisible by four. After HKR base change, the zero-section map for $N$ is an isomorphism of Thom lines: all its character Euler factors are invertible. This can be checked using any isotypic complex pairing, since each real character multiplicity on the pair subgroup is even. The map itself is a topological zero-section map, so does not depend on that pairing.

Apply this normal zero-section map to the sigma Thom class, leaving the Thom class of the framed trivial real space $F$. Use its ordered real suspension frame. This defines a nonzero localized Thom-character value even when the full Euler class is zero. Algebraically in a complex description, it applies the ideal inclusions only at the nonzero character points and uses $J_0\cong\omega$ at each zero point. It does not apply the zero map at the zero character.

Divide this value by the fixed positive theta magnitudes for the nontrivial character blocks and by the normalized derivative frame for the trivial block. Call the resulting phase $P(g,h)$. The local complex recipe gives an explicit value and shows it is a sign. Under the affine substitution $(g,h)=(t+\beta,t+u)$, define

\[
T^{\sigma}_\beta(u)=\operatorname{phase}(P(t+\beta,t+u))
+\frac{|\beta u|}{4}\pmod2.
\tag{1}
\]

The intersection is divisible by four, so the correction is integral.

Here is why this may give exactly the required local phase, including zeros. In paired complex coordinates, the local cubical section gives $k(g,h)$ as in the passed complex calculation. Its exponential cancels as before. The residual half-period phase, now allowing the trivial block, is $i^{q_{01}}$, where $q_{01}$ is the complex multiplicity with holonomies $01$. All four real character multiplicities are divisible by four, so $q_{01}$ is even. The complex negative weight of $\beta$ is $q_{00}+q_{01}$ and is divisible by four. Therefore

\[
i^{q_{01}}=(-1)^{q_{00}/2}
=(-1)^{|\beta u|/4}.
\tag{2}
\]

Thus (1) is precisely $k(t+\beta,t+u)$ on every pair, including the Euler-zero pairs. The extra intersection correction removes the zero-mode half-period sign that disappeared automatically on nonzero terms.

The coordinate transition is now intrinsic. A permutation $\pi$ changes the ordered frame of $F$ by its determinant on the coordinate subset where both holonomies are trivial. This subset is exactly $\operatorname{supp}(\beta u)$. Therefore the phase in (1) changes by

\[
q_\pi(\beta u),
\]

the same ordered-Clifford cocycle gauge correction. There is no additional scalar from the nontrivial part, whose zero-section isomorphism is natural. The bilinear $B_\pi$ in the explicit reference-section formula belongs to the change of reference Spin/String section, whereas this comparison transports the fixed geometric data.

Likewise, reversing a complex plane changes the suspension orientation only if that plane belongs to $F$. For an even set of reversed planes whose character sum is zero, which preserves the matched Spin splitting, the total change is $\sum_{p\in S}p(\beta)p(u)$. This is the expected coordinate-functional gauge $\eta_\gamma(\beta,u)$, and it vanishes on disjoint pairs. Using the ordered real frame of $F$ rather than the induced complex frame removes precisely this change when comparing the two descriptions.

If this intrinsic construction is valid, all finite Clifford laws can be tested on $K=\langle t,\beta,\delta,u\rangle$ using its already proved matching complex description. The phase there is the passed complex $k$ after the explicit coordinate-frame correction. The vacuum functional can be tested on $\langle t,u,v\rangle$, becomes one global linear functional, and is removed by one global alternating torsion correction. This would supply coherent full rows and finish the general framed reference comparison.

The unresolved point to audit is the precise canonical localized Thom-line map and its grading/frame identification for the real bundle. In particular, check that transporting the fixed Spin/String lift through two complex descriptions introduces no additional scalar beyond the displayed real suspension-frame determinant. Scalar Euler equality at nonzero pairs alone is not a proof of this assertion.
