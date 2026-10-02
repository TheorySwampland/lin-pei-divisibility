# Odd next-boundary mixed theorem

The later [mixed-block completion](mixed-block-completion.md) proves $12\mid\dim V_n$ for every actual mixed $U_8/U_{16}$ extension, with no block-count or parity restriction. The scope and intermediate gaps described below belong to this earlier argument; they are no longer gaps in mixed-family divisibility.

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read. This note extends the [nine-block theorem](nine-block-charge168.md) to the next entire odd boundary.

For odd $n$, every actual holomorphic mixed extension with $N=n+2$ satisfies

\[
\boxed{12\mid\dim V_n.}
\tag{1}
\]

Together with the [uniform boundary theorem](uniform-boundary-mixed.md), this proves the same divisor for every odd-$n$ mixed presentation with $1\le N\le n+2$. The pure case $N=0$ is covered by the separate [pure-block theorem](quadratic-ground-count.md). No stronger twelve-divisibility assertion is made here for even $n$ on the new boundary.

Feasibility gives $M=3n-2N=n-4$. The case $M=1$, $n=5$ is the independently reviewed [seven-block theorem](seven-block-charge120.md). For the rest write

\[
m=M\ge3\text{ odd},\quad n=m+4,\quad N=m+6,\quad s=N-1=m+5.
\]

## Actual correction

The maximal singular space has dimension $5m+9(m+6)=14m+54$. A ground pattern with $p$ charge-sixteen vacua and $c$ half-weight charge-eight labels has

\[
a=m+2+p-c,\qquad b=4+c-2p,
\tag{2}
\]

where $a$ counts the weight-one charge-sixteen labels and $b$ counts the half-weight charge-sixteen labels. In particular $a\ge2+p$.

The estimates proved before the range restriction in the uniform boundary note apply with $\sigma=\lceil(n-N)/2\rceil=-1$. A term with $k\ge1$ factors $J$ has valuation at least $p+k$, while a weighted vacuum term with $p\ge1$ has valuation at least $p$. Thus, aside from the fully active invariant core, only $(p,k)=(0,1)$ and $(1,0)$ remain modulo four, and each surviving correction is even.

The actual weighted quotient comparison eliminates the core exactly as at charge 168. On $L_0=\overline S\oplus P^*$, a free charge-sixteen coordinate supplies a four-element $P_i^*$ fiber, while the one-vacuum support gains two dimensions. Therefore both kinds of correction vanish modulo four on $L_0$. The known local-transverse divisor and exact transfer of the invariant core prove that its sum on $L$ also vanishes modulo four.

The weighted charge-eight conformal trace gives $3\sum cC\equiv2m\dim V_n\equiv0\pmod4$, using the established evenness of the dimension. Apply the same trace on $L_0$ and transfer the fixed invariant weight $cF_{\mathrm{core}}$. Subtraction gives $\sum cE_c\equiv0\pmod4$ for the remaining corrections. Since each $E_c$ is even, the odd-$c$ corrections vanish collectively. Only even $c$, $0\le c\le m-1$, remain. This step uses no individual parity assumption on the original ground patterns.

For each fixed free or vacuum position $f$, impose $x_f=0$ and $x_i\in E_i$ at the other $s$ charge-sixteen positions. The common subspace satisfies

\[
\dim K_f\ge14m+54-18-2s=12m+26.
\tag{3}
\]

The one-$J$ correction has $b=c+4$ factors $B$. After its free coordinate is Fourier transformed, its scalar is

\[
2^{-5(m-c)-c-4(c+4)+9}=2^{-(5m+7)}.
\]

Multiplying the $s$ resulting $h$ or $v$ factors by two gives normalization $2^{-(6m+12)}$. The sign from the transformed $v$ factors is positive because $m+1-c$ is even. The one-vacuum correction has $b=c+2$ factors $B$. Drop one remaining $v$ modulo four while retaining its $E$ condition. Its normalization exponent is also

