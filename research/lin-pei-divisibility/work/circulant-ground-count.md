# Circulant ground count

The [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read for this investigation. This note fixes an explicit realization of the actual central-charge-72 [circulant extension](pair-replacement.md) with no one- or two-block support, and computes its critical coefficient modulo four using the reviewed [ground-count reduction](maximal-singular-parity.md). It does not compute the full integer dimension or establish divisibility for arbitrary mixed extensions.

## Result

For the realization specified below, the exact surviving ground count is

\[
C=64512\equiv0\pmod4,
\qquad \dim V_3\equiv C\pmod4.
\]

Thus this actual strongly rational holomorphic VOA satisfies the Lin–Pei target at central charge 72. The uniform framed factor three also gives $12\mid\dim V_3$. Its previously established $V_1=0$ and empty one- and two-block intersections are retained.

The count has two type families contributing $2\pmod4$, which cancel in the full sum. The individual-family four-divisibility strategy therefore fails even for this explicit example with no supported pair.

## Coordinate identification

The support construction used a hyperbolic basis in each of three $A_8$ and three $A_{16}$ blocks. To evaluate actual module characters, its isometry to the character coordinates must be specified. This is necessary because an arbitrary orthogonal isometry of $A_{16}$ need not preserve module characters.

In each $A_8$ block take the standard five ordered pairs $(e_i,f_i)$ for $q_8=x\cdot y$. In each $A_{16}$ block use the seven ordered residual pairs returned by `residual_witt_basis()` in [the existing exact engine](ground_count_exact.py), followed by $(p_1,x_1)$ and $(p_2,x_2)$. The residual coordinates are $z\in\mathbb F_2^{14}$, with

\[
q_R(z)=\left\lceil\frac{\operatorname{wt}(z)}2\right\rceil\bmod2,
\qquad q_{16}=q_R(z)+p_1x_1+p_2x_2.
\]

Order the 42 pairs blockwise, first the three $A_8$ blocks, then the three $A_{16}$ blocks. With the symmetric circulant matrix $A$ and its offsets from the [construction](pair-replacement.md), set

\[
\ell_i=e_i+\sum_j A_{ij}f_j,
\qquad L=\langle\ell_0,\ldots,\ell_{41}\rangle.
\]

The new script verifies rank 42, singularity of every basis vector and every pair sum in the actual character coordinates, and zero intersection with all twenty-one one- and two-block supports. The prior extension theorem therefore applies to this fully specified actual maximal singular space.

## Exact count

Let $(a,b,c)$ count the surviving local types $(S_{16},B_{16},B_8)$; all other coordinates are vacuum. Their ground weight is $a+(b+c)/2$. The six possible count families at weight three give the following exhaustive result, including every choice of positions.

| $(a,b,c)$ | Position patterns | Exact contribution | Residue modulo four |
| --- | --- | --- | --- |
| $(0,3,3)$ | $1$ | $6172$ | $0$ |
| $(1,1,3)$ | $6$ | $15460$ | $0$ |
| $(1,2,2)$ | $9$ | $23158$ | $2$ |
| $(2,0,2)$ | $9$ | $9852$ | $0$ |
| $(2,1,1)$ | $9$ | $9420$ | $0$ |
| $(3,0,0)$ | $1$ | $450$ | $2$ |
| Total | $35$ | $64512$ | $0$ |

The [existing counting engine](structured_ground_count.py) fixes all vacuum coordinates and the 480 actual choices at each $B_{16}$ position by linear elimination. It enumerates the complete resulting affine fibers and tests the remaining actual $S_{16}$ and $B_8$ predicates. The largest kernel has dimension fourteen, so at most 16384 vectors are stored in any kernel. For the one pattern with three $B_{16}$ positions, a table of $480^2$ pair syndromes replaces enumeration of all triples. Nine patterns require two-label joins of that same size. Direct enumeration of all $2^{42}$ extension labels is unnecessary.

Run

```sh
uv run research/lin-pei-divisibility/work/circulant_ground_count.py
```

The script imposes a 60-second process limit. The first bounded exact run took approximately 0.32 seconds. The count is an integer computed exhaustively for this space, and its congruence to $\dim V_3$ is the previously proved full-character reduction; the number 64512 is not asserted to equal $\dim V_3$.

## Review

The independent `pair_block_replacement` agent checked the coordinate map, full rank, and actual quadratic singularity, and independently established the finite kernel and syndrome bounds before the count ran. It then reconstructed the basis separately and wrote an independent solver using constraint-row reduction and free coefficient variables, without importing either existing counting routine. This reproduced all six totals and their sum 64512. Its review also checked exhaustive coverage of all 35 position patterns, multiplicity one within every affine fiber, the actual module-type predicates, and the distinction between the ground count and the full character coefficient. No correction was required.
