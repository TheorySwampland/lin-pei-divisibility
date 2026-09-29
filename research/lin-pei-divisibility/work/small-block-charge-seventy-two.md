# Small-block charge-seventy-two extension

The full [entry](../ENTRY.md), [problem](../input/problem.md), [balanced charge-72 theorem](unrestricted-pair-count.md), [conformal ground trace](ground-trace-cancellation.md), [quadratic pattern theorem](quadratic-ground-count.md), and Markdown skill were read for this continuation. This note completes two more actual mixed families at charge 72. It makes no assumption that the balanced theorem already covers a different block count.

## Result

Put $U_8=V_{\sqrt2E_8}^{+}$ and $U_{16}=V_{\sqrt2D_{16}^{+}}^{+}$. Every holomorphic simple-current extension $V$ of either

\[
U_8^{\otimes7}\otimes U_{16},\qquad
U_8^{\otimes5}\otimes U_{16}^{\otimes2}
\]

satisfies

\[
\boxed{12\mid\dim V_3.}
\tag{1}
\]

There are no restrictions on currents, local intersections, or pair-supported labels. The proof uses the actual module ground-count reduction and conformal traces. In the second family, the remaining count is already invariant under distinguished-plane translation, so its exact quotient comparison needs no new Fourier weight.

## Ground-count input

For $M+2N=9$, let $L\subset A_8^M\perp A_{16}^N$ be the maximal totally singular space defining the actual extension. Its dimension is $5M+9N=45-N$. Write $C_{abc}$ for the number of its vectors having $a$ coordinates of type $S_{16}$, $b$ coordinates of type $B_{16}$, and $c$ coordinates of type $B_8$, with every other coordinate vacuum. Counts include all choices of positions; the permitted triples satisfy

\[
2a+b+c=6,\qquad a+b\le N,\qquad c\le M.
\tag{2}
\]

The reviewed [full-character ground reduction](maximal-singular-parity.md) gives

\[
\dim V_3\equiv\sum_{(a,b,c)}C_{abc}\pmod4.
\tag{3}
\]

Two reviewed inputs apply to every such $L$, including extensions with local supported labels:

* When $N=1$ or $2$, each pattern with $b=0$ has count divisible by four, by the [quadratic pattern theorem](quadratic-ground-count.md). Its exponent is $\lceil(5+N-2a)/2\rceil$ and $a\le N<3$.
* For every specified $U_{16}$ coordinate, its conformal trace gives $C_{B_{16},j}+2C_{S_{16},j}\equiv0\pmod4$. Summing over the $N$ coordinates gives the [actual ground-trace identity](ground-trace-cancellation.md)

\[
\sum_{(a,b,c)}(b+2a)C_{abc}\equiv0\pmod4.
\tag{4}
\]

For completeness, the [Boolean pattern argument](maximal-singular-parity.md) makes every specified pattern even in these two families: after removing one quadratic factor using total singularity, the indicator degree is at most $14\cdot3-2=40$, below $\dim L=44$ or $43$. Summing over positions preserves evenness.

## One charge-sixteen block

For $(M,N)=(7,1)$, the complete list in (2) is

\[
C_{006},\qquad C_{015},\qquad C_{104}.
\]

The quadratic pattern theorem makes $C_{006}$ and $C_{104}$ divisible by four. Equation (4) becomes

\[
C_{015}+2C_{104}\equiv0\pmod4,
\]

so $4\mid C_{015}$. Equation (3) proves $4\mid\dim V_3$ for this family.

## Two charge-sixteen blocks

For $(M,N)=(5,2)$, the complete list is

\[
C_{015},\qquad C_{024},\qquad C_{104},\qquad C_{113},\qquad C_{202}.
\]

The counts $C_{104}$ and $C_{202}$ are divisible by four. Equation (4) therefore gives

\[
C_{015}+2C_{024}+3C_{113}\equiv0\pmod4.
\tag{5}
\]

Both $C_{024}$ and $C_{113}$ are even. Hence $2C_{024}\equiv0$ and $3C_{113}\equiv C_{113}\pmod4$. Consequently $C_{015}+C_{113}\equiv0\pmod4$, and (3) reduces universally to

\[
\boxed{\dim V_3\equiv C_{024}(L)\pmod4.}
\tag{6}
\]

The qualifier “universally” includes the auxiliary extension used below; zero local intersections have not been assumed.

## Exact quotient comparison

