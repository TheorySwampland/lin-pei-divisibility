# Ground trace cancellation

The [balanced charge-72 theorem](unrestricted-pair-count.md) now completes the coupled modulo-four cancellation for every actual \(U_8^3\otimes U_{16}^3\) extension. The reductions and limitations of the individual arguments below remain valid; they are inputs to that later quotient-comparison proof.

The [entry](../ENTRY.md), [problem](../input/problem.md), [conformal trace theorem](conformal-factor.md), [ground-count reduction](maximal-singular-parity.md), and Markdown skill were read for this investigation. This note proves a cancellation between actual ground-count families. It does not assume that their individual counts vanish modulo four.

## Result

Let $V$ be any holomorphic simple-current extension of $U_8^{\otimes3}\otimes U_{16}^{\otimes3}$, of central charge 72. As in the ground-count reduction, write $C_{abc}$ for the number of label tuples in its maximal singular space having $a$ coordinates of type $S_{16}$, $b$ of type $B_{16}$, and $c$ of type $B_8$, with all remaining coordinates vacuum and $2a+b+c=6$. Counts include every choice of positions.

Then

\[
\boxed{C_{033}+C_{113}+C_{211}\equiv0\pmod4,}
\tag{1}
\]

and consequently

\[
\boxed{\dim V_3\equiv C_{122}+C_{300}\pmod4.}
\tag{2}
\]

These are universal identities for this block count, without any restriction on $V_1$ or on local or pair-supported intersections. The cancellation in (1) remains necessary: the [actual swapped circulant example](ground-cancellation-test.md) has $C_{033}\equiv C_{211}\equiv2\pmod4$.

Combine (2) with the [singular-ground Gauss theorem](singular-ground-gauss.md). Put

\[
H=L\cap(0\oplus E_1\oplus E_2\oplus E_3),
\qquad E_i=P_i^\perp\subset A_{16,i}.
\]

Its dimension is at least six. If $\dim H>6$, then $\dim V_3\equiv C_{122}\pmod4$. If $\dim H=6$, let $\nu$ count the nondegenerate forms among the three local polar forms restricted to $H$. Then

\[
\boxed{\dim V_3\equiv C_{122}+2\nu\pmod4.}
\tag{3}
\]

Thus the remaining factor-four problem at $(n,M,N)=(3,3,3)$ is exactly $C_{122}\equiv0\pmod4$ when $\dim H>6$, or $C_{122}\equiv2\nu\pmod4$ when $\dim H=6$. Neither remaining statement is established here.

## Weighted ground reduction

The trace argument applies to arbitrary $M,N,n$ with $M+2N=3n$. Let $\mathcal G_n\subset L$ be the set of ground labels surviving the reviewed modulo-four character reduction. For $v\in\mathcal G_n$, let $c(v)$ count its $B_8$ coordinates, and write

\[
C=|\mathcal G_n|,\qquad C^{(8)}=\sum_{v\in\mathcal G_n}c(v).
\]

Then the exact general congruence is

\[
\boxed{3C^{(8)}\equiv2M C\pmod4.}
\tag{4}
\]

To prove it, remove vacuum-energy shifts from all local characters. Put

\[
P(q)=\prod_{r\ge1}(1-q^r)^{-1},\quad
p=P(q^4),\quad A=\frac{P(q^2)^2}{P(q^4)},\quad D=q\frac{d}{dq}.
\]

The audited local congruences are

\[
\widetilde\chi_{8,Z}\equiv p^2,
\qquad
\widetilde\chi_{8,B}\equiv q^{1/2}A/p
\pmod4.
\tag{5}
\]

All omitted local character types are coefficientwise divisible by four. Also

\[
A\in1+2q^2\mathbb Z[[q^2]],\qquad
DA\in4\mathbb Z[[q^2]],\qquad
Dp\in4\mathbb Z[[q^4]].
\tag{6}
\]

For a surviving tuple with $c$ nonsingular $U_8$ coordinates, its normalized $U_8$-factor character is

\[
F_8\equiv q^{c/2}A^cp^{2M-3c}\pmod4.
\]

The exponent of $p$ may be negative; its inverse remains an integral power series with constant coefficient one. From (6),

\[
(2D-c)\bigl(q^{c/2}A^cp^{2M-3c}\bigr)
\in8\mathbb Z[[q^{1/2}]].
\tag{7}
\]

All local conformal weights are half-integral, so $2D$ preserves coefficientwise divisibility by four. Equation (5) may therefore be differentiated to obtain $2DF_8\equiv cF_8\pmod4$. If a tuple has an omitted $U_8$ character, the derivative of that factor remains divisible by four; if its omitted character belongs to a $U_{16}$ factor, that factor remains unchanged. Thus no omitted tuple contributes to this weighted trace modulo four either.

