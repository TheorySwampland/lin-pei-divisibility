# Ground cancellation test

The [entry](../ENTRY.md), [problem](../input/problem.md), [circulant count](circulant-ground-count.md), and Markdown skill were read for this investigation. This note tests the sharp proposed simplification that, in a current-free balanced charge-72 extension with no one- or two-block support, only the families $C_{122}$ and $C_{300}$ can contribute two modulo four. An explicit actual extension disproves that simplification. Its total still satisfies the target.

## Actual variant

Start with the precisely identified circulant space $L$ from the [construction and count](circulant-ground-count.md). In its second $A_{16}$ block, exchange the first residual hyperbolic pair $(e,f)$ returned by `residual_witt_basis()` with the pair $(p_1,x_1)$. Fix all remaining hyperbolic pairs and all other blocks. Call this local orthogonal isometry $g$ and put $L'=gL$.

The map preserves the local quadratic form and is invertible. Thus $L'$ is again maximal totally singular, and every one- and two-block intersection still vanishes. The positive pointed extension theorem therefore realizes an actual strongly rational holomorphic VOA at central charge 72, again with $V_1=0$. The map is not assumed to preserve local module characters or identify the resulting VOA with the original example.

For an explicit formula, decompose the selected local vector into coefficients $a,b$ on $(e,f)$ and $p,x$ on $(p_1,x_1)$. Then

\[
g(v)=v+(a+p)(e+p_1)+(b+x)(f+x_1).
\]

Here $a=b_R(z,f)$ and $b=b_R(z,e)$ are computed using the actual residual polar form. This specifies the transformation independently of any search.

## Exhaustive count

As before, $(a,b,c)$ denotes the numbers of local types $(S_{16},B_{16},B_8)$, with all remaining coordinates vacuum. The exact affine-fiber count gives

| Family | Count | Residue modulo four |
| --- | --- | --- |
| $C_{033}$ | $6070$ | $2$ |
| $C_{113}$ | $15332$ | $0$ |
| $C_{122}$ | $23074$ | $2$ |
| $C_{202}$ | $9868$ | $0$ |
| $C_{211}$ | $9462$ | $2$ |
| $C_{300}$ | $446$ | $2$ |
| Total | $64252$ | $0$ |

In particular, neither $C_{033}$ nor $C_{211}$ is universally divisible by four under the stated support hypotheses, so these families cannot be discarded individually. The later [ground-trace cancellation theorem](ground-trace-cancellation.md) proves that $C_{033}+C_{113}+C_{211}$ vanishes collectively modulo four. Together with the known bound for $C_{202}$, that actual trace identity does reduce the full obstruction to $C_{122}+C_{300}$. The pairwise congruence $C_{122}\equiv C_{300}\pmod4$ remains unproved; this example neither establishes nor disproves it.

The [full-character reduction](maximal-singular-parity.md) gives $\dim V_3\equiv64252\equiv0\pmod4$. This is a surviving ground count, not the full integer dimension. Together with the framed factor three, the actual VOA satisfies $12\mid\dim V_3$.

## Check

Run

```sh
uv run research/lin-pei-divisibility/work/ground_cancellation_test.py
```

The script imposes a 30-second process bound, verifies maximal rank and quadratic singularity in the actual character coordinates, checks all twenty-one one- and two-block intersections, and counts all six families with the existing exact affine-fiber engine. It verifies a single fully specified example; no general divisibility statement is inferred from a finite sample.

The independent `pair_block_replacement` agent rebuilt the example by exchanging the two ordered hyperbolic pairs before forming the circulant graph. A separate constraint-row elimination program, importing neither the existing counting engine nor its linear solver, reproduced all six counts and all twenty-one empty-support checks. It then read the complete note and saved script, verified agreement of the explicit coordinate map with its independent construction, and passed the final scope and numerical review without correction.