For each of the two charge-sixteen blocks use the actual coordinates

\[
A_{16,i}=R_i\perp(P_i\oplus P_i^*),\qquad
q(z,p,x)=q_{R_i}(z)+p_1x_1+p_2x_2.
\]

The distinguished singular plane is $P_i=\langle p_1,p_2\rangle$, its chosen dual singular plane is $P_i^*=\langle x_1,x_2\rangle$, and $E_i=P_i^\perp$. Put

\[
P=P_1\oplus P_2,\qquad P^*=P_1^*\oplus P_2^*,\qquad
W=A_8^5\perp R_1\perp R_2.
\]

Then $\dim P=\dim P^*=4$, $\dim W=78$, and the full 86-dimensional module space is $W\perp(P\oplus P^*)$, with $P^\perp=W\oplus P$.

Let $t=\dim(L\cap P)$ and $K=L\cap P^\perp$. Since $L=L^\perp$, the pairing map $L\to P^\vee$ has rank $4-t$. Thus

\[
\dim K=43-(4-t)=39+t.
\]

Project $K$ along $P$ onto $W$ and call the image $\overline K$. The projection has kernel $L\cap P$, so $\overline K$ is totally singular of dimension 39. It is maximal in the nondegenerate 78-dimensional $W$. Define

\[
L_0=\overline K\oplus P^*.
\tag{7}
\]

Its orthogonal singular summands have total dimension 43. Hence $L_0$ is an actual maximal singular extension space for the same original $U_8^5\otimes U_{16}^2$ tensor product. The module positivity and actual extension hypotheses are supplied by [Lam–Shimakura, Lemmas 3.3 and 3.6 and Table 3](https://arxiv.org/html/1010.5303) and [van Ekeren–Möller–Scheithauer, Theorem 4.2](https://arxiv.org/html/1507.08142). Its local singular planes $P_i^*$ give

\[
12\mid\dim V(L_0)_3
\tag{8}
\]

by the established [transverse-plane theorem](transverse-plane.md).

The type $B_{16}$ indicator vanishes outside $E_i$ and is exactly invariant under translation by $P_i$: inside $E_i$, it depends only on whether the residual even binary word has weight two modulo complement, and all four $P_i$ offsets have that same type. These are actual module predicates, not an assumed action of an arbitrary orthogonal map on the VOA.

Every vector counted by $C_{024}$ has both charge-sixteen coordinates of type $B_{16}$. Thus it belongs to $K$. Each element of $\overline K$ has exactly $2^t$ preimages in $K$, with identical charge-eight labels and identical two $B_{16}$ predicates. Also $L_0\cap P^\perp=\overline K$. Therefore the exact count equality is

\[
\boxed{C_{024}(L)=2^tC_{024}(L_0).}
\tag{9}
\]

Applying the universal reduction (6) to $L_0$, equation (8) implies $4\mid C_{024}(L_0)$. Equations (6) and (9) now give

\[
\dim V(L)_3\equiv2^t\dim V(L_0)_3\equiv0\pmod4.
\tag{10}
\]

Only the indicated count is compared; no equality of full characters or conformal replacement of factors is required. Finally, both original mixed extensions are framed, so the established [factor-three theorem](framed-route.md) combines with their four-divisibility to prove (1).

## Check and scope

The [exact companion check](small_block_charge_seventy_two_check.py) exhausts the possible ground-type triples, verifies the no-$B_{16}$ exponents and all modulo-four residue assignments satisfying the trace and parity hypotheses, checks the actual $B_{16}$ indicator and its distinguished-plane translation invariance on all $262144$ local labels, and checks the dimensions and dual-plane predicates in the quotient construction. It does not infer a universal theorem from sampled extensions. Run

```sh
uv run research/lin-pei-divisibility/work/small_block_charge_seventy_two_check.py
```

This proves precisely the two stated presentations. Combined with the previously proved pure-$U_8$ and balanced charge-72 cases, it leaves $(M,N)=(1,4)$ outside the results of this note.

The independent `u16_pair_review` agent passed the complete saved proof and ran all four exact checks. It rederived both pattern lists, the uniform trace and parity reductions, the maximal-singular quotient dimensions, the exact fiber multiplicity, and the application of the transverse-plane theorem without circularity. It separately reopened Lam–Shimakura's module and positivity statements and the EMS extension theorem, confirming that the comparison space defines an actual strongly rational holomorphic extension of the same original tensor product. No mathematical correction was required.
