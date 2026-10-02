# Uniform mixed extension through the first boundary

The later [mixed-block completion](mixed-block-completion.md) proves $12\mid\dim V_n$ for every actual mixed $U_8/U_{16}$ extension, with no block-count or parity restriction. The scope and intermediate gaps described below belong to this earlier argument; they are no longer gaps in mixed-family divisibility.

The later [odd next-boundary theorem](odd-next-boundary-mixed.md) extends the result below to $N=n+2$ for every odd $n$, including the [seven-block charge-120](seven-block-charge120.md) and [nine-block charge-168](nine-block-charge168.md) cases. Together with the earlier pure and even-parameter results, it covers the Lin–Pei target at every charge for $N\le9$ and for $N=11$. The first unresolved odd-parameter presentation is $(n,M,N)=(7,1,10)$. The parity-free theorem below retains its original scope $1\le N\le n+1$.

The full [entry](../ENTRY.md), [problem](../input/problem.md), local Fourier and filtration certificates, and Markdown skill were read for this continuation. Total singularity removes one indicator in each relevant product. The resulting extra power of two extends the [below-diagonal theorem](below-diagonal-mixed.md) to the balanced family and the next mixed boundary.

## Result

Let $M,N\ge0$ and $n\ge1$ satisfy $M+2N=3n$. Every actual holomorphic simple-current extension $V$ of

\[
U_8^{\otimes M}\otimes U_{16}^{\otimes N},
\qquad U_8=V_{\sqrt2E_8}^{+},\quad U_{16}=V_{\sqrt2D_{16}^{+}}^{+},
\]

with $1\le N\le n+1$ satisfies

\[
\boxed{12\mid\dim V_n.}
\tag{1}
\]

There is no parity restriction on $n$ and no condition on currents or local support. In particular, all balanced presentations $M=N=n$ are covered. The proof concerns actual extensions of these specified factors, not every framed VOA. The pure family $N=0$ remains covered by the separate [pure-block theorem](quadratic-ground-count.md).

## Local input

Use the actual module groups $A_8,A_{16}$ of dimensions ten and eighteen. For each charge-sixteen factor let $P$ be its distinguished singular plane and $E=P^\perp$. Write $\delta$ for a vacuum indicator, $Q=(-1)^q$, $B=B_{16}$ for the half-weight orbit, and $J=(1+Q)/2$ for the singular indicator including zero. The normalized [local Fourier transform](module-orbit-fourier.md) satisfies

\[
\begin{aligned}
\mathcal S_8\delta&=1/32,&
\mathcal S_8B_8&=H_8/2,&H_8&=32\delta-Q_8,\\
\mathcal S_{16}\delta&=1/512,&
\mathcal S_{16}\mathbf1&=512\delta,&
\mathcal S_{16}B&=h/16,\\
\mathcal S_{16}v&=-v,&
\mathcal S_{16}J&=K/2,&K&=Q+512\delta,
\end{aligned}
\tag{2}
\]

where, in orbit order $(Z,P_\times,B_2,I_4,I_6,I_8,S_{16},N_{16})$,

\[
h=(15,15,8,3,0,-1,0,0),\qquad
v=Qh=h-16B=(15,15,-8,3,0,-1,0,0).
\]

The exact local congruences used below are

\[
\mathbf1_{S_{16}}\equiv J+v\pmod4,
\qquad
v|_E\equiv-\mathbf1_{q=0}\pmod4.
\tag{3}
\]

Both $v$ and $B$ vanish off $E$ and are invariant under translation by $P$, including translation of the vacuum.

The integral Boolean filtration $\mathcal F$ requires the coefficient of degree $d$ to be divisible by $2^{\lceil d/2\rceil}$. It is closed under products and binary-linear substitutions, and summation over an $r$-dimensional linear space produces a multiple of $2^{\lceil r/2\rceil}$. The reviewed [local certificate](four-u16-extension.md) and the eigenfunction calculation give

\[
H_8,K,Q\in\mathcal F,\qquad
2B_8\in\mathcal F,\qquad
2h|_E,\ 2v|_E,\ 32B|_E\in\mathcal F.
\tag{4}
\]

