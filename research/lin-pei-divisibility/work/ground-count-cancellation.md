# Ground count cancellation

The fixed [entry](../ENTRY.md) and the reviewed [maximal-singular parity result](maximal-singular-parity.md) determine the scope of this note. The Markdown skill was read before writing. This is a global count argument for actual holomorphic simple-current extensions, using cancellation among the highest-degree terms after summing all critical ground-space patterns.

## Reviewed result

Let

\[
U_8=V_{\sqrt2E_8}^{+},\qquad U_{16}=V_{\sqrt2D_{16}^{+}}^{+},
\qquad M+2N=3n.
\]

Every holomorphic simple-current extension of $U_8^{\otimes M}\otimes U_{16}^{\otimes N}$ with

\[
\boxed{N\le n+2}
\tag{1}
\]

satisfies

\[
\boxed{6\mid\dim V_n.}
\tag{2}
\]

The previous [parity theorem](maximal-singular-parity.md) covered $N\le n+1$. The new boundary includes every extension of $U_{16}^{\otimes6}$ at $c=96$ and of $U_8\otimes U_{16}^{\otimes7}$ at $c=120$. At $n\equiv2\pmod4$, equation (2) gives the full Lin–Pei target. At odd $n$, the required factor four remains a separate problem; no four-divisibility conclusion is claimed here.

## Actual count and critical pattern

The actual module space is $A_8^M\oplus A_{16}^N$, and an extension corresponds to a maximal totally singular subspace $L$ of dimension

\[
d=5M+9N=15n-N.
\]