Let $e$ be the sum of the $M$ actual $U_8$ conformal vectors. Its zero mode acts on each tensor summand by the $U_8$-factor conformal weight. Consequently

\[
\operatorname{Tr}_{V_n}(2e_1)
\equiv\sum_{v\in L}c(v)[q^n]\widetilde\chi_v
\equiv C^{(8)}\pmod4,
\tag{8}
\]

where the first sum includes only surviving types. The last equality uses the full critical-grade reduction: higher descendants in each surviving tuple contribute zero modulo four at the distinguished grade. Multiplication by the fixed integer $c(v)$ retains that cancellation.

The conformal vector $e$ has central charge $8M$ and commutes with its original tensor complement. The weight-two one-point residue identity gives

\[
\operatorname{Tr}_{V_n}e_1=\frac{8M}{24}\dim V_n.
\tag{9}
\]

For completeness, $e-(M/(3n))\omega$ is primary of weight two; its scalar weakly holomorphic one-point modular form has zero constant term. This is the [reviewed conformal trace theorem](conformal-factor.md), with modularity supplied by [Dong–Mason, Proposition 3.1 and equation (3.4)](https://arxiv.org/html/math/0201318). Multiplying (9) by six gives $3\operatorname{Tr}_{V_n}(2e_1)=2M\dim V_n$. Combine (8) with $\dim V_n\equiv C\pmod4$ to prove (4).

The argument also applies to one chosen tensor conformal vector. For a specified $U_8$ coordinate $i$, let $C_{B_8,i}$ count surviving ground labels of type $B_8$ there. Then

\[
3C_{B_8,i}\equiv2C\pmod4.
\tag{10}
\]

For a specified $U_{16}$ coordinate $j$, the same calculation with its three surviving local characters yields

\[
C_{B_{16},j}+2C_{S_{16},j}\equiv0\pmod4.
\tag{11}
\]

Here its central charge is sixteen, and its doubled conformal trace is $4\dim V_n/3$; multiplying by three makes the right side zero modulo four. Equations (10)–(11) concern actual weighted ground counts, without an assumed permutation symmetry of the extension.

## Charge-72 cancellation

At $M=N=n=3$, equation (9) says $\operatorname{Tr}_{V_3}(2e_1)=2\dim V_3$. The six possible ground families give

\[
\begin{aligned}
C&=C_{033}+C_{113}+C_{122}+C_{202}+C_{211}+C_{300},\\
C^{(8)}&=3C_{033}+3C_{113}+2C_{122}+2C_{202}+C_{211}.
\end{aligned}
\]

Hence (8) gives

\[
C_{033}+C_{113}-C_{211}-2C_{300}\equiv0\pmod4.
\tag{12}
\]

Each individual position pattern is even by the [maximal-singular parity theorem](maximal-singular-parity.md): after total singularity removes one quadratic indicator, its Boolean degree is at most forty on the 42-dimensional space $L$. In particular, $C_{300}$ and $C_{211}$ are even. Thus (12) gives $C_{033}+C_{113}\equiv C_{211}\pmod4$, and adding $C_{211}$ proves (1).

Finally $C_{202}$ is divisible by four by the [quadratic ground-pattern theorem](quadratic-ground-count.md). Directly, fixing its two vacuum coordinates leaves a space of dimension at least fourteen. Inclusion-exclusion for its two $S_{16}$ coordinates imposes at most four more linear equations, leaving dimension at least ten. Its four prescribed local quadratic values have one relation from total singularity, so at most three quadratic equations remain. The Gauss-sum bound gives divisibility by $2^{\lceil10/2\rceil-3}=4$ for every term. Summing over positions retains the divisor. Together with (1) and the ground reduction, this proves (2).

## Check and scope

The [exact check](ground_trace_cancellation_check.py) verifies the differential congruence for all allowed $(M,c)$ with $M\le12$ through $q^{32}$, checks the six-pattern linear cancellation, and confirms the weighted congruence on both independently enumerated circulant examples. The all-$n$ weighted result and the universal charge-72 cancellation rest on (5)–(12), not on those finite examples. Run

```sh
uv run research/lin-pei-divisibility/work/ground_trace_cancellation_check.py
```

The argument uses the actual conformal-vector insertion and its exact residue, together with coefficientwise local character congruences. It does not turn the partial quadratic parity $q_8$ into an automorphism of $V$, and it does not infer an arithmetic conclusion from a formal invariant polynomial.

The `macwilliams_relation` agent independently reviewed the complete proof, including all-block trace normalization, preservation of divisibility under doubled differentiation, omitted types, critical descendant cancellation, position-resolved congruences, and the charge-72 reduction. It separately checked 55 differentiated products through $q^{128}$, including negative powers, and ran the final script. The final written note and the combined Gauss criterion passed its readback without correction. The route lead independently verified the local differential mechanism and the position-resolved trace identities.
