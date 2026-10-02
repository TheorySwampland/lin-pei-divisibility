# Mixed block completion

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read. Commuting partial quotient operators complete the mixed-block problem. The argument uses exact integer sums and applies to every block count, without a parity restriction on the parameter.

## Result

Let $M,N\ge0$ and $M+2N=3n>0$. Every actual holomorphic simple-current extension $V$ of

\[
U_8^{\otimes M}\otimes U_{16}^{\otimes N},
\qquad U_8=V_{\sqrt2E_8}^{+},\quad U_{16}=V_{\sqrt2D_{16}^{+}}^{+},
\]

satisfies

\[
\boxed{12\mid\dim V_n.}
\tag{1}
\]

This proves the full Lin–Pei target throughout this actual mixed family, including all even parameters. It does not assert that every framed VOA, or every holomorphic VOA, has such a presentation.

The proof for $N>0$ is given below. When $N=0$, the [quadratic ground-count theorem](quadratic-ground-count.md), specialized to $a=N=0$, gives valuation at least $\lceil(n+2)/2\rceil\ge2$ for every critical pattern. The framed factor three then gives (1) in the pure family as well.

## Actual input

The module space is the plus-type quadratic space

\[
\mathcal A=A_8^{\perp M}\perp A_{16}^{\perp N},
\qquad \dim A_8=10,\quad\dim A_{16}=18.
\]

