# A complete local branching relation at the relevant prime

Research date: 2026-10-25. This continuation studies how the [rank-four ruling relation](lagrangian-ruling-transfer.md) extends inside a larger pointed conformal base. It proves a complete relation theorem in split rank six at each relevant prime, two and three, including every prime-power modulus. The finite calculation concerns universal branching matrices, not a scan of VOA examples. Actual endpoint existence uses the author [completion CFT theorem](holomorphic-completion-cft.md); endpoint values and a suitable base for an arbitrary target are not supplied.

## The finite quadratic space

Let \(p\in\{2,3\}\), \(E=\mathbb F_p^4\), and equip \(D=\Lambda^2E\) with the split Pfaffian quadratic form. In exterior coordinates it is

\[
q(x)=x_{12}x_{34}-x_{13}x_{24}+x_{14}x_{23}.
\tag{1}
\]

This formula is used also in characteristic two. In particular, the quadratic form is not defined there by dividing \(x\wedge x\) by two.

Write \(\mathscr P,\mathscr L,\mathscr H\) for the points, lines, and planes of \(\mathbb P(E)\). Their cardinalities are

\[
v=|\mathscr P|=|\mathscr H|=p^3+p^2+p+1,
\qquad
b=|\mathscr L|=(p^2+1)(p^2+p+1).
\tag{2}
\]

The maximal totally singular subspaces of \(D\) are exactly

\[
I_P=P\wedge E\quad(P\in\mathscr P),
\qquad
J_H=\Lambda^2H\quad(H\in\mathscr H).
\tag{3}
\]

Here \(P\) and \(H\) in (3) denote the corresponding vector subspaces of dimensions one and three. A nonzero singular line in \(D\) is a decomposable wedge, hence corresponds to a line \(\ell\in\mathscr L\). Its containment in (3) is exactly \(P\subset\ell\) or \(\ell\subset H\).

For completeness, the classification (3) can be seen without a group-theoretic theorem. Pairwise perpendicular decomposable wedges correspond to pairwise intersecting lines of projective three-space. If three such lines do not have a common point, they lie in a common plane, and every line meeting all three lies in that plane. Otherwise the family is a star through their common point. A maximal three-dimensional totally singular vector subspace therefore has one of the two forms in (3).

## The local relation and its matrix

Define the two line-incidence matrices

\[
B_{\ell,P}=\mathbf1_{P\subset\ell},
\qquad C_{\ell,H}=\mathbf1_{\ell\subset H},
\qquad A=(B\ C),\qquad R=(B\ {-C}).
\tag{4}
\]

Thus \(A\) is the branching indicator matrix on nonzero singular lines. The row \(r_\ell\) of \(R\) is the signed combination

\[
r_\ell=
\sum_{P\subset\ell}[I_P]
-\sum_{H\supset\ell}[J_H].
\tag{5}
\]

There are \(p+1\) terms on each side. All these maximal singular subspaces contain the singular point corresponding to \(\ell\), and their images in its perpendicular quotient form the two rulings of a split four-dimensional quadratic space. Equation (5) is therefore precisely the local rank-four ruling relation.

For any two projective lines, the number of common points equals the number of common containing planes: it is \(p+1\) for equal lines, one for distinct intersecting lines, and zero for skew lines. Consequently

\[
BB^{\mathsf T}=CC^{\mathsf T},
\qquad AR^{\mathsf T}=0.
\tag{6}
\]

Each row of \(R\) also has coefficient sum zero, so the zero element of \(D\) gives the same identity. Every nonsingular element belongs to no support. Thus (6) is an equality of full branching functions on \(D\), not merely a relation after forgetting the vacuum component.

## Rational exactness

Over \(\mathbb Q\),

\[
B^{\mathsf T}B=p(p+1)I_v+\mathbf1_v\mathbf1_v^{\mathsf T}.
\tag{7}
\]

Its diagonal entry counts \(p^2+p+1\) lines through a point; each off-diagonal entry is one. This matrix is positive definite, so \(B\), and hence both \(A\) and \(R\), have rank at least \(v\). Equation (6), with their common column count \(2v\), gives the reverse bound. Therefore

\[
\operatorname{rank}_{\mathbb Q}A
=\operatorname{rank}_{\mathbb Q}R=v,
\qquad
\ker_{\mathbb Q}A=\operatorname{im}_{\mathbb Q}R^{\mathsf T}.
\tag{8}
\]

Thus local ruling relations generate every rational branching relation in this rank-six base. Rational exactness alone would not justify division at a relevant prime. The next step addresses that issue.

## Exactness at two and three

Put \(\mathcal R=\mathbb Z_{(p)}\). The [exact certificate](klein-branching-certificate.py) specifies a \(v\)-by-\(v\) minor of \(R\) whose determinant is