The extension existence and module identification are those already source-audited in the preceding [mixed-block note](mixed-block-filtration.md), using [Lam–Shimakura](https://arxiv.org/html/1010.5303) and [van Ekeren–Möller–Scheithauer](https://arxiv.org/html/1507.08142). The exact character reduction in [maximal-singular-parity.md](maximal-singular-parity.md) says that $\dim V_n$ modulo four is the number of module tuples whose coordinates have types $Z_8,B_8,Z_{16},S_{16},B_{16}$ and whose total ground weight is $n$. Thus evenness of this count suffices, since the factor three is already known for every framed VOA.

Only $N=n+2$ needs proof. Then

\[
M=n-4,\qquad N=M+6,\qquad d=14n-2,
\tag{3}
\]

so necessarily $n\ge4$. Let $a,b,c$ count the $S_{16},B_{16},B_8$ coordinates. Their ground weight condition is $2a+b+c=2n$. After removing one quadratic indicator by total singularity as in the preceding proof, the degree is bounded by

\[
18n-2N-2(a+c)-2\le14n-2=d.
\]

Equality requires $a+b=N$, so every $U_{16}$ coordinate is nonvacuum. In these critical patterns,

\[
a=M+2-c,\qquad b=4+c,\qquad0\le c\le M.
\tag{4}
\]

Every other pattern has degree at most $d-2$. Only the sum of the leading forms of the patterns in (4) can obstruct parity. For $M=1$, these are the two families with $(a,b,c)=(3,4,0)$ and $(2,5,1)$.

## Exterior leading form

Work over $\mathbb F_2$. The leading homogeneous form of a Boolean polynomial transforms under a binary-linear substitution by exterior-algebra substitution: a repeated variable lowers Boolean degree and gives zero in the top exterior form. The sum of a Boolean function on $L\cong\mathbb F_2^d$ is its degree-$d$ coefficient. It therefore suffices to show that the combined leading exterior form of all critical patterns is zero on $L$.

For a two-form $q$, let $\gamma_r(q)$ be its divided exterior power. In coordinates it is the sum of the Pfaffian minors of size $2r$, multiplied by the corresponding exterior monomials. These powers commute with linear pullback and satisfy

\[
\Gamma_q(t):=\sum_{r\ge0}\gamma_r(q)t^r,
\qquad\Gamma_{q+q'}(t)=\Gamma_q(t)\Gamma_{q'}(t),
\]

\[
\gamma_r(q)\gamma_s(q)=\binom{r+s}{r}\gamma_{r+s}(q).
\tag{5}
\]

A form of rank at most $2r$ has no divided powers above $r$. These statements follow directly from the Pfaffian formula, or by putting an alternating form into symplectic normal form. All positive-degree exterior forms square to zero over $\mathbb F_2$.

For the $i$th $U_{16}$ factor use the reviewed coordinates $A_{16}=R_i\perp H\perp H$, with $E_i=P_i^\perp$ given by $x_i=y_i=0$. Set

\[
r_i=x_i y_i,\qquad R_0=\prod_{i=1}^Nr_i,
\qquad a_i=\gamma_1(q_i),\quad b_i=\gamma_2(q_i),\quad c_i=\gamma_4(q_i),
\tag{6}
\]

where $q_i$ is the quadratic two-form on the fourteen-dimensional residual space $R_i$. The indexed letters in (6) denote exterior forms; the unindexed letters in (4) denote type counts. In the fourteen residual coordinates, $q_i=e_2$ and $\gamma_j(q_i)=e_{2j}$: every relevant Pfaffian of the alternating matrix with every off-diagonal entry one equals one in characteristic two. Thus the top form of the local factor $\kappa_i=1+e_4+e_8$ is $c_i$.

For the $j$th $U_8$ factor let $p_j$ denote its quadratic two-form, and set

\[
\alpha_j=\gamma_1(p_j),\qquad\beta_j=\gamma_2(p_j),\qquad\chi_j=\gamma_4(p_j).
\tag{7}
\]

The top form of its nonsingular indicator is $\alpha_j$. The top form of its vacuum indicator is its volume form

\[
\gamma_5(p_j)=\alpha_j\chi_j.
\tag{8}
\]

The rank bounds fourteen and ten, together with (5), give the exact factorizations

\[
\Gamma_{q_i}(t)=(1+a_it)(1+b_it^2)(1+c_it^4),
\qquad
\Gamma_{p_j}(t)=(1+\alpha_jt)(1+\beta_jt^2)(1+\chi_jt^4).
\tag{9}
\]

In the second identity, products beyond degree five vanish; in particular $\beta_j\chi_j=\gamma_6(p_j)=0$.

Total singularity identifies the sum of the full local quadratic two-forms with zero after pullback to $L$. Every omitted hyperbolic term from an $A_{16}$ factor contains $x_i$ or $y_i$. Multiplication by $R_0$ kills each such term and every divided-power expression containing it. Consequently

\[
R_0\,\Gamma_{\sum_iq_i}(t)
=R_0\,\Gamma_{\sum_jp_j}(t).
\tag{10}
\]

This identity holds whether or not the pullback of $R_0$ is itself zero. No equality of the residual forms before multiplication by $R_0$ is assumed.

## Global cancellation

In every critical pattern delete the quadratic indicator in the last $U_{16}$ coordinate. Its required value is forced by the other type indicators and total singularity. This works whether that coordinate has type $S_{16}$ or $B_{16}$. The local top forms after this deletion are

| Type | Ordinary coordinate | Last $U_{16}$ coordinate |
| --- | --- | --- |
| $S_{16}$ | $r_i a_i$ | $r_N$ |
| $B_{16}$ | $r_i a_i c_i$ | $r_Nc_N$ |

Define the common factor

\[
F=R_0\left(\prod_{i=1}^{N-1}a_i\right)
\left(\prod_{j=1}^M\alpha_j\right).
\tag{11}
\]

If $c$ of the $U_8$ factors are nonsingular, the other $M-c$ supply their factors $\chi_j$, while $4+c$ of the $U_{16}$ factors supply their $c_i$. Summing independently over these positions gives the total leading form

\[
\begin{aligned}
\Omega
&=F\sum_{c=0}^M e_{4+c}(c_1,\ldots,c_N)
                  e_{M-c}(\chi_1,\ldots,\chi_M)\\
&=F\,e_{M+4}(c_1,\ldots,c_N,\chi_1,\ldots,\chi_M).
\end{aligned}
\tag{12}
\]

The second equality follows by expanding the elementary symmetric polynomial: because there are only $M$ variables $\chi_j$, every potentially nonzero term has between four and $M+4$ of the variables $c_i$ and occurs in the first line.

Now multiply (10) by the other factors of $F$. All $a_i$ terms with $i<N$ and all $\alpha_j$ terms in (9) disappear by square-zero multiplication. Taking even powers of the original parameter and renaming its square as $t$ eliminates the remaining factor $1+a_Nt$ and gives

\[
F\prod_{i=1}^N(1+b_it)(1+c_it^2)
=F\prod_{j=1}^M(1+\beta_jt)(1+\chi_jt^2).
\tag{13}
\]

Each displayed factor is its own inverse. Multiply (13) by its right-hand product, then by the product of all $c_i$ and $\chi_j$ factors. This yields

\[
F\underbrace{\prod_{i=1}^N(1+b_it)\prod_{j=1}^M(1+\beta_jt)}_{B(t)}
=F\underbrace{\prod_{i=1}^N(1+c_it^2)\prod_{j=1}^M(1+\chi_jt^2)}_{C(t^2)}.
\tag{14}
\]

There are only $N+M=2M+6$ factors in $B(t)$. Its coefficient of $t^{2M+8}$ is therefore zero. The coefficient at that degree on the right of (14) is exactly the obstruction $\Omega$ in (12). Hence $\Omega=0$.

All other pattern contributions have degree below $d$, and the combined degree-$d$ form vanishes. The total ground-space count is even. This proves (2).

## Scope and check

The argument uses the complete sum of critical patterns, total singularity, and the local rank bounds through their exact divided-power factorizations. It does not improve the local Boolean filtration and does not claim parity for arbitrary numbers of blocks. In particular, it does not yet prove four-divisibility at $(n,M,N)=(3,1,4)$ or $(5,1,7)$.

The [exact exterior check](ground_count_cancellation_check.py) verifies the critical-pattern degree enumeration and generating-series elimination, with an additional full square-zero expansion for the first odd boundary case $M=1$. The proof applies to every actual maximal singular extension; the extension space itself is not enumerated or sampled.

The independent reviewer audited both the initial $M=1$ cancellation and the uniform $N\le n+2$ strengthening, including the Boolean associated graded algebra, Pfaffian naturality, the annihilation of hyperbolic divided-power contributions by $R_0$, and the $M=0$ boundary. Independent pattern checks for $0\le M\le30$ and exact square-zero checks at $M=0,1$ passed. No correction was required.
