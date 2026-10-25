# Lagrangian ruling transfer

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. This note gives an exact relation among actual holomorphic extensions over a split rank-four pointed base. It works at the relevant prime, has no denominator, and is independent of the modular-lattice premise in the [rectangular relation](nonunitary-rectangular-transfer.md). It does not supply such a base or controlled comparison endpoints for every target. The result and the sharp local limitation below are author derivations, without a separate independent review or a family scan.

## Actual extension premise

Let \(U\) be a strongly rational CFT-type VOA of central charge \(24n\), \(n\ge1\), embedded conformally in at least one strongly rational holomorphic CFT-type VOA. Suppose its actual ribbon category is the standard pointed metric category

\[
\operatorname{Rep}(U)\simeq\mathcal C(D,q),
\qquad
D=\operatorname{Mat}_{2\times2}(\mathbb F_p),
\qquad
q(X)=\frac{\det X}{p}\pmod{\mathbb Z},
\tag{1}
\]

where \(p\) is any prime. This is the split nondegenerate quadratic space of dimension four, with its quadratic values embedded in \(\mathbb Q/\mathbb Z\). The formula includes \(p=2\); its polar form remains nondegenerate.

The existing [actual isotropic-extension theorem](../../lin-pei-divisibility/work/pointed-extension-prime-transfer.md#actual-isotropic-extension) supplies a strongly rational CFT-type VOA

\[
V_L=\bigoplus_{x\in L}U_x
\tag{2}
\]

for every Lagrangian plane \(L\subset D\). It is holomorphic because \(L=L^\perp\). All extensions in this note are these actual embedded extensions, not formal sums of characters. No unitarity assumption is made. The [general completion theorem](holomorphic-completion-cft.md) now gives another route to the needed CFT-type endpoint conclusion; the previously established pointed theorem already suffices here.

There is a relative version. If the original metric group is \(D_0\), and an isotropic subgroup \(K\subset D_0\) has

\[
(K^\perp/K,\bar q)\cong(D,q),
\tag{3}
\]

first pass to the actual extension \(U_K\). Its category is (1). The inverse images of the planes below are Lagrangians of \(D_0\), and every identity below is an identity among their actual extensions of \(U_K\), hence also of the original base. Equation (3) retains a concrete common conformal base and does not assert an abstract Witt-to-VOA realization.

## Two rulings

For projective lines \(a,b\in\mathbb P^1(\mathbb F_p)\), choose nonzero representatives \(u_a,v_b\in\mathbb F_p^2\) and set

\[
L_a^+=\{u_a v^{\mathsf T}:v\in\mathbb F_p^2\},
\qquad
L_b^-=\{u v_b^{\mathsf T}:u\in\mathbb F_p^2\}.
\tag{4}
\]

Each is a two-dimensional isotropic space, hence a Lagrangian. They are the two rulings of the split quadric. Every nonzero isotropic matrix has rank one and unique column and row lines, so it belongs to exactly one \(L_a^+\) and exactly one \(L_b^-\). These are all the Lagrangian planes: if two independent rank-one matrices \(uv^{\mathsf T}\) and \(u'v'^{\mathsf T}\) span an isotropic plane, then

\[
\det(uv^{\mathsf T}+u'v'^{\mathsf T})
=\det(u,u')\det(v,v')=0.
\]

Thus they share a column line or a row line, and their plane is one of (4).

Let \(\mathbf1_L\in\mathbb Z^D\) be a support indicator. A nonzero isotropic vector occurs once on each side of the following identity; an anisotropic vector occurs on neither side; and zero occurs \(p+1\) times on each side. Therefore

\[
\boxed{
\sum_{a\in\mathbb P^1(\mathbb F_p)}\mathbf1_{L_a^+}
=
\sum_{b\in\mathbb P^1(\mathbb F_p)}\mathbf1_{L_b^-}.}
\tag{5}
\]

Pairing (5) with the actual ordinary-character column of \(U\) gives an equality of holomorphic VOA characters,

\[
\boxed{\sum_a Z_{V_{L_a^+}}=\sum_b Z_{V_{L_b^-}}.}
\tag{6}
\]

In particular, at every conformal grade \(m\),

\[
\sum_a\dim(V_{L_a^+})_m
=\sum_b\dim(V_{L_b^-})_m.
\tag{7}
\]

This is an exact integer relation, not merely an elliptic congruence. All coefficients are units modulo every integer. It uses neither integrality of the modular \(S\)-matrix in the character basis nor division by \(p\).

If one endpoint is the target and the other \(2p+1\) endpoint values at grade \(n\) are divisible by the required integer, then (7) proves the same divisibility for the target. More generally, controlling the signed sum of the other values modulo that integer suffices. At \(p=2\), the relation has three endpoints on each side and retains modulus four. At \(p=3\), it has four on each side and retains modulus three. Their actual index changes can be powers of the relevant prime, so the [prime-avoiding path obstruction](holomorphic-structural-route.md) does not prohibit this relation.

### Unique integral support relation

Equation (5) generates all integer linear relations among the \(2(p+1)\) support rows in (4). Indeed, suppose

\[
\sum_a c_a\mathbf1_{L_a^+}
+\sum_b d_b\mathbf1_{L_b^-}=0.
\tag{8}
\]

Every pair \((a,b)\) meets in the nonzero line spanned by \(u_a v_b^{\mathsf T}\). Evaluation on any nonzero vector there gives \(c_a+d_b=0\). Consequently all \(c_a\) equal one integer \(c\), and every \(d_b=-c\). The coordinate at zero then vanishes automatically. The same proof works over any coefficient ring.

This is a statement about branching rows. The actual character functions can have further linear relations if distinct module characters coincide; none are assumed here.

## Rank-two abelian gauging interpretation

Suppose a target \(V\) carries a faithful anomaly-free action of

\[
G\cong(\mathbb Z/p\mathbb Z)^2,
\tag{9}
\]

and fix one coherent anomaly trivialization. The fixed VOA \(U=V^G\) is strongly rational by the finite-solvable orbifold theorem. Use the resulting standard double labeling

\[
D=G\oplus G^*,
\qquad q(g,\chi)=\chi(g)/p.
\tag{10}
\]

This is the same split rank-four metric space as (1). The natural double equivalence and the twist-normalization issue are recorded in the [finite-group character argument](../../lin-pei-divisibility/work/finite-group-elliptic-congruence.md#ribbon-normalization). Here the [conformal-base theorem](nonunitary-extension.md#conformal-subalgebra-theorem) supplies positive categorical dimensions; the unique positive pointed ribbon structure agrees with the standard one in (10). Thus the pointed extension construction applies below without adding a unitary premise.

One ruling consists of the electric support \(E=\{0\}\oplus G^*\) and the \(p\) graphs

\[
M_\beta=\{(g,\beta(g,-)):g\in G\},
\qquad
\beta\in\Lambda^2G^*.
\tag{11}
\]

Here \(\Lambda^2G^*\) has \(p\) elements, including zero. These are the full-group magnetic extensions for the \(p\) discrete-torsion choices. The other ruling consists of

\[
K_H=H\oplus\operatorname{Ann}(H),
\qquad H\le G,\quad\dim_{\mathbb F_p}H=1.
\tag{12}
\]

The electric endpoint is \(V\). The endpoint at \(K_H\) is the canonical cyclic \(H\)-orbifold for the restricted coherent normalization: in each \(g\in H\) sector, its \(G\)-character labels are precisely those trivial on \(H\). Write these endpoints as \(V_H\), and the graph endpoints as \(V_{G,\beta}\). Equation (6) becomes

\[
\boxed{
Z_V+\sum_{\beta\in\Lambda^2G^*}Z_{V_{G,\beta}}
=\sum_{\substack{H\le G\\|H|=p}}Z_{V_H}.}
\tag{13}
\]

The character formula also proves (13) directly. For compatible twisted traces \(F_{g,h}\), finite Fourier orthogonality gives, after an immaterial sign choice for \(\beta\),

\[
\begin{aligned}
\sum_\beta Z_{V_{G,\beta}}
&=\frac1{p^2}\sum_{g,h\in G}
\left(\sum_\beta e^{2\pi i\beta(g,h)/p}\right)F_{g,h}\\
&=\frac1p\sum_{g\wedge h=0}F_{g,h}.
\end{aligned}
\tag{14}
\]

Every nonzero dependent pair lies in exactly one line \(H\), while \((0,0)\) lies in all \(p+1\) lines. Therefore

\[
\sum_{|H|=p}Z_{V_H}
=\frac1p\sum_{g\wedge h=0}F_{g,h}+F_{0,0},
\tag{15}
\]

which is (13). Equations (14)–(15) are a proof over characteristic zero of an exact integral identity between actual character sums. Their intermediate averages are not being reduced modulo \(p\).

The local support proof is stronger for bookkeeping: it establishes the relation separately on every simple \(U\)-summand and fixes all discrete-torsion and subgroup compatibilities at once. Full anomaly triviality in (9) is retained; the note does not replace it by a collection of local choices.

## Exact limitation from constant modular deformation

The relation crosses the relevant prime, but its endpoints' existence does not by itself provide the needed divisibility. There is a precise local obstruction to extracting further congruences from the ordinary character data.

In the standard pointed representation, every Lagrangian indicator \(\mathbf1_L\) is fixed by both modular generators. Twist invariance follows from \(q|_L=0\). For the Fourier matrix, with \(b\) the polar form of \(q\),

\[
(S\mathbf1_L)(x)
=\frac1{p^2}\sum_{y\in L}e^{-2\pi ib(x,y)}
=\mathbf1_{L^\perp}(x)=\mathbf1_L(x).
\tag{16}
\]

If \(f\) is the actual ordinary-character column of \(U\), then for every integer \(t\ge0\)

\[
f^{(L,t)}=f+t\mathbf1_L
\tag{17}
\]

has the same modular representation, integral nonnegative Fourier coefficients, rational exponents, and vacuum leading term. The new terms are constants in the normalized characters, hence have conformal weight \(n>0\); they do not create new weight-zero vectors. No polar term is changed. The twists and all high-temperature character ratios are unchanged. These are formal character data, not asserted VOA modules.

The endpoint values change under (17) by

\[
\dim(V_K)_n\longmapsto
\dim(V_K)_n+t\,|K\cap L|.
\tag{18}
\]

Thus any congruence derived solely from this modular, grading, coefficient-positivity, and branching information must annihilate the intersection matrix

\[
M_{K,L}=|K\cap L|.
\tag{19}
\]

Order the supports by their two rulings, and set \(r=p+1\). Same-ruling distinct planes intersect only at zero, opposite-ruling planes intersect in a line, and each plane has \(p^2\) vectors. Hence

\[
M=
\begin{pmatrix}
(p^2-1)I_r+J_r&pJ_r\\
pJ_r&(p^2-1)I_r+J_r
\end{pmatrix},
\tag{20}
\]

where \(J_r\) is the all-ones matrix.

**Proposition.** For every \(e\ge1\), the kernel of \(M\) over \(R_e=\mathbb Z/p^e\mathbb Z\) consists exactly of vectors

\[
\boxed{
(a\mathbf1_r,b\mathbf1_r),
\qquad p(a+b)=0\text{ in }R_e.}
\tag{21}
\]

To prove it, subtract two coordinates in one ruling of \(Mc=0\). Their difference is \((p^2-1)(c_i-c_j)\). Since \(p^2-1\) is a unit in \(R_e\), all coefficients in each ruling are equal. For \(c=(a\mathbf1_r,b\mathbf1_r)\), each first-block coordinate is

\[
\bigl(p^2-1+(p+1)\bigr)a+p(p+1)b
=p(p+1)(a+b),
\]

and the second block gives the same quantity. Since \(p+1\) is also a unit, this is exactly (21).

Equivalently, this necessary-congruence module is generated by the exact ruling relation and one prime-order vector:

\[
\ker(M\bmod p^e)
=R_e(\mathbf1_r,-\mathbf1_r)
+R_e(0,p^{e-1}\mathbf1_r).
\tag{22}
\]

At three, any putative congruence modulo three consistent with these formal deformations must therefore have constant coefficients on each ruling. Beyond the exact equality, there is at most the possibility of divisibility of a whole ruling sum by three. Equation (22) does not prove that additional divisibility.

At two and modulus four, the necessary condition is especially restrictive:

\[
\ker(M\bmod4)
=(\mathbb Z/4)(\mathbf1_3,-\mathbf1_3)
+(\mathbb Z/4)(0,2\mathbf1_3).
\tag{23}
\]

The second generator would say only that the whole ruling sum is even. It does not provide its divisibility by four. Any possible modulo-four relation having a unit coefficient at one endpoint must have unit coefficients at all six endpoints, constant on each ruling and opposite modulo two. In particular, no nonzero congruence between only two endpoint values can follow from these character data. This remains true after every local Lagrangian endpoint is made available.

The deformation obstruction does not rule out extra relations using actual products, particular conformal embeddings, or additional information about the endpoint characters. It identifies exactly what those extra data must accomplish in this local configuration.

## Scope for the original problem

The theorem supplies an exact comparison across relevant-prime steps and a concrete nonunitary-eligible realization of all its endpoints over a supplied pointed base. It also proves that the local integral branching relation is unique, and identifies the full necessary congruence kernel surviving constant modular deformations at every \(p\)-power.

For universal Lin–Pei, a target must still be placed at one of these actual endpoints, and the signed values at the other endpoints must be controlled. An arbitrary target need not possess the rank-two abelian action in (9), and the categorical construction does not create that action. Tensoring with a seed while retaining the target factor has the established [factorization limitation](common-base-construction.md#tensor-construction-with-a-retained-factor). The fixed-base path lower bound remains valid; the present relation compares several endpoints simultaneously rather than building a prime-avoiding path.

No proof of the full divisibility proposition or counterexample satisfying its hypotheses is claimed.
