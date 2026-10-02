# Nine-block target at charge 168

The later [mixed-block completion](mixed-block-completion.md) proves $12\mid\dim V_n$ for every actual mixed $U_8/U_{16}$ extension, with no block-count or parity restriction. The scope and intermediate gaps described below belong to this earlier argument; they are no longer gaps in mixed-family divisibility.

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read. This note derives the next exact obstruction after the [seven-block charge-120 theorem](seven-block-charge120.md). It does not prove its vanishing or a new divisor.

The later [nine-block theorem](nine-block-charge168.md) proves this obstruction zero and establishes $12\mid\dim V_7$ for the stated actual mixed presentation. The reduction below is retained as the independently checked Fourier and filtration input to that theorem.

## Actual correction

Consider an actual extension of $U_8^{\otimes3}\otimes U_{16}^{\otimes9}$, with $n=7$ and maximal singular space $L$ of dimension 96. Use $B=B_{16}$, $v=Qh=h-16B$, and $J=(1+Q)/2$ as in the [uniform boundary proof](uniform-boundary-mixed.md). Its estimates before imposing the range restriction remain valid at $\sigma=\lceil(7-9)/2\rceil=-1$.

The expansion $S_{16}\equiv J+v\pmod4$ leaves only three kinds of term: the fully active integer weight $F$, a term with one $J$ and no charge-sixteen vacuum, and a term with one charge-sixteen vacuum and no $J$. Every other term vanishes modulo four. Removing the lone $J$ by total singularity makes its coordinate free. Each surviving correction is even.

The invariant core $F$ vanishes modulo four after the actual weighted quotient comparison. On $L_0=\overline S\oplus P^*$, a free coordinate has a four-element $P_i^*$ fiber, making the one-$J$ correction divisible by four. A vacuum correction gains two residual support dimensions on $L_0$, making it divisible by four as well. Thus $S_F(L_0)\equiv\dim V(L_0)_7\equiv0\pmod4$, and exact transfer gives $S_F(L)\equiv0$.

Odd numbers of $B_8$ coordinates can also be discarded collectively from the correction. The actual conformal trace gives $3\sum cC\equiv6\dim V_7\equiv0\pmod4$, since the dimension is even. Apply the same identity on $L_0$, where the corrections vanish, and transfer the fixed invariant weight $cF$. Subtracting leaves $\sum cE_c\equiv0$, where $E_c$ denotes the sum of the correction terms with $c$ half-weight charge-eight labels. Every such term is even, so $\sum_{c\text{ odd}}E_c\equiv0\pmod4$. No parity of the individual original ground patterns is assumed.

Consequently only $c=0,2$ corrections remain. For a fixed free or vacuum coordinate $f$, order the other eight charge-sixteen positions as $1,\ldots,8$ and put

\[
K_f=L\cap\{x_f=0,\ x_i\in E_i\ (i\ne f)\},
\qquad \dim K_f\ge96-18-16=62.
\tag{1}
\]

The one-$J$ correction has $b=c+4$ factors $B$ and $8-b$ factors $v$. Its Fourier scalar is

\[
2^{-5(3-c)-c-4(c+4)+9}=2^{-22}.
\]

Multiplying each of the eight resulting $h$ or $v$ factors by two gives the common normalization $2^{-30}$. At $c=0,2$ the sign from the transformed $v$ factors is positive.

The vacuum correction has $b=c+2$ factors $B$ and $8-b$ factors $v$. Remove the factor $v$ at the least index outside the $B$ set, replacing it by $-1$ modulo four while retaining its $E$ condition. Normalize each $B$ by 32, each remaining $v$ by two, each $B_8$ by two, and each charge-eight vacuum indicator by 32. The total exponent is

\[
5(c+2)+(8-(c+2)-1)+c+5(3-c)=30.
\tag{2}
\]

Thus the remaining residue is a sum over $f$ of $2^{-30}$ times a difference of two functions in the integral Boolean filtration. If $\dim K_f\ge63$, its contribution is already divisible by four. At dimension 62, only the degree-62 even leading symbol matters, equivalently weight 31 in divided-power notation. This is the same rigorous symbol construction used in the [six-form certificate](seven-block-charge120-certificate.md).

## Leading polynomial