An extension is specified by a maximal totally singular subspace $L$ of dimension $d=5M+9N=15n-N$. Every maximal totally singular subspace used below gives an actual strongly rational holomorphic extension, by the [reviewed realization theorem](weighted-quotient-transfer.md#actual-comparison-extension).

For each charge-sixteen coordinate use the fixed actual decomposition

\[
A_{16,i}=R_i\perp(P_i\oplus P_i^*),
\qquad E_i=P_i^\perp=R_i\oplus P_i,
\]

where $P_i,P_i^*$ are dual singular planes and $\dim R_i=14$. An extension space containing one local $P_i^*$ has critical dimension divisible by twelve, by the [transverse-plane theorem](transverse-plane.md).

Write $\delta$ for a vacuum indicator, $B_8$ and $B_{16}$ for the actual half-weight indicators, and $S_{16}$ for the actual outside-singular indicator. Put $J_i=(1+(-1)^{q_i})/2$ and $g_i=-\mathbf1_{E_i}J_i$. By the definition of the outside-singular indicator, one has the exact identity

\[
S_{16,i}=J_i+g_i.
\tag{2}
\]

Both $B_{16,i}$ and $g_i$ vanish off $E_i$ and are invariant under every translation by $P_i$ on $E_i$, including translations of the vacuum. For $g_i$, this follows because the quadratic form on $E_i$ descends to $R_i$. For $B_{16,i}$, it is the actual residual binary-weight-two indicator, independent of the $P_i$ coordinate, as recorded in the [actual coordinate calculation](maximal-singular-parity.md#boolean-indicator). The charge-eight indicator is $B_8=q_8$, with values zero and one.

The all-parameter [full-character ground reduction](maximal-singular-parity.md#modulo-four-strengthening) gives

\[
\dim V(L)_n\equiv
\sum_{x\in L}[T^{2n}]
\prod_{j=1}^M(\delta_{8,j}+TB_{8,j})
\prod_{i=1}^N(\delta_{16,i}+TB_{16,i}+T^2S_{16,i})
\pmod4.
\tag{3}
\]

All functions in this formula are fixed actual module functions, independent of the extension space.

## Partial quotient operator

For $R\subseteq\{1,\ldots,N\}$ put $P_R=\bigoplus_{i\in R}P_i$ and $P_R^*=\bigoplus_{i\in R}P_i^*$. The fixed split identifies

\[
P_R^\perp=\mathcal A_R\oplus P_R,
\qquad
\mathcal A_R=A_8^{\perp M}\perp\bigperp_{i\in R}R_i
\perp\bigperp_{i\notin R}A_{16,i}.
\]

Let $\pi_R$ be projection along $P_R$, and define

\[
t_R(L)=\dim(L\cap P_R),\qquad
\overline L_R=\pi_R(L\cap P_R^\perp),\qquad
L_R=\overline L_R\oplus P_R^*.
\tag{4}
\]

The pairing map from $L$ to $P_R^\vee$ has rank $2|R|-t_R(L)$ because $L=L^\perp$. Thus $\dim\overline L_R=d-2|R|$, half the dimension of $\mathcal A_R$. Its quadratic form vanishes, so it is maximal totally singular in $\mathcal A_R$. Consequently $L_R$ is maximal totally singular in the original actual module space. For nonempty $R$, it contains a local transverse plane and therefore

\[
12\mid\dim V(L_R)_n.
\tag{5}
\]

Work in the free abelian group with one basis symbol $[L]$ for each maximal totally singular subspace. Define an integer-linear operator by

\[
\mathsf T_R[L]=2^{t_R(L)}[L_R],
\qquad \mathsf T_i=\mathsf T_{\{i\}},\qquad \mathsf T_\varnothing=1.
\tag{6}
\]

The coefficient in (6) is essential. For disjoint $R,S$, the two successive projections give the same space $L_{R\cup S}$, and

\[
\dim(L_R\cap P_S)
=\dim(L\cap(P_R\oplus P_S))-\dim(L\cap P_R).
\tag{7}
\]

Indeed, this intersection is the image of $L\cap(P_R\oplus P_S)$ under projection along $P_R$; the inserted $P_R^*$ has no component in $P_S$. Hence the exponents telescope and

\[
\mathsf T_S\mathsf T_R=\mathsf T_{R\cup S}\qquad(R\cap S=\varnothing).
\tag{8}
\]

Also $L_i\cap P_i=0$ and $(L_i)_i=L_i$, so $\mathsf T_i^2=\mathsf T_i$. In particular, the single-coordinate operators commute.

For any fixed integer function $H$ on the module space, write $\Phi_H([L])=\sum_{x\in L}H(x)$ and extend linearly. If $H$ is supported on $P_i^\perp$ and invariant under $P_i$ translations there, the projection fibers in (4) have size $2^{t_i(L)}$, while $L_i\cap P_i^\perp=\overline L_i$. Therefore

\[
\boxed{\Phi_H\mathsf T_i=\Phi_H.}
\tag{9}
\]

This exact identity holds for every maximal singular space. It needs no division, and permits arbitrary dependence on all other coordinates.

## Alternating projection

Set

\[
\mathsf D=\prod_{i=1}^N(1-\mathsf T_i)
=\sum_{R\subseteq\{1,\ldots,N\}}(-1)^{|R|}\mathsf T_R.
\tag{10}
\]

Expand the fixed polynomial in (3) using (2). Any resulting product containing a $B_{16,i}$ or $g_i$ factor satisfies the hypotheses of (9) at that coordinate. Commutativity lets its $(1-\mathsf T_i)$ factor be placed next to the evaluation functional. Thus every such product is annihilated exactly by $\mathsf D$.

It remains to handle expanded products whose every charge-sixteen coordinate is either $\delta_{16}$ or $J$. Their sums are universally divisible by four, as proved next. This is a statement on every maximal singular space, including every comparison in (10).

## Residual quadratic count

Fix a remaining product with $a$ charge-sixteen factors $J$, $p=N-a$ charge-sixteen vacua, and $c$ factors $B_8$, the other charge-eight factors being vacuum. Critical weight requires

\[
2a+c=2n.
\tag{11}
\]

First impose every vacuum equation. The resulting linear subspace $K\subseteq L$ has dimension

\[
r\ge d-18p-10(M-c)=5n+N-2a.
\tag{12}
\]

On an $r$-dimensional binary space, the number of simultaneous solutions of $s$ quadratic equations is divisible by $2^{\max(0,\lceil r/2\rceil-s)}$. To see this, expand their indicators into $2^{-s}$ times quadratic phases. Every quadratic Gauss sum is zero or has magnitude $2^{r-u}$, where its polar rank is $2u\le r$, and hence is divisible by $2^{\lceil r/2\rceil}$. This argument allows degenerate quadratic forms and linear terms.

If $a\ge1$, there are initially $a$ equations $q_i=0$ and $c$ equations $q_j=1$. Their sum is zero on $L$, and $c$ is even by (11), so one $J$ equation is redundant. There remain at most $a+c-1=2n-a-1$ equations. Equations (11)--(12) and the Gauss bound give

\[
\nu_2\!\left(\sum_{x\in L}H(x)\right)
\ge\left\lceil\frac{n+N}{2}\right\rceil+1\ge2.
\tag{13}
\]

Here divisibility includes the zero sum. If $a=0$, then $c=2n\le M=3n-2N$, so $n\ge2N$. Without removing an equation, (12) gives

\[
\nu_2\!\left(\sum_{x\in L}H(x)\right)
\ge\left\lceil\frac{n+N}{2}\right\rceil\ge2,
\tag{14}
\]

because $N\ge1$ and $n\ge2N$. Thus all remaining product sums are zero modulo four on every maximal singular space.

## Completion

Let $\mathcal C([L])=\dim V(L)_n$, extended integer-linearly to the same free group. The universal congruence (3), exact annihilation (9)--(10), and residual divisibility (13)--(14) imply

\[
\mathcal C\mathsf D\equiv0\pmod4.
\tag{15}
\]

On the other hand, every nonempty summand of (10) has critical dimension divisible by four by (5), multiplied only by the integer $2^{t_R(L)}$. Therefore

\[
\mathcal C\mathsf D([L])\equiv\mathcal C([L])\pmod4.
\tag{16}
\]

Combining (15) and (16) proves $4\mid\dim V(L)_n$ for every $N>0$. The established [framed factor-three theorem](framed-route.md) supplies the factor three, proving (1).

The proof retains the full ground sum, including its core and all one-coordinate and multi-coordinate corrections. It does not require their separate vanishing on the original extension. No local Fourier eigenfunction, Boolean filtration, finite enumeration, ideal membership certificate, or assertion that a quadratic isometry lifts to a VOA automorphism enters the argument.

## Review

The author and three independent readers checked the complete final saved proof, including the exact indicator identity, state-dependent integer weights, composition and idempotence, functional annihilation, all-parameter ground reduction, both residual Gauss bounds, and the pure case at $n=1,2$. One reader also checked the extension and module inputs against the primary sources. Three further readers independently passed the complete operator argument before the final write-up. All reviews passed without a mathematical correction. The arbitrary-parameter proof is exact; it requires no finite computation or new numerical checker.
