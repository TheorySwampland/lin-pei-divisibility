# Balanced dual count

The [balanced charge-72 theorem](unrestricted-pair-count.md) now completes the coupled modulo-four cancellation for every actual \(U_8^3\otimes U_{16}^3\) extension. The reductions and limitations of the individual arguments below remain valid; they are inputs to that later quotient-comparison proof.

The [entry](../ENTRY.md), [problem](../input/problem.md), [actual module Fourier transform](module-orbit-fourier.md), [singular-ground Gauss theorem](singular-ground-gauss.md), and Markdown skill were read for this investigation. This note expresses the exceptional all-$S_{16}$ contribution as an exact dual marginal congruence. The dual-count argument alone does not prove the coupled equality; the theorem linked above completes it at $(3,3,3)$.

## Result

Let $n\ge1$, and let $L\subset A_8^n\perp A_{16}^n$ be any maximal totally singular space specifying an actual holomorphic extension. Let $C_S$ denote its all-$S_{16}$ ground count, with every $U_8$ coordinate vacuum. Define instead the unrestricted marginal

\[
N_B=\#\{v\in L:v_{16,i}\text{ has type }B_{16}\text{ for every }i\}.
\]

The $U_8$ coordinates in $N_B$ are unrestricted; this is not a critical-grade ground count. Then

\[
\boxed{2^n\mid N_B,\qquad C_S\equiv\frac{N_B}{2^n}\pmod4.}
\tag{1}
\]

The Gauss theorem makes $C_S$ even, so in fact $2^{n+1}\mid N_B$. These statements require no current or support-intersection assumptions.

At $(n,M,N)=(3,3,3)$, the [conformal trace cancellation](ground-trace-cancellation.md) therefore gives the equivalent remaining target

\[
\boxed{\dim V_3\equiv C_{122}+\frac{N_B}{8}\pmod4.}
\tag{2}
\]

Thus one may seek a relation between a two-$B_{16}$ critical ground family and this three-$B_{16}$ unrestricted marginal. Formula (2) does not assert their cancellation.

## Integral local identity

On $A_{16}$, write $E=P^\perp$ and let $E_s$ be the indicator of the singular labels inside $E$, including the vacuum. Let $\delta_P$, $B$, and $I_4$ be the indicators of the distinguished plane, the half-weight integer-coset orbit, and the binary-weight-four integer-coset orbit. Use the normalized Fourier transform

\[
\mathcal S f(v)=2^{-9}\sum_{u\in A_{16}}(-1)^{b(u,v)}f(u).
\]

The exact orbit matrix gives the integer-valued function

\[
h=16\mathcal S B,
\qquad h=(15,15,8,3,0,-1,0,0)
\]

in the order $(Z,P_\times,B_2,I_4,I_6,I_8,S_{16},N_{16})$. Hence the pointwise identity is

\[
\boxed{E_s=16\delta_P+8B+4I_4-h,\qquad E_s\equiv-h\pmod4.}
\tag{3}
\]

Every term in (3) is integer-valued. In particular, its congruence may be multiplied across arbitrarily many coordinates before summation. No rational-valued congruence is used.

## Poisson argument

Set

\[
D=\sum_{v\in L}\prod_{a=1}^{n}\delta_0(v_{8,a})
                        \prod_{i=1}^{n}E_s(v_{16,i}),\qquad
J=\sum_{v\in L}\prod_{a=1}^{n}\delta_0(v_{8,a})
                        \prod_{i=1}^{n}h(v_{16,i}).
\]

Both are integers, and (3) gives $D\equiv(-1)^nJ\pmod4$.

Normalized Poisson summation on the actual self-dual space $L=L^\perp$ has no extra scalar factor: $|L|=\sqrt{|A_8^n\perp A_{16}^n|}$. On a local $A_8$ block, $\mathcal S_8\delta_0=2^{-5}\mathbf1$. On a local $A_{16}$ block, $\mathcal S h=16B$ because $\mathcal S^2=1$. Therefore

\[
J=2^{-5n}16^n\sum_{v\in L}\prod_{i=1}^{n}B(v_{16,i})
  =\frac{N_B}{2^n}.
\tag{4}
\]

Since $J$ was already an integer, (4) proves the divisibility in (1) before the quotient is used in a congruence.

The balanced Gauss theorem gives $C_S\equiv(-1)^nD\pmod4$. Combining this with (3)–(4) cancels both signs and proves (1).

If $H=L\cap(0\oplus\prod_iE_i)$ has dimension greater than $2n$, the same theorem gives $N_B\equiv0\pmod{2^{n+2}}$. At dimension $2n$, the residue of $N_B/2^n$ is twice the parity of the nondegenerate polar sums indexed by subsets of the first $n-1$ local forms. Subsets are counted with their multiplicities, even if two subsets give the same form. These are reformulations of the established Gauss boundary, not additional cancellation assertions.

## Exact check

The [companion program](balanced_dual_count_check.py) verifies the integral local identity and both specified current-free examples. It computes $J$ directly on the 4096 labels supported in the three $U_{16}$ blocks, then independently computes $N_B$ by joining the syndromes of all 480 allowed labels in each $B_{16}$ coordinate. It verifies the exact equality (4), not only its residue.

| Realization | $N_B$ | $N_B/8$ | $C_S$ |
| --- | --- | --- | --- |
| Original circulant | $27664$ | $3458$ | $450$ |
| Specified local pair exchange | $27408$ | $3426$ | $446$ |

In both cases $N_B/8\equiv C_S\equiv2\pmod4$. The finite check runs with a 30-second process limit:

```sh
uv run research/lin-pei-divisibility/work/balanced_dual_count_check.py
```

The `pair_block_replacement` agent independently checked the general proof, including the integer-valued local identity, the exact Fourier normalization, and the order of the divisibility and congruence arguments. Its separate parity-check elimination reproduced both $N_B$ counts, and an independently constructed supported kernel with the direct binary-weight formula for $h$ reproduced both exact weighted sums. The final saved-file review passed without correction. The research lead separately derived the same normalized Poisson identity.
