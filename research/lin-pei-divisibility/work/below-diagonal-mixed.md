# Mixed extension below the diagonal

The full [entry](../ENTRY.md), [problem](../input/problem.md), actual module Fourier data, and Markdown skill were read for this continuation. The argument combines the general ground-pattern bound with a Fourier eigenfunction and the exact weighted quotient transfer. It proves a new uniform range without requiring a restriction on currents or locally supported vectors.

The [uniform boundary theorem](uniform-boundary-mixed.md) now proves twelve-divisibility for every actual mixed extension with \(1\le N\le n+1\), including all balanced presentations. The earlier reduction below remains valid.

## Result

Let $M,N\ge0$ and $n\ge1$ satisfy $M+2N=3n$. Every actual holomorphic simple-current extension $V$ of

\[
U_8^{\otimes M}\otimes U_{16}^{\otimes N},
\qquad U_8=V_{\sqrt2E_8}^{+},\quad U_{16}=V_{\sqrt2D_{16}^{+}}^{+},
\]

with $1\le N<n$ satisfies

\[
\boxed{12\mid\dim V_n.}
\tag{1}
\]

The conclusion holds for even and odd $n$. The proof below does not include $N=0$, where the weighted comparison creates no transverse plane; that separate family is already covered by the [quadratic ground-count theorem](quadratic-ground-count.md). The boundary $N=n$ requires additional arithmetic and is not covered by (1).

## Local eigenfunction

Use normalized Fourier transforms on the actual module groups $A_8$ and $A_{16}$, of dimensions ten and eighteen. Write $\delta$ for the vacuum indicator, $Q=(-1)^q$, $B$ for the half-weight orbit $B_{16}$, and $J=(1+Q)/2$ for the singular indicator, including zero. The reviewed [local Fourier matrix](module-orbit-fourier.md) gives

\[
\begin{aligned}
\mathcal S_8\delta&=1/32,&
\mathcal S_8B_8&=H_8/2,&H_8&=32\delta-Q_8,\\
\mathcal S_{16}B&=h/16,&
\mathcal S_{16}h&=16B,&
\mathcal S_{16}J&=(512\delta+Q)/2.
\end{aligned}
\tag{2}
\]

In the orbit order $(Z,P_\times,B_2,I_4,I_6,I_8,S_{16},N_{16})$ the values of $h$ are

\[
h=(15,15,8,3,0,-1,0,0).
\]

Define the integer function

\[
v=Qh=h-16B=(15,15,-8,3,0,-1,0,0).
\]

Then

\[
\boxed{\mathcal S_{16}v=-v,\qquad
\mathbf1_{S_{16}}\equiv J+v\pmod4.}
\tag{3}
\]

The first assertion follows exactly from (2). For the second, on the singular part of $E=P^\perp$ the value of $v$ is $-1$ modulo four; on its nonsingular part it is zero modulo four; and off $E$ it is zero. Both $v$ and $B$ are supported on $E$ and invariant under translation by the distinguished plane $P$. This includes the common value $v(0)=v(p)=15$ for nonzero $p\in P$.

For clarity, the previously used function $g=h-8B$ is not a Fourier eigenfunction: $\mathcal S_{16}g=16B-h/2$. It satisfies $v\equiv g\pmod4$, but (3) uses $v$ itself. This distinction avoids a normalization error in an initial informal calculation.

We use the integral Boolean filtration $\mathcal F$: a coefficient of degree $d$ is divisible by $2^{\lceil d/2\rceil}$. It is closed under products and binary-linear substitutions; a sum over an $r$-dimensional linear space is divisible by $2^{\lceil r/2\rceil}$. The reviewed [filtration input](four-u16-extension.md) gives

\[
H_8,Q\in\mathcal F,\qquad
2h|_E\in\mathcal F,\qquad
2v|_E=Q(2h|_E)\in\mathcal F.
\tag{4}
\]

No assertion that $v$ itself lies in $\mathcal F$ is needed.

## Ground pattern with a vacuum coordinate

Let $L\subset A_8^M\perp A_{16}^N$ be the actual maximal totally singular extension space. Its dimension is

\[
d=5M+9N=15n-N.
\]

The [full-character reduction](maximal-singular-parity.md) expresses $\dim V_n$ modulo four as the sum of actual ground-position counts. A pattern has $a$ coordinates of type $S_{16}$, $b$ of type $B_{16}$, and $c$ of type $B_8$, with every other coordinate vacuum, where

\[
2a+b+c=2n,\qquad a+b\le N,\qquad c\le M.
\tag{5}
\]

The [general ground-pattern Fourier bound](ground-pattern-fourier.md) states that each such position count $C$ satisfies

\[
v_2(C)\ge
\max\left\{0,\left\lceil\frac{n+N-2a-2b}{2}\right\rceil\right\}.
\tag{6}
\]

If at least one charge-sixteen coordinate is vacuum, then $a+b\le N-1$. Since $n>N$, (6) gives

\[
v_2(C)\ge\left\lceil\frac{n-N+2}{2}\right\rceil\ge2.
\tag{7}
\]

Thus only fully nonvacuum charge-sixteen patterns, those with $a+b=N$, can contribute to the critical residue. No parity theorem or conformal trace cancellation is used here.

## Replacement of the remaining singular indicator