\[
\begin{array}{c|c|c|c}
p&v&b&\det\text{ selected minor}\\\hline
2&15&35&-1\\
3&40&130&128
\end{array}
\tag{9}
\]

The numbering is fully fixed in that file: normalize projective vectors by making their first nonzero coordinate one, sort them lexicographically, and sort each projective line by its ordered point indices. Plane indices use the same normalized list for their normal covectors. The script lists the selected row and column indices, constructs the integer matrices, and evaluates the determinants by fraction-free elimination. It uses no numerical approximation or external package.

Both determinants in (9) are units in \(\mathcal R\). Combined with (8), this proves that the image of \(R^{\mathsf T}\) is a direct summand of rank \(v\) in \(\mathcal R^{2v}\). Because \(A\) differs from \(R\) only by signs on its last \(v\) columns, it also has a unit rank minor and split image. The containment (6) and equality of ranks now give

\[
\boxed{\ker_{\mathcal R}A=\operatorname{im}_{\mathcal R}R^{\mathsf T}.}
\tag{10}
\]

The image of \(A\) is free and split in its target. Tensoring the resulting split exact sequences with \(\mathcal R/p^e\mathcal R\) therefore remains exact for every \(e\ge1\):

\[
\boxed{
\ker\!\left(A:(\mathbb Z/p^e)^{2v}\longrightarrow(\mathbb Z/p^e)^b\right)
=\operatorname{im}\!\left(R^{\mathsf T}:(\mathbb Z/p^e)^b
\longrightarrow(\mathbb Z/p^e)^{2v}\right).
}
\tag{11}
\]

The omitted zero-element row remains automatic modulo \(p^e\). Summing the line rows of \(A\) gives \((p^2+p+1)\) times that row, and this coefficient is a unit modulo \(p^e\). Hence (11) concerns the complete branching functions, including the common vacuum coefficient.

**Conclusion.** Every exact relevant-prime branching relation, and every relation modulo a power of that prime, among these \(2v\) Lagrangian supports is generated by the local rank-four ruling relations. At two this includes the required modulus four. There is no further relation produced merely by passing to a larger denominator-free linear combination within this rank-six base.

## Actual VOA consequence

Suppose \(U\) is an actual strongly rational conformal subalgebra of a target holomorphic VOA of central charge \(24n\), with pointed ribbon category the split metric group \(D\) above. Here the finite quadratic form (1) is interpreted through the twist \(\exp(2\pi i q/p)\). The actual isotropic extensions and the [completion CFT theorem](holomorphic-completion-cft.md) supply an eligible holomorphic VOA \(V_L\) for every support in (3). Write \(\chi_a\) for the actual simple \(U\)-module characters. Then

\[
Z_{V_L}=\sum_{a\in L}\chi_a,
\qquad
\sum_{P\subset\ell}Z_{V_{I_P}}
=\sum_{H\supset\ell}Z_{V_{J_H}}.
\tag{12}
\]

The equality is coefficientwise over the integers. It requires neither a prime-integral modular matrix nor evaluation at an elliptic point. It follows from the full branching identity itself.

More generally, (11) classifies all relations modulo \(p^e\) that hold at the level of these labelled branching functions. Such a relation induces a congruence of the actual characters and of their critical dimensions. Conversely, additional character coincidences can yield relations absent from the branching functions; the theorem does not exclude those analytic coincidences.

For example, a local relation containing a specified target with coefficient one transfers its required prime-power divisibility if all its other endpoint values are controlled. The rank-six theorem shows how any branching-level transfer using the whole set of \(2v\) endpoints decomposes into the same local moves without dividing by \(p\). It does not assert that the intermediate values become known during that decomposition.

The same relation module persists after adjoining a fixed Lagrangian support \(K\) in an independent factor: the map \(f\mapsto f\otimes\mathbf1_K\) has an integral left inverse by evaluation at the zero element of the extra factor. Thus restricting to endpoints \(L\oplus K\) neither destroys a relation nor creates a new one. Allowing genuinely entangled supports lies outside this restricted tensor statement.

## Research boundary

This is a complete finite relation calculation for a supplied split rank-six pointed base at the two primes relevant to Lin–Pei. It strengthens the local ruling identity by proving integral saturation at the relevant prime and by controlling every prime-power reduction. It does not construct such a base inside an arbitrary target, determine the other endpoint values, or prove a critical dimension congruence without those inputs. The universal divisibility statement remains unresolved.

The subsequent [branching discriminant calculation](branching-discriminant.md) determines the quotient between these exact relations and the necessary congruence vectors left by constant modular deformations. It isolates a whole-ruling prime-square direction and its actual cyclic-orbifold expression. Those necessary possibilities are not additional divisibility laws.
