# Categorical String lane handoff

Author: `clifford_formula`. Date: 2026-10-06. This is the final handoff for the independent categorical lane. The parent team's direct Thom-class proof is a separate route. No frozen research file was edited and no commit was made. Descendant exploration is stopped after recording its review provenance.

## Reviewed anomaly and defect comparison

The [finite Stringor pullback lemma](clifford-stringor-coherence-2026-10-06.md) identifies the categorical extension of a specified localized CAR outer action with the pulled-back String extension. The decisive input is the central-weight-one crossed-module representation of Kristel–Ludewig–Waldorf. Its obstruction is literally the signed basic class $\pm\lambda$, with no unidentified integer multiple. The finite pullback is an equivalence of underlying monoidal groupoids, and its trivializations are coherent weak actions. See [the independent PASS review](fusion-review-stringor-pullback-2026-10-06.md) and [the explicit crossed-module cochain calculation](pfaffian-stringor-descent-2026-10-06.md).

The [parity construction](clifford-parity-deequivariantization-2026-10-06.md) makes the code-side category precise. For $\mathcal C=\operatorname{Rep}(V_C)$, put

\[
\mathcal B=\mathcal C\boxtimes\mathrm{sVec},\qquad
j_\lambda=k_\lambda\boxtimes f^{\lambda(\mathbf1)}.
\]

The $j_\lambda$ form an ordinary Tannakian $\operatorname{Rep}(D)$, so de-equivariantization is valid. Its pointed category has $2|D|$ simples and neutral component $\mathrm{sVec}$. For every actual singular complement $L$, the actual free-module functor restricts to a tensor equivalence $\mathcal C_L\boxtimes\mathrm{sVec}\simeq\mathcal E$, transporting the given extension multiplication. See [the independent PASS review](fusion-review-parity-deequivariantization-2026-10-06.md).

The [auxiliary-Majorana theorem](clifford-auxiliary-majorana-bridge-2026-10-06.md) closes the identification with actual localized defects. Set

\[
W=(F_N\widehat\otimes F_1)_{\mathrm{even}}.
\]

This is an ordinary local net, $W^D=V_C\otimes\mathrm{Vir}_{1/2}$, and its actual fixed-point extension algebra is precisely the diagonal algebra above inside $\mathcal C\boxtimes\operatorname{Ising}$. Gui's VOA/net extension theorem and Marín-Salvador's fixed-point/twisted-sector theorem therefore apply without extrapolating a bosonic theorem to a graded net.

The convention correction is essential: Marín-Salvador's braiding is opposite Gui's. The local-net comparison consequently uses

\[
\mathcal E^-=
\bigl(\mathcal C^{\mathrm{rev}}\boxtimes\mathrm{sVec}\bigr)_D.
\]

The same actual $L$ multiplication passes through its free functor. The comparison between $\mathcal E^+$ and $\mathcal E^-$ is asserted only as the explicit $L$-dependent tensor equivalence, not as an equality of crossed braidings or balance. See [the reverse-braiding proof](pfaffian-reverse-braiding-repair-2026-10-06.md).

Let $\widetilde D$ be the Spin preimage of the coordinate group. A Spin path gives a pointwise Bogoliubov automorphism that is the identity left of an interval and the endpoint symmetry right of it. Supported loop lifts give the actual even local intertwiners. The central kernel element $-1\in\operatorname{Spin}(N)$ maps to the neutral vector-fermion sector; this follows from the odd implementer calculation $V=U\Gamma$. Thus there are exactly two simple classes per $D$ degree, and the central identity gives full faithfulness on the $U(1)$ intertwiner torsors. Consequently

\[
\mathscr{String}|_{\widetilde D}
\simeq(\mathcal E^-)^\times
\]

as monoidal groupoids over $D$, preserving scalar phases and the Spin-kernel/parity object. An actual framed multiplication therefore supplies a definite Spin splitting and a genuine String trivialization. It is not silently replaced by a separately prescribed Spin splitting. The complete main proof passed [independent review](fusion-review-auxiliary-majorana-2026-10-06.md); the [source/localization audit](pfaffian-even-net-final-audit-2026-10-06.md) records the analytic scope and exact references.

## Forward global row construction

The [forward construction](clifford-forward-string-section-2026-10-06.md) is an explicit finite result in the other direction. Fix an actual reference $L_0$ and identify $\mathcal E^-$ with the pointed fusion category on $D\times\mathbb F_2$ using its actual multiplication. A coherent section has object labels $(\beta,a(\beta))$, $a\in D^*$, and multiplication two-cocycle whose commutator is an alternating form $A$.

The provenance precision is now included: with the right-to-left module convention $r\circ c_{M,A}^{-1}$, EGNO Proposition 8.8.10 gives the canonical central lift from the original VOA-braided $\mathcal C\boxtimes\mathrm{sVec}$. Its forgetful composite is the actual free-module functor monoidally. The three generator calculations on the diagonal charge subgroup, $L_0$, and the neutral fermion determine the relative-center labels; this is not merely an appeal to matching quadratic forms. The completed proof has an [independent PASS review](fusion-review-forward-string-section-2026-10-06.md) and a [second PASS check](walsh-review-forward-string-2026-10-06.md).

Transporting the bosonic flux section in that relative center gives global actual module rows with relative form

\[
\boxed{B(\beta,u)=A(\beta,u)+a(\beta)a(u).}
\]

Their twist defect is

\[
\epsilon(\beta)=A(\mathbf1,\beta)
+(1+a(\mathbf1))a(\beta),\qquad\epsilon(\mathbf1)=0.
\]

One global alternating torsion correction with $A_0(\mathbf1,-)=\epsilon$ makes the section singular. This changes the supplied String class when the correction is nontrivial; it is not a claim that every unchanged String choice is already bosonically normalized. Conversely, every actual singular $B$ has

\[
a(\beta)=B(\beta,\beta),\qquad A=B+a\otimes a,
\]

with the normalization $A(\mathbf1,-)=(1+a(\mathbf1))a$. Thus the construction gives coherent rows at every pair, including zeros of a later Euler evaluation, and records the Spin choice and String torsion separately.

The requested [direct-sum phase audit](clifford-direct-sum-review-2026-10-06.md) also passed: ordered blocks add, coordinate permutation has the explicit Clifford-gauge correction, and $T(\mathbf1,v)$ gives the normalized Spin splitting. The nonfaithful-kernel warning is valid.

## Exact remaining comparison

This lane does not prove that its chosen categorical String lift produces the spectral sigma/HKR Euler character. The remaining comparison concerns the same chosen lift together with the physical commuting-holonomy action, conformal rotation, affine NS/Ramond shift, and normalized determinant/Pfaffian section. The tensor equivalence alone does not fix those data.

The descendant [final checkpoint](pfaffian-comparison-checkpoint-2026-10-06.md) records the useful analytic source audit. A determinant-section sewing theorem exists, and a coherent two-cochain contributes the proved torus commutator factor $b(g,h)/b(h,g)$. Neither fact by itself identifies the physical crossed action or the required normalized String/spectral section. The proposed support-motion crossed refinement remains unproved and is not part of this handoff.

Likewise, local existence of an invariant complex structure does not automatically match the selected Spin lift; subgroups containing $\mathbf1$ require the oriented-volume convention to be retained. The parent's direct Thom-frame proof explicitly addresses this through its frame transport, but that proof is not established or re-proved by this categorical handoff.
