# Mixed frame recognition and its limit

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read. This note determines exactly what frame-code recognition adds to the [completed mixed-block theorem](mixed-block-completion.md). It also gives actual exceptions to a universal change of frame, and an infinite family of realizable support codes that fail recognition in their specified frames.

## Exact recognition

Write

\[
U_8=V_{\sqrt2E_8}^{+},\qquad U_{16}=V_{\sqrt2D_{16}^{+}}^{+},
\]

and define binary codes

\[
B_8=\operatorname{RM}(2,4),\qquad
B_{16}=\mathcal D(d_{16}^{+})^\perp.
\tag{1}
\]

Here $d_{16}^{+}$ is the indecomposable doubly even self-dual code of length sixteen, and $\mathcal D$ denotes extended doubling. The final paragraph of Section 2 of [Lam–Shimakura, arXiv:1010.5303](https://arxiv.org/abs/1010.5303) identifies the actual code VOAs $V_{B_8}$ and $V_{B_{16}}$ with $U_8$ and $U_{16}$, respectively. Their dual codes have dimensions five and nine:

\[
B_8^\perp=\operatorname{RM}(1,4),\qquad
B_{16}^\perp=\mathcal D(d_{16}^{+}).
\tag{2}
\]

Let $V$ be a holomorphic framed VOA of central charge $24n$, and let $M+2N=3n$. The following conditions are equivalent.

1. The actual $V$ contains $U_8^{\otimes M}\otimes U_{16}^{\otimes N}$ as a conformal subVOA.
2. Some Virasoro frame $F$ of $V$, after a coordinate permutation, has structure code
   \[
   C_F\supseteq B_8^{\oplus M}\oplus B_{16}^{\oplus N}.
   \]
3. Some such frame has support code
   \[
   D_F\subseteq\operatorname{RM}(1,4)^{\oplus M}
   \oplus\mathcal D(d_{16}^{+})^{\oplus N}.
   \tag{3}
   \]

Indeed, (2) constructs the product code subalgebra inside the actual $V_{C_F}\subset V$, with the same conformal vector. Conversely, a conformal product embedding brings its standard code frame into $V$. Every constituent of its product code VOA then belongs to the zero-support algebra $V_{C_F}$, proving the code containment. Finally, holomorphicity gives $C_F=D_F^\perp$, so taking duals proves the equivalence with (3).

The irreducible modules of the product in (1) are all simple currents, with the reviewed elementary abelian quadratic fusion space. The standard pointed-extension argument makes the bridge explicit: simplicity and associativity make every supported multiplicity space one-dimensional, since its product with the dual multiplicity space lands in the one-dimensional vacuum multiplicity space. The supported labels form a subgroup $L$, locality makes it totally singular, and the irreducible local modules are indexed by $L^\perp/L$. Holomorphicity therefore forces $L=L^\perp$. Thus the given conformal extension is one of the maximal singular simple-current extensions in the [actual extension input](weighted-quotient-transfer.md#actual-comparison-extension), and (3) implies

\[
12\mid\dim V_n.
\tag{4}
\]

This applies to every actual extension datum over qualifying structure codes. It does not replace the given VOA by a different realization of those codes. Containment for a supplied frame is sufficient; its failure for that frame alone does not exclude an embedding using another frame.

## Exception under every frame change

At central charge 24 the only possible mixed products are $U_8^{\otimes3}$ and $U_8\otimes U_{16}$. [Lam–Shimakura, arXiv:1209.4677, Introduction, Case (iv), and Theorem 1.8](https://arxiv.org/abs/1209.4677) identifies three actual framed VOA classes associated with the exceptional support codes $D_{[10]},D_{[8]},D_{[7]}$. Their weight-one Lie algebras are absent from the extended-doubling and both mixed cases. Combining that exclusion with the Lie-algebra lists in [arXiv:1010.5303, Tables 2, 4, and 5](https://arxiv.org/abs/1010.5303) gives the following three types as a set; no individual code-to-row identification is needed here.

| Weight-one affine Lie type | $\dim V_1$ |
| --- | ---: |
| $D_{5,8}A_{1,2}$ | 48 |
| $A_{7,4}A_{1,1}^{3}$ | 72 |
| $C_{7,2}A_{3,1}$ | 120 |

Suppose one of these VOAs admitted any conformal mixed embedding. Its inherited product frame would satisfy (3), placing it in one of the two mixed classification cases, contrary to the weight-one exclusion. Therefore

\[
\boxed{\text{These three actual framed VOAs admit no conformal mixed embedding, under any frame change.}}
\tag{5}
\]

The classification counts 39 classes in the extended-doubling family, ten additional pure-block classes, four additional mixed-block classes, and these three exceptions. Hence extended doubling together with mixed recognition accounts for 53 of the 56 framed classes at charge 24. The remaining three are coverage exceptions, not divisibility counterexamples: their displayed critical dimensions are all divisible by 24.

## An infinite obstruction in a specified frame

For every integer $t\ge0$, put

\[
E_t=\operatorname{RM}(2,7)^{\oplus(3t+1)}\oplus\operatorname{RM}(1,4),
\qquad n_t=8t+3.
\tag{6}
\]

Then the length of $E_t$ is $128(3t+1)+16=48n_t$, and its dimension is $29(3t+1)+5=87t+34$. The code contains the all-one word and is triply even. For completeness, an arbitrary quadratic binary function on seven variables is an XOR of monomials of degree at most two. In the integer inclusion-exclusion formula for its weight, an intersection of $j$ monomial supports has size $2^{7-u}$ for some $u\le2j$ and coefficient divisible by $2^{j-1}$. For $j=1,2,3$, the total powers of two are at least $2^5$, $2^4$, and $2^3$, respectively. For $j\ge4$, the coefficient itself is a multiple of eight. Thus every word of $\operatorname{RM}(2,7)$ has weight divisible by eight. The same is immediate for $\operatorname{RM}(1,4)$.

[Lam–Yamauchi, arXiv:math/0605176, Remark 5.13 and Theorem 5.17](https://arxiv.org/abs/math/0605176) therefore gives actual holomorphic framed realizations with structure codes $(E_t^\perp,E_t)$. The following argument proves that no partition of this specified frame into blocks of sizes sixteen and thirty-two satisfies (3).

First, any set of at most seven distinct evaluation columns of one quadratic component is linearly independent. Otherwise choose a nonempty dependent set of $s\le7$ points. Evaluation of the constant polynomial forces $s$ even. The row code formed by evaluating all affine functions on these points is self-orthogonal, because a product of two affine functions has degree at most two and its sum over the dependent set is zero. If this row code has dimension $r$, then $r\le s/2$. Choose a row basis beginning with the constant function. The $s$ columns are distinct, since affine functions separate distinct points, and have first coordinate one. Hence

\[
s\le2^{r-1}\le2^{s/2-1}.
\tag{7}
\]

This is impossible for $s=2,4,6$, proving the assertion. The same independence holds across the direct sum of quadratic components: a dependence would restrict to a nonempty dependence of at most seven columns in at least one component.

A recognized sixteen-coordinate block has projection rank at most five by (2). It can therefore contain at most five coordinates from the quadratic component. A recognized thirty-two-coordinate block has projection rank at most nine. If it contains $s$ quadratic-component coordinates, all sums of at most three distinct such columns are different: an equality would give a dependence on at most six columns. Consequently

\[
1+s+\binom{s}{2}+\binom{s}{3}\le2^9.
\tag{8}
\]

At $s=15$ the left side is 576, so $s\le14$. If a proposed partition has $M$ sixteen-coordinate blocks and $N$ thirty-two-coordinate blocks, it could contain at most

\[
5M+14N\le7(M+2N)
=7(24t+9)<128(3t+1)
\tag{9}
\]

quadratic-component coordinates. All $128(3t+1)$ such coordinates must occur, a contradiction. This proves the obstruction for every coordinate permutation and every block partition, without finite enumeration.

The first member has charge 72 and support-code dimension 34. For every $t$, one has $87t+34>8n_t=64t+24$, so the existing [elliptic support-code bound](framed-parity.md) supplies no factor two for these displayed frames. The family demonstrates a gap in recognition and in that particular dimension bound. It does not prove that its realizing VOAs lack all alternative mixed frames, or that their critical dimensions remain unproved by other methods. Tensor-product and other structural arguments can cover particular realizations.

## What an orbifold reduction would still need

An actual even Miyamoto-product reduction lowers the support-code dimension and eventually reaches a lattice VOA. It is not currently a transfer proof for the missing factor four. In the notation of the [reviewed reverse-orbifold calculation](reverse-orbifold.md), let $d=\dim V_n$, let $e_\delta$ be the negative untwisted eigenspace dimension, and let $b_\delta$ be the integral twisted contribution. Then

\[
d_\delta'=d-e_\delta+b_\delta,
\qquad
b_\delta\equiv d-2e_\delta\pmod{24},
\qquad
e_\delta\equiv0\pmod2.
\tag{10}
\]

Thus $b_\delta\equiv d\pmod4$ for every allowed reduction, while $d_\delta'\equiv2d-3e_\delta\pmod{24}$. Knowledge that the reduced VOA is four-divisible does not recover $d\bmod4$ from these formulas. In particular, selecting a different even reduction word cannot improve the reverse eigenspace condition: $4\mid b_\delta$ is equivalent to the desired $4\mid d$ for every choice.

Equation (10) does not exclude a new orbifold argument using more information. It specifies the missing input: an independent constraint on the actual reverse eigenspace, or a character comparison with enough integral information to avoid losing the original residue. Alternatively, a larger local block family could support the commuting quotient argument, but its module category, actual character functions, and comparison extensions would all need verification. The mixed theorem and the recognition criterion alone do not prove the general framed statement.

## Review

The code-VOA identifications, exact recognition equivalence, and three exceptional classes were independently checked against the primary sources. A second reader independently derived the quadratic-code family and its column-rank obstruction, then reviewed the complete saved note, including the actual realization, pointed-extension bridge, every scope distinction, and the reverse-orbifold congruence. The full review passed; the multiplicity and maximality explanation was then made explicit without changing the statement. No finite enumeration or new numerical checker is required.

The research lead independently reviewed the complete saved mathematics and primary-source inputs, including the exclusion under every frame change and the exact scope of the infinite family. That review also passed.
