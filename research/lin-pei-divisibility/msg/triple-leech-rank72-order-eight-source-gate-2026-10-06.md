# Rank-seventy-two order-eight source gate

## Result

The known extremal lattice \(\Gamma_{72}\) cannot realize the trace profile in the [arithmetic residue gate](2026-10-06-arithmetic-rank72-residue-gate.md). Every order-eight automorphism \(\nu\) of this lattice satisfies

\[
\operatorname{Tr}(\nu^4)\in\{-72,-24,24\},
\]

whereas the proposed profile requires \(\operatorname{Tr}(\nu^4)=8\). The first two traces need not be checked. This conclusion concerns this particular lattice, not all possible extremal lattices of rank 72.

## Full group source

[Gabriele Nebe, *On automorphisms of extremal even unimodular lattices*, §6, Theorem 6.2, PDF page 25](https://www.math.rwth-aachen.de/~Gabriele.Nebe/papers/DIM48.pdf#page=25), proves

\[
G:=\operatorname{Aut}(\Gamma_{72})
=U\cong\bigl(\mathrm{SL}_2(25)\times\mathrm{PSL}_2(7)\bigr):2.
\]

The proof identifies the explicitly constructed subgroup \(U\) with the full group; thus the product subgroup used below really has index two in \(G\). Lemma 6.1 determines the normalizer of the \(\mathrm{SL}_2(25)\) factor, and Theorem 6.2 invokes the classification of finite simple groups to obtain equality. The [arXiv record 1212.0865](https://arxiv.org/abs/1212.0865) uses the earlier title *On automorphisms of extremal even unimodular lattices of dimension 48*; its abstract expressly includes the rank-72 group determination.

By comparison, [Nebe, *An even unimodular 72-dimensional lattice of minimum 8*, Theorem 2.3, PDF page 4](https://www.math.rwth-aachen.de/homes/Gabriele.Nebe/papers/Ext72.pdf#page=4), establishes containment of \(U\). That construction theorem alone would not exclude extra automorphisms outside \(U\).

## Actual representation

[The construction paper, §2, Definition 2.1 and Table 1, PDF pages 2–3](https://www.math.rwth-aachen.de/homes/Gabriele.Nebe/papers/Ext72.pdf#page=2), supplies the required representation, not just an abstract group name. Put \(E=\mathbb Q(\sqrt{-7})\). The Barnes lattice has rank three over its integer ring and Hermitian automorphism group \(\pm\mathrm{PSL}_2(7)\). The selected Hermitian Leech lattice \(P_1\) has rank twelve over that ring and automorphism group \(\mathrm{SL}_2(25)\). Their tensor product, with scalars restricted to \(\mathbb Q\), gives \(\Gamma_{72}\). Consequently the actual index-two subgroup is

\[
H=\mathrm{PSL}_2(7)\times\mathrm{SL}_2(25),
\qquad
\mathbb Q\otimes\Gamma_{72}
\cong\operatorname{Res}_{E/\mathbb Q}(V_3\otimes_E V_{12}).
\]

The scalar \(-I\) on \(P_1\) is the central involution of its \(\mathrm{SL}_2(25)\) group, so \((1,-I)\) acts as \(-I_{72}\).

## Trace exclusion

The following is a direct deduction from these source facts.

If \(\nu\in G\) has order eight, then \(\nu^2\in H\) because \(G/H\) has order two. Hence \(z=\nu^4\in H\) is a nonidentity involution. Write \(z=(a,b)\). Then \(a^2=b^2=1\).

In \(\mathrm{SL}_2(25)\), a matrix satisfying \(b^2=I\) is diagonalizable over \(\mathbb F_{25}\), since the characteristic is odd. Its eigenvalues are \(\pm1\); determinant one forces them to agree. Thus \(b=I\) or \(b=-I\).

For a nonidentity involution \(a\in\mathrm{PSL}_2(7)\), its faithful three-dimensional Barnes action has determinant one: the determinant is a one-dimensional character of the perfect group \(\mathrm{PSL}_2(7)\). Its eigenvalues are therefore \(1,-1,-1\), so

\[
\operatorname{Tr}_E(a\mid V_3)=-1,
\qquad
\operatorname{Tr}_{\mathbb Q}((a,1)\mid\Gamma_{72})
=\operatorname{Tr}_{E/\mathbb Q}\bigl(12\cdot(-1)\bigr)=-24.
\]

The possibilities for the nonidentity involution \(z\) are now exhausted:

| Element of \(H\) | Rational trace on \(\Gamma_{72}\) |
| --- | --- |
| \((1,-I)\) | \(-72\) |
| \((a,I)\), \(a\ne1\), \(a^2=1\) | \(-24\) |
| \((a,-I)\), \(a\ne1\), \(a^2=1\) | \(24\) |

This also handles order-eight elements in the outer coset \(G\setminus H\): their fourth powers still lie in \(H\). No specification of the outer involution's action, character-table class enumeration, Gram matrix, shell enumeration, or fixed-lattice computation is needed. The known \(\Gamma_{72}\) prospect closes already at the rational trace gate, before the integral content, defect, and associated Niemeier lattice enter.

## Independent review

The [normal-form exclusion draft](normal-form-rank72-order-eight-exclusion-2026-10-06.md) passes this source and mathematical audit. In particular, its use of the full-group theorem, its identification of the scalar central involution, the determinant argument on the Barnes factor, and its treatment of the outer coset are all valid. A separate reviewer independently checked the same source theorem and involution argument. The equivalent fixed-space dimension list \(\{0,24,48\}\) also follows correctly from \((72+\operatorname{Tr}z)/2\).