Here $2B_8=1-Q_8$, $2v=Q(2h)$, and the vacuum term of $K$ has coefficient $512$ through degree eighteen. The actual local coordinates, rather than an asserted VOA lift of an arbitrary orthogonal map, are used throughout.

## Removing a singular indicator

Let $L\subset A_8^M\perp A_{16}^N$ be the maximal totally singular space specifying the actual extension, with

\[
\dim L=15n-N,\qquad
\sigma=\left\lceil\frac{n-N}{2}\right\rceil.
\]

Fix a critical ground position pattern having $a$ factors $S_{16}$, $b$ factors $B_{16}$, $c$ factors $B_8$, and vacuum factors elsewhere. Put $p=N-a-b$. Then

\[
2a+b+c=2n,\qquad
M-c=n-N+a-p\ge0.
\tag{5}
\]

Expand the first congruence in (3) at all $a$ outside-singular positions. Consider a term with $k\ge1$ factors $J$ and $a-k$ factors $v$. One selected $J$ may be replaced by the constant function one modulo four after restriction to $L$.

Indeed, if any remaining $J$ vanishes, both products vanish. If a $v$ factor has a nonsingular label, its value is divisible by eight, so both products vanish modulo four. Otherwise all those factors have singular labels. Every $B_8$ and $B_{16}$ label is nonsingular, and $b+c$ is even by (5). Total singularity of $L$ therefore forces the selected coordinate to be singular as well. This proves the replacement pointwise on $L$; it does not require a pairing or an even number of extension labels.

Apply normalized Poisson summation to the resulting integer-weighted sum. The freed charge-sixteen coordinate contributes $512\delta$, the remaining $k-1$ factors $J$ contribute $K/2$, and the other transforms are given in (2). Up to an irrelevant sign the scalar is $2^{-D}$, where

\[
\begin{aligned}
D&=5(M-c)+c+9p+4b+(k-1)-9\\
 &=7n-2N+p+k-10.
\end{aligned}
\tag{6}
\]

The transformed integrand is supported where the freed coordinate is zero and the $N-p-k$ coordinates carrying $h$ or $v$ belong to $E$. Thus its support has dimension at least

\[
r_0=15n-N-18-2(N-p-k)
=15n-3N+2p+2k-18.
\]

Multiplication by $2^{N-p-k}$ puts the restricted integrand in $\mathcal F$. Its transformed sum, including the scalar in (6), has valuation at least

\[
\left\lceil\frac{r_0}{2}\right\rceil-(N-p-k)-D
=\sigma+p+k+1.
\tag{7}
\]

When a rough dimension bound is negative, the actual nonnegative support dimension only improves the displayed estimate. Likewise $D$ is an integer scalar exponent, and need not be positive. Every division used in (7) is justified by the valuation bound on the numerator before reducing modulo four.

For $N\le n+1$ one has $\sigma\ge0$. Since $k\ge1$, (7) is at least two. Every term containing a $J$ therefore vanishes modulo four. We have proved the positionwise replacement

\[
\boxed{C^{\mathrm{position}}_{abc}
\equiv \sum_{x\in L}
\Bigl(\text{the same product with every }S_{16}\text{ replaced by }v\Bigr)
\pmod4.}
\tag{8}
\]

No conformal trace cancellation or parity bound on the original count is needed.

## Removing a vacuum pattern

Consider the weighted product on the right of (8), now with $p\ge1$. Restrict to the linear subspace where all $p$ charge-sixteen vacuum coordinates are zero, the remaining $N-p$ charge-sixteen coordinates lie in $E$, and the $M-c$ charge-eight vacuum coordinates are zero. Its dimension is at least

\[
\begin{aligned}
r_1&=15n-N-18p-2(N-p)-10(M-c)\\
&=5n+7N-10a-6p.
\end{aligned}
\tag{9}
\]

If $a\ge1$, one selected factor $v$ can be replaced by $-1$ modulo four on this support. If any other $v$ is nonsingular, both products vanish modulo four. Otherwise those coordinates are singular and total singularity, together with even $b+c$, makes the selected coordinate singular. Its value is then $-1$ modulo four by (3). The condition that this coordinate belongs to $E$ remains imposed after its factor is removed.