\[
5(c+2)+(s-(c+2)-1)+c+5(m-c)=6m+12.
\tag{4}
\]

The normalized functions lie in the integral Boolean filtration. If $\dim K_f\ge12m+27$, their combined correction is already divisible by four. At equality in (3), the only obstruction is the even leading symbol of weight $6m+13$. The leading-symbol construction and its pullback naturality are those proved in the [seven-block certificate](seven-block-charge120-certificate.md).

## General leading symbol

Let $q_1,\ldots,q_s$ be the residual charge-sixteen polar forms and $p_1,\ldots,p_m$ the charge-eight polar forms on $K_f$. They satisfy

\[
\operatorname{rank}q_i\le14,\quad\operatorname{rank}p_j\le10,
\qquad\sum_iq_i=\sum_jp_j.
\tag{5}
\]

Write $x_i=\gamma_1(q_i)$, $y_i=\gamma_2(q_i)$, $z_i=\gamma_4(q_i)$ and $a_j=\gamma_1(p_j)$, $b_j=\gamma_2(p_j)$, $d_j=\gamma_4(p_j)$. All generators square to zero and $b_jd_j=0$. The local series terminate at indices seven and five, respectively.

Put

\[
X=\sum_i x_i\prod_{k\ne i}y_k,\quad Y=\prod_i y_i,\quad
A=\prod_j a_j,\quad\widetilde B=\sum_jb_j\prod_{k\ne j}a_k,
\quad T=\sum_j a_jb_j,\quad C=\sum_jd_j.
\]

For an omitted index $r$, let

\[
P_r=\prod_{i\ne r}x_i,\qquad
Q_r=\sum_{k\ne r}y_k\prod_{i\notin\{r,k\}}x_i,
\qquad R_r=AQ_r+\widetilde BP_r.
\]

Put $\alpha_q=\sum_i x_i$, $\beta_q=\sum_i y_i+e_2(x)$, $\alpha_p=\sum_j a_j$, and $\beta_p=\sum_j b_j+e_2(a)$. The first two total divided-power relations are $G_1=\alpha_q+\alpha_p=0$ and $G_2=\beta_q+\beta_p=0$. The class of $R_r$ is independent of $r$ modulo these relations. Indeed the target note's elementary omission identities give

