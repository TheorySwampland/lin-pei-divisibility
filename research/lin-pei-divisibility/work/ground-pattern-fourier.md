# Fourier bound for a ground pattern

The full [entry](../ENTRY.md), [problem](../input/problem.md), [actual module model](mixed-block-filtration.md), [vacuum-and-half-weight bound](three-block-charge120.md), and [four-block charge-120 proof](four-block-charge120.md) were read. The Markdown style skill is applied. This note records the general positionwise bound implicit in the outside-singular Fourier transform, keeping it separate from the particular block-count completions.

## Result

Let $V$ be an actual holomorphic simple-current extension of $U_8^{\otimes M}\otimes U_{16}^{\otimes N}$, where $M+2N=3n>0$, and let

\[
L\subset A_8^M\perp A_{16}^N,\qquad \dim L=15n-N
\]

be its maximal totally singular module space. Fix a feasible critical ground pattern with $a$ coordinates of type $S_{16}$, $b$ of type $B_{16}$, $c$ of type $B_8$, and all other coordinates vacuum. Thus

\[
2a+b+c=2n,\qquad a+b\le N,\qquad c\le M.
\]

Let $C$ be its exact number of labels in $L$. Then

\[
\boxed{2^{\max\{0,\lceil(n+N-2a-2b)/2\rceil\}}\mid C.}
\tag{1}
\]

Equivalently, if $r=N-a-b$ is the number of charge-sixteen vacuum coordinates, the exponent is

\[
\max\{0,\lceil(n-N)/2\rceil+r\}.
\tag{2}
\]

The conclusion is positionwise for every actual $L$, with no condition on currents or supported intersections. It extends the earlier $a=0$ Fourier bound. For $b=0$, the separate quadratic-pattern theorem can supply a stronger divisor; no optimality of (1) is claimed.

## Exact local transform

Write $\delta$ for a vacuum indicator, $Q=(-1)^q$, and $B=B_{16}$. On $A_{16}$ use its distinguished singular plane $P$, perpendicular space $E=P^\perp$, and residual quotient $R=E/P$ of dimension fourteen. The normalized [actual Fourier matrices](module-orbit-fourier.md) give

\[
\begin{aligned}
\mathcal S_8\delta&=1/32,& \mathcal S_8B_8&=H_8/2,& H_8&=32\delta-Q_8,\\
\mathcal S_{16}\delta&=1/512,& \mathcal S_{16}B&=h/16,&
2\mathcal S_{16}S_{16}&=K-Q\ell,
\end{aligned}
\tag{3}
\]

where

\[
K=Q+512\delta,\qquad \ell=\mathbf1_E+128\mathbf1_P,
\qquad h=(15,15,8,3,0,-1,0,0).
\]

The orbit order for $h$ is $(Z,P_\times,B_2,I_4,I_6,I_8,S_{16},N_{16})$. Both $h$ and $\ell$ vanish off $E$. The transform of $S_{16}$ follows from

\[
\mathcal S_{16}S_{16}=256\delta-64\mathbf1_P+\tfrac12(1-\mathbf1_E)Q
\]

and the fact that $Q=1$ on $P$.

Use the integral Boolean filtration $\mathcal F$: a degree-$d$ multilinear coefficient is divisible by $2^{\lceil d/2\rceil}$. Products and binary-linear substitutions preserve it, and its sum over an $m$-dimensional linear space is divisible by $2^{\lceil m/2\rceil}$. The local facts needed here are

\[
H_8\in\mathcal F,\qquad K\in\mathcal F,\qquad Q\in\mathcal F,
\qquad 2h|_E\in\mathcal F,
\qquad \ell|_E\in\mathcal F.
\tag{4}
\]

For $H_8$, the vacuum term has coefficient $32$ through degree ten. For $K$, its vacuum term has coefficient $512$ through degree eighteen. Every quadratic sign belongs to $\mathcal F$. The complete finite-difference certificate for $2h$ is in the [unrestricted-pair theorem](unrestricted-pair-count.md). Finally $\ell|_E=1+128\delta_{0,R}$ has the required coefficient divisibility through degree fourteen. Each assertion survives arbitrary linear restriction to the relevant subspace of $L$.

## Pattern proof

Let $I_S,I_B,I_8$ be the indicated position sets of cardinalities $a,b,c$. Poisson summation over $L=L^\perp$ gives

\[
2^{7n-N-b}C
=\sum_{v\in L}
\prod_{i\in I_8}H_8(v_i)
\prod_{j\in I_B}h(v_j)
\prod_{k\in I_S}\bigl(K(v_k)-Q(v_k)\ell(v_k)\bigr).
\tag{5}
\]

The exact denominator calculation is

\[
5(M-c)+c+9(N-a-b)+4b+a
=7n-N-b,
\tag{6}
\]

using $M+2N=3n$ and $c=2n-2a-b$. In particular, the denominator exponent is independent of $a$ after the critical-weight condition is used.

Expand the last product in (5), choosing the $-Q\ell$ term at a subset $J\subset I_S$ of size $s$. The resulting summand is supported on the linear subspace where the $b+s$ coordinates in $I_B\cup J$ lie in $E$. This space has dimension at least

\[
15n-N-2b-2s.
\]

Multiplication of its summand by $2^b$ puts it in $\mathcal F$, by (4). Its sum is therefore divisible by

\[
2^{\left\lceil(15n-N-2b-2s)/2\right\rceil-b}.
\]

The exponent is minimized at $s=a$. Subtracting the denominator exponent in (5) gives

\[
\left\lceil\frac{15n-N-2a-2b}{2}\right\rceil-b-(7n-N-b)
=\left\lceil\frac{n+N-2a-2b}{2}\right\rceil.
\]

Every term in the expansion has this divisibility, so their signed sum does too. Integrality of $C$ handles a negative final bound, proving (1).

## Immediate reduction

When $n>N$, every pattern with at least one charge-sixteen vacuum coordinate has $r\ge1$ and hence exponent at least two in (2). Its contribution vanishes modulo four in the exact full-character ground reduction. The possible remaining contribution is therefore supported on patterns where all $N$ charge-sixteen coordinates are nonvacuum.

In particular this applies to both boundary ranges $N=n-2$ and $N=n-1$, without a parity assumption on $n$. The bound alone does not prove that the remaining fully active contribution vanishes. It supplies the reduction needed for a separate invariant-marginal argument.

## Check and review

The [companion check](ground_pattern_fourier_check.py) verifies all local Fourier identities and the filtration certificates, the full general denominator identity and every subset exponent on a bounded exhaustive set of feasible parameters, and the stated vacuum-coordinate corollary. The proof of arbitrary-parameter divisibility is (3)–(6), not an extrapolation from that set. Run

```sh
uv run research/lin-pei-divisibility/work/ground_pattern_fourier_check.py
```

The independent `u16_pair_review` agent passed the complete saved note and script and ran all three exact checks: 70,328 feasible patterns and 828,596 subset sizes. It separately verified the exact denominator, global filtration for $K$, the dimension bound and loss for each selected subset, minimization at $s=a$, the vacuum-coordinate form of the exponent, and the $n>N$ corollary. The review confirmed that the proof applies to every actual maximal singular extension, without a local-support or current assumption. No correction was required.
