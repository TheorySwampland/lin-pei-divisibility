# Local support in a six-extension relation

The [entry](../ENTRY.md) and [problem](../input/problem.md) fix the research scope. This note examines a specific possible improvement to the reviewed [local-support theorem](local-support-reduction.md): an order-three character symmetry in a four-dimensional quotient might replace the coefficient two by an odd coefficient. The result below rules out that particular configuration using actual extension supports. It does not rule out higher-dimensional incidence, combinations of several relations, other character identities, or changes of frame.

## Result

Let the actual module space of a mixed block tensor product be the orthogonal sum
\[
A=\mathop{\perp}_i A_i,
\qquad A_i\cong A_8\text{ or }A_{16}.
\]
Call a maximal totally singular subspace **locally supported** if it contains a nonzero vector of one individual \(A_i\). Its holomorphic extension satisfies twelve-divisibility by the local-support theorem.

Suppose \(L\) is maximal totally singular, has no local support, and \(K\subset L\) has codimension two. The quotient
\[
Q=K^\perp/K
\]
is a four-dimensional plus-type quadratic space. Its six maximal singular planes give six actual holomorphic extensions above \(K\). They form two families of three planes, with \(\overline L=L/K\) in the first family.

**Proposition.** If all three extensions from the opposite family have local support, then at least one of the other two extensions in the family of \(\overline L\) has local support as well.

In particular, one cannot obtain a relation
\[
3Z_L=Z_{Y_1}+Z_{Y_2}+Z_{Y_3}
\]
by cyclically identifying the three first-family characters through a product-character symmetry while all three opposite-family terms have local support and \(L\) has none. The [full character-stabilizer theorem](character-stabilizer.md) preserves the local intersection dimensions. Thus every member of such a symmetry orbit would still have no local support, contrary to the proposition.

This is an obstruction to a specific proposed odd-coefficient argument. It supplies neither a VOA counterexample nor a limitation on the local-support divisibility theorem itself.

## Proof

Write the opposite planes as \(\overline Y_1,\overline Y_2,\overline Y_3\). By hypothesis their full preimages contain actual nonzero local vectors
\[
a_i\in Y_i\cap A_{j_i}\qquad(1\le i\le3).
\]
Since \(K\subset L\) and \(L\) has no local support, none lies in \(K\) or \(L\). Their images \(\overline a_i\) are therefore nonzero points of \(\overline Y_i\) outside \(\overline L\).

Choose hyperbolic coordinates \((p_1,p_2,x_1,x_2)\) on \(Q\), with \(q=p_1x_1+p_2x_2\), so that
\[
\begin{aligned}
\overline L&=\langle x_1,x_2\rangle,\\
\overline Y_1&=\langle p_1,x_2\rangle,\qquad
\overline Y_2=\langle p_2,x_1\rangle,\qquad
\overline Y_3=\langle p_1+p_2,x_1+x_2\rangle.
\end{aligned}
\]
The choices of the three points have the form
\[
\overline a_1=p_1+\alpha x_2,\quad
\overline a_2=p_2+\beta x_1,\quad
\overline a_3=p_1+p_2+\gamma(x_1+x_2),
\qquad \alpha,\beta,\gamma\in\mathbb F_2.
\]
Their pairings are
\[
b(\overline a_1,\overline a_2)=\alpha+\beta,\quad
b(\overline a_1,\overline a_3)=\alpha+\gamma,\quad
b(\overline a_2,\overline a_3)=\beta+\gamma.
\tag{1}
\]
The graph joining nonorthogonal pairs has either no edges or exactly two edges; in the latter case it is connected.

If it is connected, the actual representatives \(a_1,a_2,a_3\) all lie in the same block. Indeed, distinct blocks are orthogonal, so every nonzero pairing forces the corresponding block indices to agree. The three quotient images are linearly independent: a dependence among three distinct nonzero singular points could only be their sum zero, which would make all three pairings zero. Their actual span is consequently a three-dimensional local subspace whose map into \(Q\) is injective. Its image must meet the two-dimensional plane \(\overline L\) nontrivially because \(\dim Q=4\). A nonzero local vector with image in \(\overline L\) belongs to its full preimage \(L\), a contradiction.

Hence the graph has no edges. Equation (1) gives \(\alpha=\beta=\gamma\), so
\[
\overline a_1+\overline a_2+\overline a_3=0.
\]
These three points are the nonzero vectors of a totally singular plane \(\overline P'\). None lies in \(\overline L\), so \(\overline P'\) is disjoint from \(\overline L\) and belongs to its family. It is one of the other two planes in that family. Its full preimage contains all three original local representatives \(a_i\), proving the proposition.

The argument uses full preimages at both steps. It does not confuse a local representative modulo \(K\) with an actual local vector: each chosen \(a_i\) is local in the original module space, and membership of its image in a quotient plane places that same vector in the corresponding extension.

## Actual extension scope

All six subspaces are maximal totally singular in the original mixed module space, so the audited positive pointed extension theorem applies to each one. Their incidence identity is an identity of actual sums of ordinary module characters, each with multiplicity one. The proposition concerns which of these extensions meet the known local-support criterion; it does not replace those characters by artificial incidence weights.

The conclusion only obstructs the stated single six-extension configuration. An opposite-family extension might satisfy twelve-divisibility for another established reason without local support. Nor does the proposition prevent cancellations between several six-extension identities or non-incidence identities among their full characters.

## Check

The exact finite check

```sh
uv run research/lin-pei-divisibility/work/local_support_incidence_check.py
```

checks all eight point choices in the displayed normal form. Two choices give the two disjoint first-family planes; the other six give a connected nonorthogonality graph, a three-dimensional span, and a nonzero intersection with \(\overline L\). The ambient local-support conclusion is supplied by the proof, not by the finite check alone.

The independent `pair_block_replacement` agent read the whole proof, reran the finite check, and passed both the connected-pairing contradiction and the actual full-preimage step. The research lead separately read the complete argument and found no gap. Neither review infers a general incidence impossibility from this single-quotient proposition.
