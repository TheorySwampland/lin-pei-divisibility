# Nine-block theorem at charge 168

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read. This note completes the exact obstruction isolated in the independently reviewed [nine-block target](nine-block-charge168-target.md).

For every actual holomorphic extension of $U_8^{\otimes3}\otimes U_{16}^{\otimes9}$,

\[
\boxed{12\mid\dim V_7.}
\tag{1}
\]

The argument is a universal identity in the divided-power rank quotient. It uses the actual Fourier and filtration reduction from the target note, including its weighted quotient comparison. It does not assert the corresponding result for the other charge-168 presentation $U_8\otimes U_{16}^{\otimes10}$.

## Rank quotient

Use the target note's variables $x_i=\gamma_1(q_i)$, $y_i=\gamma_2(q_i)$, $z_i=\gamma_4(q_i)$ for $1\le i\le8$, and write $a_j=\gamma_1(p_j)$, $b_j=\gamma_2(p_j)$, $d_j=\gamma_4(p_j)$ for $1\le j\le3$. All these generators square to zero. The local rank bounds give

\[
\gamma_r(q_i)=0\quad(r\ge8),\qquad
b_jd_j=\gamma_6(p_j)=0.
\]

The latter also kills $a_jb_jd_j=\gamma_7(p_j)$, so the displayed generators give the complete local divided-power series through the required degrees. The total polar relation means

\[
\prod_i(1+x_it)(1+y_it^2)(1+z_it^4)
\prod_j(1+a_jt)(1+b_jt^2)(1+d_jt^4)=1.
\tag{2}
\]

All identities below are over $\mathbb F_2$ in this quotient. The proof uses only coefficients of (2) of degree at most sixteen, together with the local relations.

Put

\[
A=a_1a_2a_3,\quad C=d_1+d_2+d_3,\quad
S=\sum_{j<k}d_jd_k,\quad Z=d_1d_2d_3,
\]

\[
T=\sum_j a_jb_j,\qquad
\widetilde B=\sum_j b_j\prod_{k\ne j}a_k.
\]

Then the target note's coefficients are $D=AZ$, $R_7=AC$, $R_8=C\widetilde B$, $S_8=S$, and $S_7=CT$. The last two nontrivial equalities use $b_jd_j=0$.

Fix one index $m$, and use the target note's $P_m,Q_m$, denoting them by $P,Q$. Its omission identities remain valid after multiplication by any $z_I=\prod_{i\in I}z_i$, even when the new omitted index lies in $I$. Thus every omission in the compact target may be replaced algebraically by the same $m$. With $E_r=e_r(z_1,\ldots,z_8)$, the obstruction becomes

\[
\mathcal O=E_4U+E_2V,
\qquad
U=X+C(AQ+\widetilde BP),\qquad
V=XS+YCT+AZQ.
\tag{3}
\]

This replacement is a polynomial identity in the quotient; it does not require interpreting the new omission as an original Fourier summand.

## Removal of the degree-four generator

Define the low series and its coefficients by

\[
\mathcal L(t)=\prod_i(1+x_it)(1+y_it^2)
\prod_j(1+a_jt)(1+b_jt^2)
=\sum_k\ell_kt^k.
\]

Its coefficients obey the divided-power multiplication rule, in particular $\ell_{12}=\ell_4\ell_8$. This follows either by the divided-power addition formula or by multiplying the square-zero factors and applying the binomial coefficient rule. Every factor in (2) is its own inverse. Consequently

\[
E_2=S+C\ell_4+\ell_8,
\qquad
E_4=Z\ell_4+S\ell_8+C\ell_{12}+\ell_{16}.
\]

Substitute these into (3). The relations $CS=Z$, $C^2=S^2=CZ=SZ=0$, and $TZ=\widetilde BZ=0$ give

\[
\mathcal O=X\ell_{16}+CH,
\qquad
H=(AQ+\widetilde BP)\ell_{16}+X\ell_{12}+YT\ell_8.
\tag{4}
\]

Thus no $z_i$ remains.

## Exact low quotient

The degree-one and degree-two coefficients of (2) are $\ell_1=\ell_2=0$. These eliminate $a_3,b_3$ exactly. Put

\[
u=(x_1,\ldots,x_8,a_1,a_2),\qquad
v'=(y_1,\ldots,y_8,b_1,b_2).
\]

Then

\[
a_3=\sum u_i,\qquad
b_3=\sum v'_i+e_2(u).
\tag{5}
\]

Indeed the quadratic elementary term in the eleven original degree-one generators reduces to $e_2(u)$, because $a_3\sum u_i=(\sum u_i)^2=0$. Every positive-degree element of a square-zero algebra over $\mathbb F_2$ has square zero. Hence substitution in (5) introduces no extra square relation: before imposing the $b_jd_j$ relations, the low quotient is exactly the square-zero algebra on the ten degree-one generators $u$ and the ten degree-two generators $v'$.

Its maximum weight is $10+2\cdot10=30$. Since $X\ell_{16}$ has weight $15+16=31$, it vanishes. To prove $CH=0$, it remains to prove $H=0$ modulo $b_j=0$ for each $j$, because $d_jb_j=0$. The expression $H$ is symmetric in the three $p$ blocks, so it is enough to set $b_1=0$.

