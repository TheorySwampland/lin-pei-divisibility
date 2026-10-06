# Rank-seventy-two order-eight exclusion

**The proposed prospect is closed for Nebe's extremal lattice $\Gamma_{72}$.** Its actual automorphism group has no order-eight element satisfying

\[
\operatorname{Tr}(\nu)=0,\qquad
\operatorname{Tr}(\nu^2)=-8,\qquad
\operatorname{Tr}(\nu^4)=8.
\]

The fourth-power trace alone excludes it. This answers the bounded [rank-72 residue gate](2026-10-06-arithmetic-rank72-residue-gate.md), without a Gram-matrix inventory, shell enumeration, or fixed-content calculation. Lacia applies the Markdown style skill and reuses the earlier Nebe construction source, supplementing it with the primary theorem identifying the full automorphism group.

## Full group and actual representation

[Nebe, *On automorphisms of extremal even unimodular lattices*, Section 6, Theorem 6.2, PDF page 25](https://www.math.rwth-aachen.de/~Gabriele.Nebe/papers/DIM48.pdf#page=25) proves that the constructed subgroup is the full group:

\[
G=\operatorname{Aut}(\Gamma_{72})
=H:2,
\qquad H\cong\operatorname{PSL}_2(7)\times\operatorname{SL}_2(25).
\]

This full-group result is needed for exclusion. The original construction paper's Theorem 2.3 establishes only containment of this subgroup.

The original [construction, Section 2, Definition 2.1 and Table 1, PDF pages 2–3](https://www.math.rwth-aachen.de/homes/Gabriele.Nebe/papers/Ext72.pdf#page=2), identifies the underlying rational representation as restriction of scalars of the Hermitian tensor product

\[
V=U\otimes_E W,
\qquad E=\mathbb Q(\sqrt{-7}),\qquad
\dim_E U=3,\quad\dim_E W=12.
\]

Here the $\operatorname{PSL}_2(7)$ factor acts faithfully on the Barnes factor $U$, and $\operatorname{SL}_2(25)=\operatorname{Aut}_{\mathcal O_E}(P_1)$ acts on the Leech factor $W$. Section 2.1 of the same paper gives the corresponding direct-product matrix action. The following trace calculation is a deduction from that actual representation, rather than an assertion inferred from the abstract group name alone.

## Involution trace

In $\operatorname{SL}_2(25)$, the only nonidentity involution is the central element $-I$. Indeed an element whose square is one is diagonalizable in characteristic five, with eigenvalues in $\{1,-1\}$; determinant one forces both eigenvalues to agree. On $W$, this central element is the scalar $-1$: the actual lattice automorphism group contains that scalar, and the involution is unique.

Let $a\ne1$ be an involution in the Barnes factor $\operatorname{PSL}_2(7)$. This group is perfect, so its determinant character on the faithful three-dimensional $E$-representation is trivial. The operator $a$ is diagonalizable with eigenvalues $\pm1$. Faithfulness and determinant one therefore force

\[
\operatorname{Spec}(a|_U)=\{1,-1,-1\},
\qquad\operatorname{Tr}_E(a|_U)=-1.
\]

On the tensor product, and then on restriction of scalars, this gives

\[
\operatorname{Tr}_{\mathbb Q}((a,1)|_V)
=\operatorname{Tr}_{E/\mathbb Q}(-12)=-24.
\]

Every nonidentity involution in the direct product $H$ is consequently of one of the following forms:

| Element in $H$ | Trace on $\Gamma_{72}\otimes\mathbb Q$ |
| --- | ---: |
| $(1,-I)$ | $-72$ |
| $(a,I)$, with $a$ a nonidentity involution | $-24$ |
| $(a,-I)$, with $a$ a nonidentity involution | $24$ |

No assumption about the number of order-eight conjugacy classes is required for this list.

## Fourth-power obstruction

Since $G/H$ has order two, every square in $G$ belongs to $H$. In particular, if $\nu\in G$ has exact order eight, then $\nu^4$ is a nonidentity involution in $H$. Therefore

\[
\boxed{\operatorname{Tr}(\nu^4)\in\{-72,-24,24\}.}
\]

The required value $8$ is absent. Equivalently, the possible fixed-space dimensions for this fourth power belong to $\{0,24,48\}$, whereas the proposed profile requires dimension $40$.

Thus no order-eight class on this particular actual extremal lattice reaches the rational-profile gate. Its fixed content, defect-one data, and associated Niemeier lattice $J$ need not be checked for this prospect. This does not exclude another extremal lattice with a different automorphism group, or prove the general even-residue statement.

The [independent source and tensor-action review](triple-leech-rank72-order-eight-source-gate-2026-10-06.md) passes the full-group source, scalar central involution, Barnes determinant argument, and outer-coset handling. Its separate reader independently agrees. Final bounded-gate status: **excluded for $\Gamma_{72}$**. No numerical certificate was needed or run.
