# Dihedral whole-file physical review

Reviewed the complete final saved file [fusion-dihedral-physical-orbifold-gate-2026-10-06.md](fusion-dihedral-physical-orbifold-gate-2026-10-06.md), including the exact self-insertion formulas (C1)–(C2), both reflection glues, the explicit mixed intertwiner and its scalar square, full quotient anomaly, actual extension, and coherent character calculation. **Verdict: PASS, with no correction required.** This includes the final clarification that the positive Li shift initially gives the inverse twist, while all actions here are involutions and $L+u=L-u$.

The underlying [Spin/reflection constituent](clifford-dihedral-spin-reflection-gate-2026-10-06.md) has separately passed [independent whole-file review](fermion-dihedral-reflection-lattice-gate-2026-10-06.md). No additional descendants or research were used for this combined review.

## Spin, cyclic phase, and reflection lattice

The canonical special-unitary lift is an actual group homomorphism. The complexification-to-two-real-copies orientation sign is $-1$ per original real plane and cancels over $m=12n$ copies. The parity endpoint is the positive global volume. All four character variants retain that endpoint and give faithful actual $C_2^2$ actions on the whole GSO extension. The one-plane Clifford conjugator correctly changes the reflection character while leaving the rotation character fixed.

The exact rotation parameter is $a_\varepsilon=a+\varepsilon e_1$ with $a_1=1/4$. Its squared norm divided by two is $3(n+\varepsilon)/4$, whereas its twisted lowest weight is $(3n+\varepsilon)/4$. Those are different quantities when $\varepsilon=1$, and the saved formula (C2) correctly uses the former for the bare self-insertion phase. The good rotation choice makes that phase an involution.

For the reflection parameter, the zero-block coordinate used in (C2) gives $b_\gamma^2/2=3n/2+\gamma/2$. Thus its exact scalar is $(-1)^{n+\gamma}$. The inverse pairing phase agrees with the displayed bare pairing phase because $2u\in L=L^*$, so all these bare eigenvalues are $\pm1$. The positive-shift Li convention and the final inverse-twist clarification are consistent with these formulas.

The reordered negative-block chart in the lattice section uses a different representative for the quantum shift. Its glue and integral-weight calculation are correct, and the saved note explicitly distinguishes that chart's bare phase from (C2). The fixed labels, both twisted coset lists, their integral selections, and the resulting odd and even lattices all agree with the independent calculation. The even Weyl sign change gives an actual conjugacy of the two reflection branches, as well as an isometry of their cyclic orbifold lattices.

## Explicit mixed intertwiner

For the plus-shift realization $M_u$, naturality gives the actual map covering $H$ from $M_u$ to $M_{wu}$. With $d=wu-u$, the identity-covering map $T_d$ has the correct direction: it sends old label $\lambda$ to $\lambda+d$, preserving the physical charge because $\lambda+d+u=\lambda+wu$.

The displayed bimultiplicative cocycle identity proves covariance on lattice exponential fields. Creation operators are preserved, and the shifted zero modes have the same physical charges, so this is a full twisted-module isomorphism, not merely a map of lattice labels. Both cases of $d$ in (16) lie in the actual spinor coset of $L$ and obey $wd=-d$.

The actual insertion coefficients satisfy

$$
\eta_H(\lambda+\mu)
=\eta_H(\lambda)\eta_H(\mu)
\frac{\epsilon_L(w\lambda,w\mu)}{\epsilon_L(\lambda,\mu)},
\qquad
\eta_H(\lambda)\eta_H(w\lambda)=1,
$$

the second identity using $H^2=1$. Applying (17) twice and using the first identity with $w\lambda,d$ gives

$$
\eta_H(w\lambda+d)
=\eta_H(w\lambda)\eta_H(d)
\frac{\epsilon_L(\lambda,-d)}{\epsilon_L(w\lambda,d)}.
$$

All $\lambda$-dependent factors cancel, leaving exactly

$$
\mathcal H^2=\eta_H(d)\epsilon_L(-d,d)\,I.
$$

Thus (18) retains the actual lattice and quantum phases and has the correct scalar square. Scalar rescaling changes neither covariance nor the following zero trace.

The half-integral physical pair differences exclude a fixed charge in every one of the six ordered independent pairs, including reflection twists and either quantum sign. The actual intertwiner therefore has no diagonal charge block on any finite conformal-weight space. This proves ordinary trace vanishing, and the restriction to integral weights is valid because the intertwiner preserves $L_0$. No conjugacy between a quarter-turn and a reflection is assumed.

## Anomaly, extension, and character

The three cyclic types are exactly $(n+\varepsilon,0,0)$ on the rotation and two reflection lines. The displayed rank-two integral detector is injective and produces $(n+\varepsilon)(u^2+uv)$, so the full anomaly vanishes exactly at the stated good rotation choice. This is a full quotient calculation, independent of any inflation or String restriction.

The extension argument correctly reapplies the frozen existence proof with the new hypotheses checked. The seed is a holomorphic positive-definite lattice VOA; its finite solvable fixed subalgebra is strongly rational; all sixteen simple modules occur in actual twisted restrictions. Nonvacuum untwisted summands have positive weight, and all good-branch twisted minima are positive. Therefore the cited positivity-dependent simple-current argument identifies actual conformal twist with self-braiding. The magnetic subgroup of the untwisted double is then genuinely conformal-weight-isotropic and self-orthogonal, so the cited extension theorem produces a strongly rational holomorphic VOA with the specified inherited conformal vector.

This establishes existence before the averaging argument. Under the same coherent trivialization, the self-insertion and $e^{2\pi iL_0}$ both act as $\chi(x)$ on the simple summand $M_{(x,\chi)}$. Hence the three cyclic restrictions use exactly the integral-weight selections already realized by the lattice orbifolds, with no new independent local signs.

The three cyclic squares contain ten distinct ordered pairs, with the identity pair appearing in all three squares. Removing its two extra copies and using the six zero traces gives the stated factor of one half in the character formula. Changing coherent trivialization by the nonzero class of $H^2(C_2^2,U(1))$ changes only the independent-pair signs, so character independence follows from their zeros without implying isomorphism of extension algebras.

At $n=1$, the reflection root count gives $552$ weight-one states and $j-192$. Combining this with $j-120$ for the quartic lattice and $j+384$ for the seed yields $j-444$, with $300$ weight-one states, exactly as stated.

The saved boundary is appropriate: this is an actual physical extension and character calculation. It does not identify a spectral Euler section or choose simultaneous global String restrictions. The complete reviewed physical gate is ready to freeze.