Fix a position pattern with $a+b=N$. Replace every $S_{16}$ indicator by $J+v$ using (3). Let $T$ be one term in this expansion with $k\ge1$ factors $J$ and $a-k$ factors $v$. Its other factors are the original $b$ indicators $B$, the $c$ indicators $B_8$, and $M-c$ charge-eight vacuum indicators.

Because $L=L^\perp$, normalized Poisson summation gives equality between the sum of this product and the sum of its local Fourier transform over $L$. By (2)–(3), the common denominator is

\[
2^D,\qquad
D=5(M-c)+c+4b+k=7n-2N+k.
\tag{8}
\]

The last equality uses both equations in (5) and $a+b=N$. Apart from an irrelevant overall sign, the numerator contains $b$ factors $h$, $a-k$ factors $v$, the $c$ factors $H_8$, and $k$ factors $Q+512\delta$.

Expand the last product and choose $u$ of its $k$ factors to contribute $512\delta$. The resulting term has scalar $2^{9u}$ and is supported on a linear subspace of dimension at least

\[
r_0=d-2(N-k)-18u=15n-3N+2k-18u.
\tag{9}
\]

The $N-k$ factors $h$ or $v$ each impose membership in $E$ and require one power of two for the filtration (4). On the support, multiplying the remaining integrand by $2^{N-k}$ therefore puts it in $\mathcal F$. If $r_0$ is negative, use the actual dimension $r\ge\max(0,r_0)$; the weaker bound $\lceil r/2\rceil\ge\lceil r_0/2\rceil$ remains valid.

After including $2^{9u}$ and dividing by the exact denominator in (8), the valuation of this term is at least

\[
\begin{aligned}
9u+\left\lceil\frac{15n-3N+2k-18u}{2}\right\rceil
-(N-k)-(7n-2N+k)
&=\left\lceil\frac{n-N}{2}\right\rceil+k\\
&\ge2.
\end{aligned}
\tag{10}
\]

In particular every divided term is an integer multiple of four; there is no division by an even number inside a modular congruence. Summing over all choices of $u$ proves $4\mid T$.

Consequently every fully nonvacuum position count is congruent modulo four to the same product with each $S_{16}$ indicator replaced by $v$. This includes $a=0$, when no replacement is needed. The proof applies to every such pattern, regardless of the parities of $a,b,c$.

## Exact quotient comparison

Let $F:A_8^M\perp A_{16}^N\to\mathbb Z$ be the sum of these final weighted products over all fully nonvacuum position patterns satisfying (5). The preceding argument establishes the universal formula

\[
\dim V(L)_n\equiv\sum_{x\in L}F(x)\pmod4.
\tag{11}
\]

Equivalently, with an independent formal variable $T$, the same fixed function is

\[
F(x)=[T^{2n}]
\prod_{i=1}^M\bigl(\delta_{8,i}(x)+T B_{8,i}(x)\bigr)
\prod_{j=1}^N\bigl(T B_j(x)+T^2v_j(x)\bigr).
\tag{12}
\]

This specifies the integer weight independently of $L$ and includes every choice of occupied positions.

Every charge-sixteen factor in $F$ is either $v$ or $B$. Hence $F$ is supported where all such coordinates lie in $E_i$ and invariant under translation by $P=\bigoplus_iP_i$. These statements concern the actual local functions, including their values on the vacuum.

The [weighted quotient-transfer theorem](weighted-quotient-transfer.md) supplies a maximal singular space $L_0$ in the same actual module group, containing each local transverse plane, and the exact equality

\[
\sum_{x\in L}F(x)=2^t\sum_{x\in L_0}F(x),
\qquad t=\dim(L\cap P).
\]

The actual extension $V(L_0)$ has $12\mid\dim V(L_0)_n$. Formula (11) applies to it as well; no assumption excluding local support entered the proof. Thus

\[
\dim V(L)_n\equiv2^t\dim V(L_0)_n\equiv0\pmod4.
\]

Together with the [framed factor-three theorem](framed-route.md), this proves (1).

## Boundary and check

At $N=n$, the estimate (7) only guarantees a factor two for a pattern with one vacuum coordinate, while the $k=1$ term in (10) also has only a guaranteed factor two. These are precisely two steps where the proof stops; it does not resolve the larger balanced cases. At $n=7,N=5,M=11$, the argument applies to all critical patterns. After optional trace and no-$B_{16}$ reductions the two residual families would be $C_{148}$ and $C_{326}$, both satisfying $2a+b+c=14$; neither needs a separate cancellation for this proof.

The [companion program](below_diagonal_mixed_check.py) checks the exact local eigenfunction, its congruence and filtration certificate, the support and plane invariance on all local module labels, and the denominator and valuation identities for bounded pattern indices. It does not enumerate extension spaces or replace the symbolic proof of (10). Run

```sh
uv run research/lin-pei-divisibility/work/below_diagonal_mixed_check.py
```

The `framed_arithmetic` and `pair_block_replacement` agents independently passed the complete saved proof and ran all three checks successfully: the local Fourier identity, all 262,144 actual local labels, and 13,808 feasible pattern indices through $n=24$. Both reviews checked the fixed coefficient function (12), the potentially negative raw dimension bound, exact integrality before reduction modulo four, actual comparison-extension scope, and the strict boundary $1\le N<n$. The research lead separately read the complete proof and reran the check successfully. No correction was required in the saved proof.
