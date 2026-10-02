# Balanced pattern reduction

The full [entry](../ENTRY.md), [problem](../input/problem.md), weighted conformal trace, quadratic pattern theorem, and Markdown skill were read for this note. This identifies the precise residual ground families for every balanced block count and specializes them to $n=5$. It does not establish their cancellation or an additional divisor in that case.

The [uniform boundary theorem](uniform-boundary-mixed.md) now proves twelve-divisibility for every actual mixed extension with \(1\le N\le n+1\), including all balanced presentations. The earlier reduction below remains valid.

## General reduction

Let $V$ be any actual holomorphic extension of $U_8^{\otimes n}\otimes U_{16}^{\otimes n}$, with $n\ge1$, and let $L$ be its maximal totally singular module space. Thus $\dim L=14n$ and the central charge is $24n$. Write $C_{abc}$ for the number of actual ground labels with $a$ coordinates of type $S_{16}$, $b$ of type $B_{16}$, and $c$ of type $B_8$, with every other coordinate vacuum. Counts include all choices of positions.

Then

\[
\boxed{
\dim V_n\equiv C_{n,0,0}
+\sum_{k=1}^{\lfloor n/2\rfloor}\ \sum_{\ell=1}^{k}
C_{n-k-\ell,\,2\ell,\,2k}
\pmod4.
}
\tag{1}
\]

There are $1+r(r+1)/2$ families on the right, where $r=\lfloor n/2\rfloor$. Equation (1) is an exact universal residue formula, not a claim that these families vanish separately or collectively.

For $n=1$ the double sum is empty. The formula also holds for even $n$, although the required Lin–Pei two-primary divisor is then at most the already proved factor two.

To prove it, the [full character reduction](maximal-singular-parity.md) expresses $\dim V_n$ modulo four as the sum $C$ of the ground families satisfying

\[
2a+b+c=2n,\qquad a+b\le n,\qquad c\le n.
\tag{2}
\]

Each individual position pattern is even: after using total singularity, its Boolean indicator has degree at most $14n-2$, strictly less than the dimension $14n$ of $L$.

The [weighted conformal trace theorem](ground-trace-cancellation.md) gives

\[
3\sum_{a,b,c}cC_{abc}\equiv2nC\equiv0\pmod4,
\]

where the last step uses the evenness of $C$. Since every $C_{abc}$ is even, an even $c$ contributes zero modulo four, and an odd $c$ contributes $C_{abc}$ modulo four. Therefore

\[
\sum_{c\text{ odd}}C_{abc}\equiv0\pmod4.
\tag{3}
\]

The remaining $c$ is even, and (2) makes $b$ even too. Put $c=2k$, $b=2\ell$. Then $a=n-k-\ell$, and the inequalities in (2) are exactly

\[
0\le\ell\le k\le\lfloor n/2\rfloor.
\]

When $\ell=0$ and $k\ge1$, the [quadratic ground-count theorem](quadratic-ground-count.md) gives divisor $2^{k+1}$ for every position pattern: there is no $B_{16}$ coordinate, and the balanced exponent is $n-a+1=k+1$. These terms vanish modulo four. The case $k=\ell=0$ is the exceptional all-$S_{16}$ family. This proves (1).

## The next balanced case

For $n=5$, the twelve possible families are

\[
055,\ 135,\ 144,\ 215,\ 224,\ 233,\ 304,\ 313,\ 322,\ 402,\ 411,\ 500.
\]

Here a three-digit string denotes $(a,b,c)$. The odd-$c$ cancellation is

\[
C_{055}+C_{135}+C_{215}+C_{233}+C_{313}+C_{411}\equiv0\pmod4.
\]

The quadratic theorem gives $8\mid C_{304}$ and $4\mid C_{402}$. Thus

\[
\boxed{\dim V_5\equiv C_{144}+C_{224}+C_{322}+C_{500}\pmod4.}
\tag{4}
\]

The remaining positions are:

| Family | Vacuum $U_8$ coordinates | Vacuum $U_{16}$ coordinates | Position patterns |
| --- | --- | --- | --- |
| $C_{144}$ | $1$ | $0$ | $25$ |
| $C_{224}$ | $1$ | $1$ | $150$ |
| $C_{322}$ | $3$ | $0$ | $100$ |
| $C_{500}$ | $5$ | $0$ | $1$ |

The [singular-ground Gauss theorem](singular-ground-gauss.md) controls the last family. Put

\[
H=L\cap\left(0_{A_8^5}\oplus\prod_{i=1}^5E_i\right).
\]

One has $\dim H\ge10$. If $\dim H>10$, then $C_{500}\equiv0\pmod4$. At dimension ten, $C_{500}\equiv2\nu\pmod4$, where $\nu$ counts the nondegenerate polar forms among the sixteen subset sums of the first four restricted local polar forms. Subsets are counted with multiplicity even when distinct subsets give the same form. Thus (4) becomes the sum of the first three displayed families, together with this known Gauss residue. Their cancellation is not proved here.

## Quotient applicability

The [general weighted quotient theorem](weighted-quotient-transfer.md) applies once the full residue in (4) is expressed as a fixed integer or safely normalized rational combination of weights supported on the product of the five $E_i$ and invariant under the distinguished-plane translations. Such a representation is not provided by the raw ground-pattern indicators.

Every family in (4) has at least one $S_{16}$ label outside $E$, so its original indicator is not supported on that product. In addition, $C_{224}$ has a vacuum $U_{16}$ coordinate; its vacuum indicator changes under translation by a nonzero element of its distinguished plane. These are conditions that a new weighted reduction must address. They are not an obstruction to the existence of such a reduction.

At $n=3$, formula (1) reduces to $C_{122}+C_{300}$, whose weighted reduction and quotient comparison are now [proved](unrestricted-pair-count.md). That argument cannot be assumed to give the four-family representation (4) without additional Fourier or character identities.

## Check

The [companion program](balanced_pattern_reduction_check.py) enumerates only the integer pattern indices for $1\le n\le64$. It checks the parity degree bound, the residual triangular index set, the no-$B_{16}$ divisors, and the exact $n=5$ list and position counts. It does not enumerate or sample maximal singular spaces. Run

```sh
uv run research/lin-pei-divisibility/work/balanced_pattern_reduction_check.py
```

The `macwilliams_relation` agent independently checked the general trace reduction, the residual index parametrization, and the $n=5$ specialization. Its final saved-file readback passed the position counts, Gauss criterion, boundary cases, and quotient-applicability limitations, and it ran all 24,496 pattern-index checks successfully. The route lead separately verified the twelve-pattern list and the four-family reduction. No additional divisibility conclusion is inferred from the finite check.