\[
R_r+R_t=AG_2Z_{rt}
+G_1\left(AQ_{rt}+\widetilde BZ_{rt}+A'\prod_i x_i\right),
\tag{6}
\]

where $Z_{rt}=\prod_{i\notin\{r,t\}}x_i$, $Q_{rt}=\sum_{k\notin\{r,t\}}y_k\prod_{i\notin\{r,t,k\}}x_i$, and $A'$ is the product of all but one of the $a_j$. Here $A\alpha_p=0$, $\widetilde B\alpha_p=A\beta_p$, and $A\prod_i x_i=G_1A'\prod_i x_i$. Hence one common formal omission may be used even when it lies in a selected $B$ set. Write $P,Q,R$ for this choice.

Set $E_r=e_r(z_1,\ldots,z_s)$ and $D_r=e_r(d_1,\ldots,d_m)$. Every surviving high term has maximum weight $6m+14$, and every surviving low term has minimum weight $6m+12$. Thus only one decrement or increment can occur at the required weight. Using $H_i=x_i+y_i$, $W_i=z_iH_i$, $V_i=(1+z_i)H_i$, the exact symbol is

\[
\begin{aligned}
\mathcal O={}&X\sum_{c\text{ even}}E_{m+1-c}D_c
+YT\sum_{\substack{c\text{ even}\\c\ge2}}E_{m+1-c}D_{c-1}
+R\sum_{c\text{ even}}E_{c+2}D_{m-c},
\end{aligned}
\tag{7}
\]

where $0\le c\le m-1$ throughout. In the second term, $T d_j=0$ in its $j$th summand allows the elementary polynomial to include all $d$ variables. The analogous fact $b_jd_j=0$ gives the coefficient $\widetilde B D_{m-c}$ in the low term, including the zero term $\widetilde B D_m$ at $c=0$.

Define $F_r$ as the coefficient of $t^r$ in

\[
\left(\sum_{k\text{ even}}E_kt^k\right)
\left(\sum_{j\text{ even}}D_jt^j\right).
\]

Since $m$ is odd, $D_{2j+1}=CD_{2j}$. Since $TD_m=0$, extending the second sum in (7) by its harmless last term gives

\[
\mathcal O=F_{m+1}(X+CR)+YTCF_{m-1}.
\tag{8}
\]

## Low quotient reduction

Define

\[
\mathcal L(t)=\prod_i(1+x_it)(1+y_it^2)
\prod_j(1+a_jt)(1+b_jt^2)=\sum_k\ell_kt^k.
\]

The total relation (5) and inversion of the square-zero factors give

\[
\prod_i(1+z_it)\prod_j(1+d_jt)
=\sum_k\ell_{4k}t^k.
\]

Here $\ell_1=G_1$ and $\ell_2=G_2+\alpha_q\alpha_p=G_2+G_1\alpha_p$, so the two pairs generate the same ideal. Thus $\ell_1=\ell_2=0$, and the divided-power multiplication rule kills every $\ell_k$ with $4\nmid k$. Taking the even part of the displayed identity gives

\[
F_r=\ell_{4r}+C\ell_4\ell_{4(r-2)}\qquad(r\text{ even}).
\]

Indeed the two elementary series factor into their even parts times $1+E_1t$ and $1+Ct$, and $E_1+C=\ell_4$. Their even product factor is $1+C\ell_4t^2$, which is its own inverse. Since $m$ is odd, $\ell_4\ell_{4m-4}=\ell_{4m}$. Substituting in (8) yields

\[
\mathcal O=X\ell_{4m+4}+CH,
\qquad H=R\ell_{4m+4}+X\ell_{4m}+YT\ell_{4m-4}.
\tag{9}
\]

Eliminate $a_m,b_m$ using $G_1=G_2=0$. With

\[
u=(x_1,\ldots,x_s,a_1,\ldots,a_{m-1}),\qquad
v'=(y_1,\ldots,y_s,b_1,\ldots,b_{m-1}),
\]

the exact substitutions are $a_m=\sum u_i$ and $b_m=\sum v'_i+e_2(u)$. No new square relation is introduced. The resulting low algebra has $2m+4$ generators of weight one and $2m+4$ of weight two, with maximum weight $6m+12$. Therefore $X\ell_{4m+4}$, of weight $6m+13$, vanishes.

It remains to kill $CH$. By symmetry in the $p$ blocks and $b_jd_j=0$, it suffices to set $b_1=0$. Let $v$ be $v'$ with $b_1$ removed. There are $2m+4$ generators $u$ and $2m+3$ generators $v$, with maximum weight $6m+10$. Since $H$ has weight $6m+9$, its only possible monomials are

\[
M_i=\left(\prod_{k\ne i}u_k\right)\left(\prod_rv_r\right),
\qquad 1\le i\le2m+4.
\tag{10}
\]

Write $e_r=e_r(u)$, $f_t=e_t(v)$. The factorization used in the nine-block theorem now gives, in every required degree,

\[
\ell_{4k}=\sum_{r+2t=4k\atop r\text{ even}}e_rf_t.
\tag{11}
\]

For completeness, the full low series factors as

\[
\left(\sum_{r\ge0}e_{4r}t^{4r}\right)
\left(\sum_{j\ge0}f_{2j}t^{4j}\right)
(1+e_2f_1t^4).
\]

The first two factors give $r\equiv0\pmod4$, $t$ even in (11), and the last factor gives $r\equiv2\pmod4$, $t$ odd. The elementary multiplication coefficients in both cases are one.

## Uniform coefficient cancellation

Fix the omitted charge-sixteen index $r$. Put $A_0=\prod_{j<m}a_j$. After the exact substitutions,

\[
AQ=A_0\sum_{k\ne r}y_k(P_k+P_r),
\]

\[
\widetilde BP=
\sum_{j=2}^{m-1}b_j\left(\prod_{k<m,\ k\ne j}a_k\right)\prod_i x_i
+A_0P_r\sum_i y_i.
\tag{12}
\]

The possible $A_0P_re_2(u)$ term is zero, because only one $u$ generator is missing. Thus $R$ has bidegree $(2m+3,1)$ in $(u,v)$, and only $f_{2m+2}$ in $\ell_{4m+4}$ contributes. The first part of (12) and $s-1=m+4$ odd give every monomial missing an $x_i$ once. The remaining terms give the monomials missing $a_j$, $2\le j\le m-1$; the final sum has $s=m+5$ even terms and cancels.

Each monomial of $X$ has bidegree $(1,m+4)$. Only $e_{2m+2}f_{m-1}$ in $\ell_{4m}$ contributes. For a missing $x_i$, exactly $s-1$ summands contribute; for a missing $a_j$, exactly $s$ contribute. Hence this gives just the monomials missing an $x_i$.

Finally the exact substitution gives

\[
YT=Y\sum_{j=2}^{m-1}b_j(e_1+a_j)+Ye_3.
\tag{13}
\]

For each term in the sum, only $e_{2m+2}f_{m-3}$ contributes. Among the $2m+3$ degree-one generators in $e_1+a_j$, the missing-$a_j$ coefficient is odd and every other missing-generator coefficient is even. Thus this produces precisely the monomials missing $a_j$ for $2\le j\le m-1$. The last term in (13) could only use $e_{2m}f_{m-2}$, but

\[
e_3e_{2m}=\binom{2m+3}{3}e_{2m+3}=0
\]

because $m$ odd implies $2m+3\equiv1\pmod4$. The three contributions are therefore

| Contribution | Missing $x_i$ | Missing $a_1$ | Missing $a_j$, $2\le j<m$ |
| --- | --- | --- | --- |
| $R\ell_{4m+4}$ | $1$ | $0$ | $1$ |
| $X\ell_{4m}$ | $1$ | $0$ | $0$ |
| $YT\ell_{4m-4}$ | $0$ | $0$ | $1$ |

They cancel for every odd $m\ge3$. Thus $H=0$ modulo $G_1,G_2,b_1$, and symmetry proves $CH=0$. Equation (9) proves the universal leading-symbol identity.

## Actual conclusion and check

For every $f$, the combined one-$J$ and one-vacuum correction is divisible by four, including the minimal support dimension in (3). The actual core and weighted conformal trace reduction then gives $4\mid\dim V_n$. The established framed divisor supplies the factor three, proving (1).

Together with the preceding pure and uniform results and the [unrestricted even-parameter result](transverse-plane.md), this covers the full Lin–Pei target at every charge for $N\le9$ and for $N=11$. For the latter, feasibility $3n\ge22$ forces every odd $n$ to be at least nine, so $11\le n+2$. For $N=10$, every feasible odd $n\ge9$ is now covered, leaving only $(n,M,N)=(7,1,10)$. The general remaining odd range begins at $N\ge n+3$.

The [companion check](odd_next_boundary_mixed_check.py) checks the general pattern and normalization formulas and independently replays the coefficient supports for several odd values of $m$, using sparse substitution and complementary monomials rather than enumerating the full algebra. The universal statement rests on the coefficient proof (10)--(13), not on the bounded checks. Run

```sh
uv run research/lin-pei-divisibility/work/odd_next_boundary_mixed_check.py
```

Three independent readers checked the complete general actual bridge and universal proof, and a further algebra reader independently derived (6)--(13). All three companion checks pass. The review clarified the first two divided-power relations and the separate pure-case citation; no mathematical correction was required.