Let $q_1,\ldots,q_8$ be the pulled-back residual polar forms of the eight active charge-sixteen coordinates, and $p_1,p_2,p_3$ the charge-eight polar forms. They satisfy

\[
\operatorname{rank}q_i\le14,\qquad
\operatorname{rank}p_j\le10,\qquad
\sum_{i=1}^8q_i=\sum_{j=1}^3p_j.
\tag{3}
\]

Set

\[
H_i=\gamma_1(q_i)+\gamma_2(q_i),\quad
W_i=\gamma_5(q_i)+\gamma_6(q_i),\quad V_i=H_i+W_i,
\]

\[
A_j=\sum_{r=1}^5\gamma_r(p_j),\qquad
C_j=\sum_{r=0}^4\gamma_r(p_j),\qquad
D_j=\gamma_5(p_j).
\tag{4}
\]

These are respectively the leading symbols of $2h,32B,2v$ and of $2B_8,H_8,32\delta_8$. In particular $C_j$ follows by cancellation of the degree-ten term in $H_8=32\delta_8-Q_8$.

Write $m(I)$ for the least index outside a subset $I\subset\{1,\ldots,8\}$. The exact weight-31 obstruction for the selected $f$ is

\[
\begin{aligned}
\mathcal O={}&\Bigg[
\sum_{|I|=4}\prod_{i\in I}H_i\prod_{i\notin I}V_i
+\sum_{|I|=6}\prod_{i\in I}H_i\prod_{i\notin I}V_i
\sum_{j<k}C_jC_k\\
&+D_1D_2D_3\sum_{|I|=2}\prod_{i\in I}W_i
\prod_{i\notin I\cup\{m(I)\}}V_i\\
&+\sum_{|I|=4}\prod_{i\in I}W_i
\prod_{i\notin I\cup\{m(I)\}}V_i
\sum_{\{j,k,\ell\}=\{1,2,3\},\ j<k}A_jA_kD_\ell
\Bigg]_{31}.
\end{aligned}
\tag{5}
\]

Proving that (5) vanishes after every actual pullback satisfying (3) would close this mixed presentation. No such vanishing is established here. A sufficient purely algebraic target is its membership in the divided-power ideal expressing (3) and the local rank bounds. Merely replacing the three $p_j$ by their sum would discard predicates still present in (5).

## Compact form

Formula (5) has a small description despite the larger number of forms. Put $x_i=\gamma_1(q_i)$, $y_i=\gamma_2(q_i)$, $z_i=\gamma_4(q_i)$. The divided-power multiplication rule gives

\[
H_i=x_i+y_i,\qquad W_i=z_iH_i,\qquad V_i=(1+z_i)H_i.
\]

Define $E_a=e_a(z_1,\ldots,z_8)$, and

\[
X=\sum_i x_i\prod_{k\ne i}y_k,\qquad Y=\prod_i y_i,
\]

\[
P_b=\sum_{|I|=b}\prod_{i\in I}z_i\prod_{k\ne m(I)}x_k,
\qquad
Q_b=\sum_{|I|=b}\prod_{i\in I}z_i
\sum_{k\ne m(I)}y_k\prod_{r\notin\{m(I),k\}}x_r.
\]

For the three charge-eight forms put

\[
\begin{aligned}
S_8&=\sum_{j<k}\gamma_4(p_j)\gamma_4(p_k),\\
S_7&=\sum_{j<k}\bigl(\gamma_3(p_j)\gamma_4(p_k)+\gamma_4(p_j)\gamma_3(p_k)\bigr),\\
R_7&=\sum_{j<k}\gamma_1(p_j)\gamma_1(p_k)\gamma_5(p_\ell),\\
R_8&=\sum_{j<k}\bigl(\gamma_2(p_j)\gamma_1(p_k)+\gamma_1(p_j)\gamma_2(p_k)\bigr)\gamma_5(p_\ell),\\
D&=\gamma_5(p_1)\gamma_5(p_2)\gamma_5(p_3),
\end{aligned}
\]

where $\ell$ is the remaining index in the definitions of $R_7,R_8$. Then

\[
\boxed{\mathcal O=X(E_4+E_2S_8)+YE_2S_7+DQ_2+R_7Q_4+R_8P_4.}
\tag{6}
\]

