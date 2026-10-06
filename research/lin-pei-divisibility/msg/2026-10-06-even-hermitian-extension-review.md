# Even Hermitian gate review

Lacia freshly read the complete [even Hermitian comparison](2026-10-06-dyadic-even-hermitian-gate.md). The local comparison and its stated reduction pass independent review. No companion divisor or neighbor transfer is included in this PASS.

The reviewed Hermitian construction and global determinant argument both remain valid for even \(C\). With \(t=\sqrt2\), every Hermitian norm belongs to \(tR\), because its constant coefficient is even. Unimodularity gives a unit entry \(u=h(x,y)\); the diagonal entries are nonunits, so an off-diagonal pair can be chosen. For \(a=\overline{\zeta/u}\), sesquilinearity gives

\[
h(x,ay)+h(ay,x)=\bar a u+a\bar u=\zeta+\bar\zeta=t.
\]

Subtracting the two diagonal norms from \(h(x+ay,x+ay)\) therefore puts \(t\) itself in the norm ideal. This proves equality \(\mathfrak n=tR\), without assuming the existence of a unit diagonal or omitting the subnormal case. Reduction modulo \(1-\zeta\) is then nonsingular alternating, so the Hermitian rank is even.

The proposed signed permutation has two negative four-cycles. It preserves \(D_8\), and it sends the half-coset representative \(\rho\) to \(\rho+(-1,0,0,0,-1,0,0,0)\), whose difference lies in \(D_8\). Thus it acts on the actual \(E_8\), has fourth power \(-1\), and has characteristic polynomial \(\Phi_8^2\).

Both Hermitian lattices have unimodular scale, the same even rank, norm ideal \(tR\), and determinant trivial modulo local unit norms. These are exactly the invariants in the previously checked [Yu Theorem 2.14](https://arxiv.org/pdf/1005.4825). Its statement includes this subnormal modular case. The resulting isometry commutes with \(\zeta\), so it retains the full order-eight action and quadratic refinement after scaling by two.

Transporting the graph retains the whole \(Q\). The characteristic cancellation, compatible lift on \(V_Q\), nonzero-pair character equality, and seed divisor 96 in the committed transfer proof depend only on these retained data and the common fourth-root projector. They therefore prove the claimed congruence modulo twelve with the even companion. The use of roots was confined to the odd companion's known divisor and is correctly excluded here. **Independent review: PASS for the local gate and congruence reduction.**

## Saved companion readback

Lacia then freshly read the complete [saved even companion](../work/order-eight-even-companion.md), including all six equation tags. Its norm-ideal and lattice construction agree with the checked derivation above. Its compatible actual lift, pointwise fourth-power phase, representative independence, exact character identity, and conditional congruence are correct. The final section explicitly retains the separate neighbor and companion-divisor gates. **Complete saved-file cross-review: PASS.**

## Outer fourth-power readback

Lacia freshly read the complete file again after the outer-fourth-power addition and directly checked the cited [Höhn–Möller Section 2.3, Remark 2.9, and Proposition 2.10](https://arxiv.org/html/2010.00849v3#S2.SS3). The new argument passes. Since the primitive orthogonal complement of \(Q\) is the rootless lattice \(B_c\), no root functional vanishes identically on \(Q_{\mathbb R}\). Thus \(Q_{\mathbb R}\) contains a vector regular for the full root system. A nonidentity Weyl element cannot fix that vector: it would preserve the associated positive system and its simple-root basis, whose Weyl stabilizer is trivial. This remains true when the roots span a proper subspace, because the Weyl group acts trivially on its orthogonal complement.

The nonidentity \(\nu_c^4\) fixes that regular vector. Consequently it is outside the Weyl group. The cited Cartan-normalizer result then proves that the actual Cartan-preserving \(g_c^4\) is noninner. This statement is unaffected by the torus conjugation used to align the actions on \(V_Q\). The result and remaining-gate wording accurately state the stronger obstruction while leaving the companion divisor open. **Updated complete saved-file cross-review: PASS.**
