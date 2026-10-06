# Balanced neighbor arithmetic review

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this review, and the Markdown style skill is applied. Lacia freshly read the entire [new isotropic-neighbor derivation](root-balanced-isotropic-neighbor-2026-10-06.md), including its seven numbered equations, the explicit restriction \(r>0\), and the rank-eight polynomial consequence. The [balanced reduction](../work/order-nine-balanced-quadratic.md), [shell criterion](../work/order-nine-balanced-shell.md), and [cube-fixed companion](../work/order-nine-cube-companion.md) were also read in full. Mathematical verdict: **PASS** for the actual neighbor and its stated consequences; no transfer of the residual factor three is inferred.

## Finite form and global lattice

The finite action consists of \(r\) regular triples over \(\mathbb F_3\), with ordinary bilinear form the dot product. The quadratic numerator on \(A_F\) is one half that product, whereas the opposite discriminant form on \(A_C\) has numerator the dot product. These differ by a nonzero scalar and have the same totally singular subspaces.

For \(N=1+\tau+\tau^2=(\tau-1)^2\), the image in each triple is the line through \((1,1,1)\), and its perpendicular is the sum-zero plane. On the quotient, \((1,-1,0)\) has bilinear norm \(-1\). Thus the residual bilinear form is \(-I_r\). The corresponding quadratic numerator on the \(F\)-side is \(+\sum z_i^2\), and on the \(C\)-side it is \(-\sum z_i^2\). The induced action is the identity, since \((\tau-1)\ker N\subset\operatorname{im}N\).

The residual form is split for \(8\mid r\). One can check existence without a finite-group classification: on each four-coordinate block, the vectors \((1,1,1,0)\) and \((1,-1,0,1)\) span a totally singular plane. Their orthogonal direct sum has dimension \(r/2\). Pulling back any maximal singular subspace gives a stable subgroup \(H=H^\perp\) of dimension \(3r/2\), containing \(R=\operatorname{im}N\).

Its two preimages in \(F^*\) and \(C^*\), using the original anti-isometry, are even and unimodular. Their indices over \(F,C\) are \(3^{3r/2}\); their determinants are one. The original actions extend because the subgroups are stable. No finite isometry is substituted for the original gluing.

The global fixed-lattice argument is also exact. The primitive lattice \(S=B^\tau\cong J(3)\) satisfies \(\pi_SB=S^*\), because \(B\) is unimodular. Therefore \(NB=3S^*=S\). Primitivity gives \(S\cap3B=3S\), so its reduction is exactly \(R\). The entire fixed lattice of \(F^*\) is \(S/\sqrt3\cong J\), and its classes lie in \(H\). Hence \(F_H^\tau=J\). A unimodular sublattice of an integral lattice splits orthogonally, giving the actual \(F_H=J\perp D_H\).

The intersection index follows by comparing the original graph of \(\gamma\), of order \(3^{3r}\), with \(H\perp\gamma(H)\), also of order \(3^{3r}\). Their intersection is the graph restricted to \(H\), of order \(3^{3r/2}\). Both neighbor indices are therefore precisely \(3^{3r/2}\).

## Lift and rank-eight consequence

The extended lattice action has the same rational profile and exact order nine. Its odd-order standard lift has order nine and zero fixed momentum available. Its unshifted conformal minimum, and thus its type, agree with the original standard lift after the already proved shift conjugation. Positive moving oscillator energy remains present for every nonidentity power. The standard cyclic construction therefore gives the stated actual holomorphic orbifold.

The new fixed summand \(J\) is unimodular and nonzero. Primitive vectors and dual integral vectors give pairing-one Heisenberg currents in the tensor factor \(V_J\), with integral charges in every canonical sector. The previously established intrinsic current theorem therefore applies. This is the reason the explicit \(r>0\) condition is needed for the reference orbifold's twenty-four-divisibility claim.

For \(r=8\), the auxiliary \(D_H\) is even unimodular of rank sixteen. The [rank-sixteen classification](2026-10-06-rank16-swap-review.md#underlying-lattice) leaves \(E_8^2\) and \(D_{16}^+\). A lattice automorphism of the latter preserves its root system and is a signed coordinate permutation. An order-three signed permutation on sixteen coordinates has a one-cycle, on which its sign must be positive. Hence it has a nonzero fixed vector and cannot be the fixed-point-free action on \(D_H\). Thus \(D_H\cong E_8^2\), and \(F_H\cong E_8^3\).

Consequently the actual ordinary lattice character factors as

\[
Z_{L_H}=Z_{F_H}Z_{C_H}=jP_{C_H}(j),\qquad P_{L_H}(0)=0.
\]

This consequence was appended to the new candidate with the research lead's authorization. It holds for every allowed choice of \(H\). The critical comparison with the original lattice remains a separate problem.

## Narrow primary-source check

The primary [Höhn–Mason table](https://arxiv.org/html/1505.06420#S4) was reopened directly. Table 1, row 22, lists rank eight and genus \(3^{+8}\). The cyclic-subgroup table in the same section identifies an order-three element with rank eight and lattice number 22. Thus these entries concern an actual order-three Leech-lattice isometry.

Here is the scaling inference explicitly. A Gram matrix \(G\) of that fixed lattice has Smith factors all equal to three, since its rank and discriminant-group length are both eight and its discriminant group is \((\mathbb Z/3)^8\). Hence \(G=3G_0\) with \(G_0\) integral and determinant one. Its diagonal entries are even, since those of \(G\) are even and three is odd. Therefore \(G_0\) is positive even unimodular of rank eight and represents \(E_8\). The fixed lattice is \(E_8(3)\).

This verifies the asserted actual pair \((B,\tau)\) with \(B\) Leech. It does not construct an ambient balanced order-nine \(L\) for that pair, and it rules out an inference that the fixed-rank condition alone forces \(B=E_8^3\).

## Review

The finite signs, split quotient, global norm-image identity, fixed summand, intersection indices, standard-lift scope, and exact polynomial factorization were independently recomputed. The primary check is limited to the two specified table entries and their scaling inference. The complete saved source passes this review. The author read back this review after saving it. No frozen theorem or numerical certificate was changed or rerun.
