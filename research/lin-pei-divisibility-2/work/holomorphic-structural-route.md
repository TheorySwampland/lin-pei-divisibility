# Prime cost of a pointed extension path

Research date: 2026-10-23. The [entry](../ENTRY.md) and [input guide](../input/README.md) govern this continuation. The universal Lin–Pei proposition remains unresolved. The result here is an exact lower bound on the use of a specified prime in paths through one pointed conformal base, including paths with entangled intermediate extensions after tensor stabilization. The upper-bound construction and arithmetic transfer are inherited; the new assertion is their optimality and the resulting complete description of prime-avoiding components. No divisibility family is checked.

## Fixed base

Let \(U\) be a strongly rational CFT-type complex VOA with a pointed ribbon category \(\mathcal C(D,q)\), where \(D\) is a finite abelian group and \(q:D\to\mathbb Q/\mathbb Z\) is nondegenerate. Suppose \(U\) has at least one strongly rational holomorphic conformal extension. The [conformal-base theorem](nonunitary-extension.md#conformal-subalgebra-theorem) makes its canonical categorical dimensions positive, so pointed simple objects have dimension one and the metric form agrees with the conformal twist.

Use the inherited [actual isotropic extension theorem](../../lin-pei-divisibility/work/pointed-extension-prime-transfer.md#actual-isotropic-extension): every isotropic subgroup \(H\subset D\) has an actual strongly rational CFT-type extension \(U_H\), and \(U_H\) is holomorphic precisely when \(H=H^\perp\). Its proof supplies CFT type by the finite grading-character action and a weight-zero radical argument; it does not replace nonnegativity by an unproved positivity assertion. No unitarity assumption is required here.

Consequently, all the Lagrangian vertices and isotropic intersections below have actual VOA realizations over this same embedded base. We retain these embeddings: isomorphic extensions with different supports are different vertices of the graph under study.

For Lagrangians \(I,J\subset D\), write

\[
m(I,J)=[I:I\cap J]=[J:I\cap J],
\qquad
d_p(I,J)=v_p(m(I,J)).
\tag{1}
\]

Their orders are equal to \(\sqrt{|D|}\), so both indices agree. A step from \(I\) to \(J\) through their actual intersection extension has relative simple-current index \(m(I,J)\). For a path \(I=I^{(0)},I^{(1)},\ldots,I^{(s)}=J\), define its prime cost by

\[
C_p=\sum_{a=0}^{s-1}d_p(I^{(a)},I^{(a+1)}).
\tag{2}
\]

A prime-neighbor step has index a prime \(\ell\); it contributes one to \(C_\ell\) and zero at all other primes. Allowing a smaller common isotropic subalgebra than the intersection can only increase the relative indices, so it cannot improve the lower bound below.

## Exact minimum

**Proposition.** Every such path satisfies

\[
C_p\ge d_p(I,J).
\tag{3}
\]

There is a path of actual prime-neighbor holomorphic extensions for which equality holds simultaneously at every prime. Thus the minimum number of \(p\)-neighbor steps, allowing arbitrary other prime steps, is exactly \(d_p(I,J)\).

To prove the lower bound, decompose the metric group into its orthogonal primary parts,

\[
D=\bigoplus_\ell D_\ell,
\qquad I=\bigoplus_\ell I_\ell.
\tag{4}
\]

Each \(I_\ell\) is Lagrangian in \(D_\ell\); the same holds for every other vertex. For three Lagrangians \(A,B,C\) in a finite \(p\)-group of order \(N^2\), put \(X=A\cap B\), \(Y=B\cap C\). Since \(X+Y\subset B\),

\[
|A\cap C|\ge |X\cap Y|
=\frac{|X|\,|Y|}{|X+Y|}
\ge\frac{|A\cap B|\,|B\cap C|}{N}.
\tag{5}
\]

Taking base-\(p\) logarithms gives the triangle inequality for \(d_p\). Applying it along the path proves (3).

For attainment, use the inherited support-overlap construction, recalled only to connect its output to the new lower bound. If \(I\ne J\), choose a prime \(p\mid m(I,J)\) and an element \(x\in J\) whose image in \(J/(I\cap J)\) has order \(p\). Set

\[
K=I\cap x^\perp,
\qquad I'=K+\langle x\rangle.
\tag{6}
\]

Nondegeneracy and \(I=I^\perp\) give \([I:K]=p\). Also \(px\in I\cap J\subset K\), so \(I'\) is isotropic of the same order as \(I\), hence Lagrangian. One has

\[
I\cap I'=K,
\qquad
I'\cap J=(I\cap J)+\langle x\rangle,
\qquad
m(I',J)=m(I,J)/p.
\tag{7}
\]

Iteration reaches \(J\). The product of the prime indices is exactly \(m(I,J)\), so the number of occurrences of each prime is its valuation in (1). The inherited [canonical cyclic identification](../../lin-pei-divisibility/work/pointed-extension-prime-transfer.md#canonical-cyclic-identification) identifies every step with an actual canonical type-zero cyclic orbifold. This proves attainment without a new VOA construction hypothesis.

## Prime-avoiding component

The preceding proposition gives an exact criterion:

\[
\boxed{
\text{a path from }I\text{ to }J\text{ avoiding }p\text{ exists}
\quad\Longleftrightarrow\quad
I_p=J_p.}
\tag{8}
\]

Indeed, \(d_p(I,J)=0\) precisely when the equal-sized groups \(I_p,J_p\) coincide. Thus the connected components of the graph retaining only prime-to-\(p\) edges are indexed by the Lagrangians in \(D_p\). Within each component the other primary Lagrangians can vary arbitrarily. For simultaneous avoidance of two and three, the component is specified by the ordered pair \((I_2,I_3)\).

This criterion concerns paths retaining the one conformal base and its support labeling. It does not assert that two endpoint VOAs cannot be related by a prime-to-\(p\) orbifold using a different conformal base or a different embedded realization of the same abstract category.

## Tensor stabilization

Let \((E,r)\) be another metabolic metric group and \(K,L\subset E\) be Lagrangians. For the two stabilized endpoints,

\[
d_p(I\oplus K,J\oplus L)
=d_p(I,J)+d_p(K,L).
\tag{9}
\]

This follows from

\[
(I\oplus K)\cap(J\oplus L)
=(I\cap J)\oplus(K\cap L).
\]

In particular, a common auxiliary support preserves the minimum cost exactly, while different auxiliary supports can only increase it. The lower bound applies to **every** intermediate Lagrangian in \(D\oplus E\), including those that do not split as a direct sum. Entangling intermediate supports inside a larger fixed pointed base therefore cannot erase an original discrepancy between \(I_p\) and \(J_p\).

For actual VOAs this applies whenever the auxiliary pointed base has a holomorphic extension, so the actual-extension theorem above also applies to the tensor base. No assumption that intermediate extensions themselves factor as VOAs is used.

## Arithmetic consequence and limit

The inherited pointed transfer already proves, with \(d_I=\dim(U_I)_n\) at central charge \(24n\),

\[
\begin{aligned}
m(I,J)\text{ odd}&\Longrightarrow
m(I,J)d_J\equiv d_I\pmod4,\\
3\nmid m(I,J)&\Longrightarrow
m(I,J)d_J\equiv d_I\pmod3.
\end{aligned}
\tag{10}
\]

Equation (8) now shows that its prime exclusion cannot be improved merely by choosing a longer path inside this base. Any path that changes the relevant primary Lagrangian necessarily uses that prime, and (9) shows that tensor stabilization of the base does not repair this. This is an optimality statement for the construction, not a proof that the endpoint dimensions fail to satisfy some other congruence.

The broader literature provides a weaker kind of connectivity. [Möller–Rayhaun, arXiv:2410.18166v2, Conjecture 5.6 and Proposition 8.16](https://arxiv.org/html/2410.18166v2) leave general Witt-to-orbifold connectivity conjectural and prove prime-neighbor connectivity within a holomorphic hyperbolic genus. Mixed-prime connectivity alone does not provide the component control in (8). The inherited [coverage record](../../lin-pei-divisibility/msg/hyperbolic-coverage-source-2026-10-07.md) also shows that a current-free target has only its own isomorphism class in its hyperbolic genus.

A route based on these constructions must therefore do at least one of the following: supply a different actual common base that aligns the relevant primary support; prove a transfer across a step at the relevant prime; or use a genuinely nonpointed relation such as the [rectangular extension relation](structural-transfer.md). None of these missing universal constructions follows from the metric-group path alone.

## Nonpointed extension qualification

The subsequent [nonunitary rectangular-transfer theorem](nonunitary-rectangular-transfer.md), using the author [completion CFT-type result](holomorphic-completion-cft.md), removes the zero-weight-support condition (12) below over an already supplied conformal base. The following paragraph records the earlier qualification; the actual-base, paired integral modular-lattice, and endpoint-value premises remain in the strengthened theorem.

The supplied unitary correspondence constructs all the paired endpoints in the rectangular relation. There is a direct algebraic replacement under an explicit finite grading condition. Suppose a strongly rational conformal base \(U\) inside a target has a ribbon equivalence

\[
\operatorname{Rep}(U)\simeq
\mathcal C^{\boxtimes m}\boxtimes
(\mathcal C^{\mathrm{rev}})^{\boxtimes m}.
\tag{11}
\]

The canonical pairing algebras \(A_\pi\) exist without a \(C^*\)-structure and are connected étale Lagrangian algebras. Algebraic extension reconstruction produces simple conformal VOA extensions. All irreducible \(U\)-module weights are nonnegative by the conformal-base theorem. If

\[
\operatorname{Hom}_{\operatorname{Rep}(U)}(M,A_\pi)=0
\quad\text{for every nonvacuum irreducible \(M\) with \(h_M=0\)},
\tag{12}
\]

then the extension has one-dimensional weight zero. Identity twist gives integral grading; the extension theorem gives rationality, self-contragredience and \(C_2\)-cofiniteness; the Lagrangian property gives holomorphicity. Thus the rectangular congruence holds for these actual endpoints without VOA unitarity, retaining its existing integral modular-lattice premise. Condition (12) is exactly the CFT-type condition for this finite semisimple branching object, because its vacuum multiplicity is one and no negative-weight constituent is present.

The categorical input is [Davydov–Müger–Nikshych–Ostrik, arXiv:1009.2117v2, §4.2](https://arxiv.org/html/1009.2117v2); reconstruction uses [Huang–Kirillov–Lepowsky, arXiv:1406.3420v1, Theorem 3.2 and Remark 3.3](https://arxiv.org/html/1406.3420); preservation of the finiteness and duality properties uses [Creutzig–McRae–Shimizu–Yadav, arXiv:2409.14618v2, Theorem 4.10](https://arxiv.org/pdf/2409.14618v2#page=47). The latter paper's definition does not itself impose one-dimensional weight zero. For a general nonpointed pairing algebra, no analogue of the pointed grading-character radical argument establishing (12) has been obtained here.

The new result and conditional extension observation are author derivations, without a separately commissioned review. The exact original target, including nonunitary input, remains open in this research record.