The remaining factors need

\[
5b+c+(a-1)=2n+4N-5a-4p-1
\]

powers of two to lie in $\mathcal F$, by (4). Hence the selected weighted sum is divisible by

\[
2^{\left\lceil r_1/2\right\rceil-(5b+c+a-1)}
=2^{\sigma+p+1},
\tag{10}
\]

which is a multiple of four.

If $a=0$, no $v$ removal is available. Directly using the same support and filtration gives exponent $\sigma+p$. Feasibility in (5) now says $n-N-p\ge0$. Since $p\ge1$, this forces $\sigma\ge1$, so $\sigma+p\ge2$ as well.

Thus every weighted pattern with a charge-sixteen vacuum coordinate vanishes modulo four. In particular, the balanced single-vacuum marginal is not an additional obstruction: the extra power in (10) supplies its missing divisor.

## Weighted quotient comparison

The [full-character ground reduction](maximal-singular-parity.md), (8), and the vacuum argument give

\[
\dim V(L)_n\equiv S_F(L):=\sum_{x\in L}F(x)\pmod4,
\tag{11}
\]

where the following fixed integer function is independent of $L$:

\[
F(x)=[T^{2n}]
\prod_{i=1}^M\bigl(\delta_{8,i}(x)+T B_{8,i}(x)\bigr)
\prod_{j=1}^N\bigl(T B_j(x)+T^2v_j(x)\bigr).
\tag{12}
\]

Every charge-sixteen factor in (12) is either $B$ or $v$. Therefore $F$ is supported on $P^\perp$, where $P=\bigoplus_jP_j$, and invariant under all translations by $P$.

The [weighted quotient-transfer theorem](weighted-quotient-transfer.md) gives an actual comparison extension space $L_0$ with local transverse singular planes and

\[
S_F(L)=2^tS_F(L_0),\qquad t=\dim(L\cap P).
\]

Its known local-plane divisor is $12\mid\dim V(L_0)_n$. Formula (11) holds for $L_0$ as well, since no current or support exclusion was imposed. Consequently $4\mid\dim V(L)_n$. The [framed factor-three theorem](framed-route.md) proves (1).

## Scope and check

The balanced specialization settles all four residual families at $n=5$: after (8), the $C_{224}$ family has one vacuum coordinate and vanishes by (10), while the other three families combine into a quotient-compatible weight. No separate vanishing of every fully nonvacuum family is asserted.

For $N=n+2$, the quantity $\sigma$ is $-1$. A fully nonvacuum expansion term with $k=1$ and a weighted pattern with one vacuum coordinate may then each have only the guaranteed factor two. This proof makes no claim for that boundary. The first presentation left by this proof alone is $(n,M,N)=(5,1,7)$; the later theorem cited above now covers it.

Together with the known all-even-parameter result, (1) proves the full Lin–Pei target at every charge for every mixed presentation with $N\le6$, and also for $N=8$. For the latter isolated block count, feasibility forces $n\ge6$, and every feasible odd $n$ has $n\ge7$ and hence $N\le n+1$. These are statements about the target divisor; uniform twelve-divisibility outside the range in (1) is not asserted.

The [companion program](uniform_boundary_mixed_check.py) checks the exact local transforms and filtration certificates, the pointwise removal arguments on quadratic-charge profiles, and the two valuation identities on a bounded exhaustive set of feasible pattern indices. It does not enumerate maximal singular extension spaces, and the arbitrary-parameter proof is (5)–(10). Run

```sh
uv run research/lin-pei-divisibility/work/uniform_boundary_mixed_check.py
```

The research lead independently passed both valuation calculations and the total-singularity arguments before this note was written. The `framed_arithmetic` agent then independently rederived the complete argument, passed the final saved-file readback, and ran all four checks successfully: the local certificates, 4,000 quadratic-charge profiles, 16,852 feasible patterns with 102,023 nonempty singular-indicator terms, and the stated all-charge coverage. Its review explicitly retained the $E$ condition after removing a $v$ factor, checked the $a=0$ feasibility branch and the actual comparison extension, and found no correction.