Indeed every term in the first two lines of (5) has maximum weight 32, so weight 31 uses exactly one degree decrement. Every term in its last two lines has minimum weight 30, so it uses exactly one increment. The identity $V_i=(1+z_i)H_i$ makes the surviving high terms explicit. The six summands of (6) contain respectively 560, 672, 168, 196, 1,470, and 420 monomials, totaling 3,486 before imposing (3).

## Omission independence

The least-index convention in (5) is dispensable after imposing (3). This removes a superficial asymmetry from the remaining algebraic target; it does not prove that target zero.

For the three charge-eight forms write $a_j=\gamma_1(p_j)$, $b_j=\gamma_2(p_j)$, and $d_j=\gamma_4(p_j)$. Their rank bound gives

\[
a_j^2=b_j^2=d_j^2=0,\qquad b_jd_j=\gamma_6(p_j)=0.
\]

The charge-sixteen rank bound likewise gives the square-zero local algebra generated by $x_i,y_i,z_i$, with no divided powers of index at least eight. Put

\[
\alpha_q=\sum_i x_i,\quad
\beta_q=\sum_i y_i+\sum_{i<k}x_ix_k,
\qquad
\alpha_p=\sum_j a_j,\quad
\beta_p=\sum_j b_j+\sum_{j<k}a_ja_k.
\]

Equation (3) implies $G_1=\alpha_q+\alpha_p=0$ and $G_2=\beta_q+\beta_p=0$. For distinct possible omissions $m,n$, define

\[
P_m=\prod_{i\ne m}x_i,\quad
Q_m=\sum_{k\ne m}y_k\prod_{i\notin\{m,k\}}x_i,
\quad Z_{mn}=\prod_{i\notin\{m,n\}}x_i,
\quad R_{mn}=\sum_{k\notin\{m,n\}}y_k\prod_{i\notin\{m,n,k\}}x_i.
\]

Direct square-zero multiplication gives

\[
P_m+P_n=\alpha_q Z_{mn},\qquad
Q_m+Q_n=\beta_q Z_{mn}+\prod_i x_i+\alpha_qR_{mn}.
\tag{7}
\]

Let $A=a_1a_2a_3$ and $C=d_1+d_2+d_3$. The coefficients in (6) satisfy

\[
D=A d_1d_2d_3,\qquad R_7=AC,\qquad
R_8=C\sum_j b_j\prod_{k\ne j}a_k.
\]

Here the last equality uses $b_jd_j=0$. It follows that

\[
D\alpha_p=D\beta_p=R_7\alpha_p=0,
\qquad R_8\alpha_p=R_7\beta_p.
\tag{8}
\]

Also $A\prod_i x_i=0$ modulo $G_1$: replace $a_3$ by $\sum_i x_i+a_1+a_2$ and every term repeats a square-zero factor. Combining (7) and (8) proves

\[
D(Q_m+Q_n)=0,
\qquad
R_7(Q_m+Q_n)+R_8(P_m+P_n)=0
\pmod{(G_1,G_2)}.
\tag{9}
\]

Multiplication by $\prod_{i\in I}z_i$ proves that every omission in $DQ_2$ and every coupled omission in $R_7Q_4+R_8P_4$ can be changed independently among the indices outside $I$. Consequently (6) defines a symmetric class under permutation of the eight charge-sixteen forms. This statement uses the local rank bounds and the first two total divided-power relations only.

## Check and boundary

The [companion check](nine_block_charge168_target_check.py) reconstructs (5) and (6) independently using pruned products, checks their exact equality, and checks the 14 critical ground patterns and all normalization exponents. It also checks (7)--(9), with explicit ideal certificates for all 28 pairs of omissions. It does not enumerate a space of size $8^8$, solve an ideal-membership problem, or sample extension spaces. Run

```sh
uv run research/lin-pei-divisibility/work/nine_block_charge168_target_check.py
```

The six-form identity used at charge 120 is not asserted to imply (6). In addition, the other first open charge-168 presentation, $(M,N)=(1,10)$, has an odd-dimensional minimal support and requires extra odd-degree data; it is not covered by this even leading-symbol target. Two independent readers checked the full actual Fourier and filtration reduction through (6). An independent reader checked the added omission-independence proof and all 28 explicit certificates. All three companion checks pass.