Now replace $v'$ by

\[
v=(y_1,\ldots,y_8,b_2).
\]

The low quotient has ten degree-one and nine degree-two generators, with maximum weight 28. Its weight-27 part has exactly the ten monomials

\[
M_i=\left(\prod_{k\ne i}u_k\right)\left(\prod_{r=1}^9v_r\right),
\qquad 1\le i\le10.
\tag{6}
\]

No relation has been added beyond $\ell_1=\ell_2=b_1=0$ in obtaining this description.

## Coefficient cancellation

Write $e_r=e_r(u)$ and $f_s=e_s(v)$. After (5) and $b_1=0$, direct factorization gives

\[
\mathcal L(t)
=(1+e_4t^4+e_8t^8)
(1+f_2t^4+f_4t^8+f_6t^{12}+f_8t^{16})
(1+e_2f_1t^4).
\tag{7}
\]

To see this, multiply $\prod(1+u_it)$ by $1+e_1t$, which removes its odd elementary coefficients. Similarly separate $\prod(1+v_it^2)$ into its even part and $1+f_1t^2$. The three remaining factors satisfy

\[
(1+e_2t^2)(1+f_1t^2)(1+(e_2+f_1)t^2)
=1+e_2f_1t^4.
\]

Extracting (7) gives

\[
\begin{aligned}
\ell_8&=e_8+e_4f_2+f_4+e_6f_1+e_2f_3,\\
\ell_{12}&=e_8f_2+e_4f_4+f_6+e_{10}f_1+e_6f_3+e_2f_5,\\
\ell_{16}&=e_8f_4+e_4f_6+f_8+e_{10}f_3+e_6f_5+e_2f_7.
\end{aligned}
\tag{8}
\]

Choose $m=8$. Set $R=AQ+\widetilde BP$. Each monomial of $R$ has degree nine in $u$ and one in $v$. More explicitly, with $P_k=\prod_{i\ne k}x_i$,

\[
AQ=a_1a_2\sum_{k\ne m}y_k(P_k+P_m),
\qquad
\widetilde BP=b_2a_1\prod_i x_i+a_1a_2P_m\sum_i y_i.
\tag{9}
\]

The possible additional term $a_1a_2e_2(x)P_m$ is zero because only one $x$ generator is missing from $P_m$.

Consequently only $f_8$ in $\ell_{16}$ contributes to $R\ell_{16}$. Formula (9) gives coefficient one for every $M_i$ missing an $x$ generator and for the monomial missing $a_2$. The last sum in (9) has eight terms and contributes zero.

Each monomial of $X$ has degrees $(1,7)$ in $(u,v)$, so only $e_8f_2$ in $\ell_{12}$ contributes to $X\ell_{12}$. For a missing $x_i$, seven of the eight summands of $X$ contribute; for a missing $a_j$, all eight contribute. Thus the result is precisely the sum of the eight monomials missing an $x$ generator.

Finally,

\[
YT=Yb_2\left(\sum_i x_i+a_1\right)+Ye_3.
\]

For the first term, only $e_8$ in $\ell_8$ contributes. Its coefficient is one for the monomial missing $a_2$ and zero for each other $M_i$. For the second term, only $e_6f_1$ contributes, but $e_3e_6=\binom93e_9=0$ over $\mathbb F_2$. Therefore the three contributions to $H$ are

| Contribution | Missing an $x_i$ | Missing $a_1$ | Missing $a_2$ |
| --- | --- | --- | --- |
| $R\ell_{16}$ | $1$ for each $i$ | $0$ | $1$ |
| $X\ell_{12}$ | $1$ for each $i$ | $0$ | $0$ |
| $YT\ell_8$ | $0$ for each $i$ | $0$ | $1$ |

They cancel exactly. Hence $H=0$ in the quotient by $\ell_1,\ell_2,b_1$, and symmetry gives $CH=0$. Equation (4) proves $\mathcal O=0$.

## Actual conclusion and check

The target note proves that vanishing of this weight-31 obstruction makes each combined one-$J$ and vacuum correction at a fixed $f$ divisible by four, including the minimal support dimension 62. The larger support dimensions already have that divisor. Its weighted quotient comparison and conformal trace reduction therefore give $4\mid\dim V_7$. The established framed divisor supplies $3\mid\dim V_7$, proving (1).

The [exact replay](nine_block_charge168_check.py) reconstructs the low series directly from its original 22 factors after (5), independently compares it with (8), and computes all three final products. They contain respectively nine, eight, and one monomials, with exact zero sum. It also checks both quotient degree bounds. Run

```sh
uv run research/lin-pei-divisibility/work/nine_block_charge168_target_check.py
uv run research/lin-pei-divisibility/work/nine_block_charge168_check.py
```

The actual Fourier and filtration bridge has two independent audits in the target note. Two independent readers checked the complete new vanishing proof and its actual linkage, and a separate coefficient reader derived the three supports combinatorially. All three exact replay checks pass.
