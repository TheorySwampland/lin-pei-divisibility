# Permutation operation and the bare twist crossing boundary

The universal permutation character route already has a complete formal obstruction in the supplied earlier work. The additional result here is that the simplest permutation OPE test does not escape that obstruction: a positive Virasoro character supplies a crossing-symmetric bare swap-twist four-point function with a nonnegative decomposition into ordinary sphere Virasoro blocks. For even central-charge parameter, the violating formal characters \(j^n+1\) therefore pass this test as well. This is an author derivation, not an independently reviewed theorem, and it constructs no counterexample VOA.

The precise target remains \(12\mid n\dim V_n\) for every strongly rational holomorphic complex VOA of central charge \(24n\). No VOA unitarity is assumed in that target. The positive forms used below belong to auxiliary Virasoro representations, whose existence follows from their central charge and highest weight; they do not assert that a hypothetical seed VOA is unitary.

## Inherited boundary

The supplied [universal permutation theorem](../../lin-pei-divisibility-2/work/universal-orbifold.md) constructs, for every formal seed \(f=j^n+1\), all centralizer-resolved permutation characters with their quantum-double modular representation, positive integral coefficients, expected quantum dimensions, a unique vacuum, and positive Virasoro-primary multiplicities. Every subgroup, every discrete-torsion sum, and every finite tower remains positive and integral. Its [modular antecedent](../../lin-pei-divisibility/work/modular-route.md#all-order-formal-obstruction) proves

\[
\operatorname{CT}(j^n+1)\equiv1\pmod{24}.
\tag{1}
\]

Thus adding another permutation group, resolving more centralizer characters, or imposing Hecke and symmetric-power integrality cannot by itself prove the target. The present calculation asks whether the first nontrivial bare-twist sphere correlator adds a constraint that those formal seeds fail.

## Exact four-point transform

Set \(c=24n\). The transposition twist for two copies has conformal weight

\[
h_\sigma=\frac c{16}=\frac{3n}{2},
\qquad c_{\mathrm{orb}}=2c=48n.
\tag{2}
\]

Let \(x=\lambda(\tau)\), with the branch on \(0<x<1\) chosen so that \(\tau\) is positive imaginary. Define

\[
\mathscr G_f(x)
=2^{-c/3}[x(1-x)]^{-c/24}f(\tau(x))
=\frac{f(\tau(x))}{[256x(1-x)]^n}.
\tag{3}
\]

This is the normalization in which a seed vacuum \(q^{-c/24}(1+\cdots)\) gives the sphere identity contribution \(x^{-2h_\sigma}(1+\cdots)\). Indeed \(q=(x/16)^2+O(x^3)\), so the leading coefficient in (3) is one.

For an irreducible seed Virasoro module of weight \(h\), let \(\chi_{c,h}\) be its ordinary character. The normalized two-replica orbifold block obeys

\[
\mathcal G_{c,h}^{(2)}(x)
=2^{8h-c/3}[x(1-x)]^{-c/24}\chi_{c,h}(\tau(x)).
\tag{4}
\]

Its leading term is \(x^{2h-2h_\sigma}\). Formula (4), the two-point Gram contraction giving it, and the distinction from an individual ordinary sphere Virasoro block are recorded in [Ares–Santachiara–Viti, arXiv:2107.13925, equations (3.18), (3.19), (3.22), and §4](https://arxiv.org/pdf/2107.13925). The argument below applies their universal two-point construction at \(c>1\), with irreducible positive-energy modules and the vacuum null relation removed.

If

\[
f=\chi_{c,0}+\sum_{h>0}a_h\chi_{c,h},
\qquad a_h\in\mathbb Z_{\geq0},
\tag{5}
\]

then the exact identity is

\[
\boxed{
\mathscr G_f=\mathcal G_{c,0}^{(2)}
+\sum_{h>0}a_h2^{-8h}\mathcal G_{c,h}^{(2)}.}
\tag{6}
\]

In particular the apparently new four-point function is a linear transform of the original character, not a new independent scalar invariant.

## Positive ordinary block decomposition

Assume the weights in (5) are nonnegative integers, the graded multiplicities are finite, and the series converges in the upper half-plane. Each \(H_h=L(c,h)\) has its positive invariant Hermitian form because \(c>1\) and \(h\geq0\). Use the irreducible vacuum module when \(h=0\). We prove that each block in (6) has nonnegative coefficients when decomposed into ordinary sphere Virasoro blocks at central charge \(2c\), with four external weights \(h_\sigma\).

The covering map for the relevant three-point amplitude is a double cover of the sphere branched at the two twist insertions. An untwisted state in \(H_h\otimes H_h\) lifts to two seed descendants on that covering sphere. Their amplitude is a two-point pairing. It therefore uses only the invariant form on \(H_h\), the action of Virasoro coordinate changes, and the Schwarzian term fixed by \(c\). It requires no multiplication between distinct seed fields.

Write the resulting linear functional on the tensor product as \(\rho_h\). In a real Virasoro descendant basis, all its coordinates are real: the two covering points and their coordinate jets can be chosen real, and \(c,h\) are real. At fixed seed levels \(r,s\), let \(G_{h,r}\) and \(G_{h,s}\) be the positive Gram matrices. Sewing to the reflected second pair of twists gives precisely

\[
\rho_{h;r,s}^{\mathsf T}
\bigl(G_{h,r}^{-1}\otimes G_{h,s}^{-1}\bigr)
\rho_{h;r,s}\ \geq\ 0.
\tag{7}
\]

Null vectors are quotiented before taking the inverse. This gives the positive tensor-product channel directly, but ordinary sphere-block positivity requires one additional decomposition.

The tensor product \(H_h\otimes H_h\) is a unitary positive-energy representation of the diagonal Virasoro algebra with central charge \(2c\). It splits, grade by grade, as an orthogonal direct sum of irreducible highest-weight modules. To see this without a completion assumption, take the orthogonal complement of all descendant spaces generated in lower grades; its elements are killed by positive Virasoro modes by adjunction. Each finite-dimensional grade therefore adds a finite-dimensional primary space. Positive energy makes this induction exhaustive.

Let \(P_{h,H}\) denote the resulting diagonal primary space of weight \(H\), equipped with its positive Gram form \(Q_{h,H}\), and let \(\rho_{h,H}\) be the restriction of the covering functional. The ordinary sphere-block coefficient contributed by that space is

\[
b_{h,H}
=\rho_{h,H}^{\dagger}Q_{h,H}^{-1}\rho_{h,H}\ \geq\ 0.
\tag{8}
\]

The covering stress-tensor transformation gives the Ward identities with external weight (2). Once the functional is fixed on a diagonal primary, those identities determine its values on every diagonal descendant. Consequently its entire descendant contribution is the standard sphere Virasoro block with coefficient (8). This proves

\[
\mathcal G_{c,h}^{(2)}(x)
=\sum_{H\geq2h}b_{h,H}
\mathcal F_{2c;h_\sigma,H}(x),
\qquad b_{h,H}\geq0,
\tag{9}
\]

where the primary normalization is absorbed into \(\rho_h\), so that \(b_{h,2h}=1\). At each fixed weight only finitely many terms occur. Combining (6) and (9) proves ordinary block positivity of \(\mathscr G_f\). The same positive Gram argument applies to the Virasoro descendants of the two external twists; it supplies no amplitudes involving arbitrary seed primaries.

All numbers in (8) are rational when \(c,h\) are integers and rational descendant coordinates are used. Their denominators come from the Gram inverses. No prime-integrality claim about them is made.

## Crossing and formal violation

Take \(n\) even, so that the external twist weight is integral and no fermionic exchange convention is needed. Since \(f\in\mathbb Z[j]\), formula (3) is rational in \(x\). The relation

\[
j(\tau(x))
=\frac{256(1-x+x^2)^3}{x^2(1-x)^2}
\tag{10}
\]

and invariance of \(j\) under the anharmonic group give

\[
\mathscr G_f(1-x)=\mathscr G_f(x),
\qquad
\mathscr G_f(1/x)=x^{2h_\sigma}\mathscr G_f(x).
\tag{11}
\]

These are the sphere crossing identities in the normalization with insertion points \(\infty,1,x,0\). For general \(n\), the second equation has the conventional extra factor \((-1)^n\); the even case already supplies the required obstruction.

For the formal seed \(f_n=j^n+1\), (3) is explicitly

\[
\boxed{
\mathscr G_{f_n}(x)
=\left(\frac{(1-x+x^2)^3}{x^3(1-x)^3}\right)^n
+\frac1{[256x(1-x)]^n}.}
\tag{12}
\]

The inherited all-order primary-positivity proof supplies (5). Thus, for every even \(n\) with \(12\nmid n\), (12) has the following properties simultaneously:

* Exact rational crossing symmetry for four equal bosonic external fields of weight \(3n/2\).
* Identity coefficient one and a nonnegative rational ordinary Virasoro-block decomposition at charge \(48n\).
* Compatibility with the positive two-point forms and all Virasoro Ward identities used in the bare swap construction.
* The complete positive integral permutation character system inherited from the earlier theorem.
* Failure of the original seed character congruence by (1).

The same argument applies to the inherited weight-one-free candidate \(J^n+1\), \(J=j-744\), for even \(n\geq2\). Its positive-primary proof is in [the weight-one-free variant](../../lin-pei-divisibility/work/modular-route.md#variant-with-no-weight-one-state). Thus the obstruction does not depend on permitting a large current space.

These statements do not construct a VOA, a full family of mutually compatible OPEs, or all correlators of the proposed spectrum. They prove that this one exact four-point crossing problem, including its positive ordinary Virasoro decomposition, still cannot detect Lin–Pei. Full OPE associativity asks for compatibility among amplitudes for different external fields, which (7)–(9) do not supply.

## Small cover carrying new multiplication data

The distinction can be made geometric. For a connected cyclic degree-\(p\) cover of the sphere with \(r\) fully ramified branch points, Riemann–Hurwitz gives

\[
g=1-p+\frac{r(p-1)}2
=\frac{(r-2)(p-1)}2.
\tag{13}
\]

Four transposition twists give \(p=2,r=4,g=1\), which is exactly (3). Six transposition twists give genus two. Four order-three twists with charges \((1,-1,1,-1)\) also give genus two. Their factorization contains a seed three-point tensor, whereas the double-cover four-point factorization contains only two-point pairings. In the explicit cyclic three-replica channel, the coefficient has the form

\[
C_{abc}\,(G_a^{-1}\otimes G_b^{-1}\otimes G_c^{-1})\,C_{abc}^{\dagger}
\tag{14}
\]

with the full seed OPE tensor \(C_{abc}\). Over a nonunitary seed this is the corresponding bilinear sewing contraction, not a positive Hermitian norm. Either way, the tensor is additional information beyond the seed character.

The abstract block/cover correspondence and compatibility with sewing are rigorous for the present VOA class: [Gui, arXiv:2111.04662v3, §§2.2, 3.2 and 4](https://arxiv.org/html/2111.04662v3) identifies genus-zero permutation-twisted blocks with ordinary blocks on the branched cover, under its stated rationality and finiteness hypotheses. It is a complex-linear sewing theorem; it does not give a prime-integral lattice for (14).

There is also a rigid three-branch-point triple cover \(y^3=x(x-1)\), with genus one and \(j=0\). Evaluating its vacuum block is therefore a route to \(P_V(0)\). However, identifying a one-dimensional conformal-block space with \(\mathbb C\) leaves a nonzero scalar until a sewing normalization is specified. An arbitrary rescaling of its trilinear twisted intertwiner changes the proposed scalar while preserving the dimension of that block. The actual VOA fixes a coherent normalization only through additional intertwiner and sewing data. A divisibility conclusion needs control of that normalization over the relevant local integer ring; a complex-linear block isomorphism alone cannot supply it.

The productive permutation direction is therefore a normalized genus-two or excited-twist sewing identity with arithmetic control of the actual OPE tensor and Gram inverses. The bare swap four-point function, even with exact crossing and positivity, has reached its demonstrated limit. This result does not settle the universal proposition.
