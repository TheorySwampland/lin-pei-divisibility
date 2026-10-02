# Odd third-boundary reduction

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read. This note treats the next range after the [odd next-boundary theorem](odd-next-boundary-mixed.md): odd $n$ with $N=n+3$. It removes both even polar obstructions uniformly and leaves one precise odd coefficient on each minimal support. The remaining odd coefficient is not proved zero.

Write

\[
m=M=n-6\ge1\text{ odd},\qquad N=m+9,\qquad s=N-1=m+8,
\]

\[
d=6m+23,\qquad r_*=12m+47=2d+1.
\]

For an actual extension of $U_8^{\otimes m}\otimes U_{16}^{\otimes(m+9)}$, the critical dimension modulo four reduces to corrections on linear spaces $K_f$ with $\dim K_f\ge r_*$. Every correction with larger support is divisible by four. On minimal support, only the degree-$r_*$ odd integral symbol remains. In particular,

\[
\boxed{
L\cap\left(A_{16,f}\oplus\bigoplus_{i\ne f}P_i\right)\ne0
\text{ for every }f
\quad\Longrightarrow\quad12\mid\dim V_n.}
\tag{1}
\]

A nonzero intersection $L\cap\bigoplus_iP_i$ suffices for (1). These intersection conditions are not asserted for every extension. The case $m=1$ recovers the support restriction and odd residue in the [ten-block reduction](ten-block-charge168-reduction.md) and its [odd-symbol refinement](ten-block-charge168-odd-symbol.md).

## Actual correction

The maximal singular space has dimension $14m+81$. A ground pattern with $p$ charge-sixteen vacua and $c$ half-weight charge-eight labels has

\[
a=m+3+p-c,\qquad b=6+c-2p.
\tag{2}
\]

In particular $a\ge p+3$, so a weight-one factor is always available when needed. The preceding Fourier estimates apply with $\sigma=\lceil(n-N)/2\rceil=-1$. Terms with $k\ge1$ factors $J$ have valuation at least $p+k$; weighted vacuum terms with $p\ge1$ have valuation at least $p$. Apart from the invariant fully active core, only $(p,k)=(0,1)$ and $(1,0)$ survive modulo four, and every surviving correction is even.

The comparison space $L_0=\overline S\oplus P^*$ removes the core. A free coordinate has a four-element $P_i^*$ fiber, while a vacuum support gains two dimensions, making both corrections zero modulo four on $L_0$. The local-transverse divisor and exact transfer give zero for the invariant core on $L$. Applying the charge-eight conformal trace on both spaces, and transferring the invariant weight $cF_{\rm core}$, then removes the odd-$c$ corrections collectively. Thus only even $c$, $0\le c\le m-1$, remain. The argument is the same actual comparison and weighted trace used in the odd next-boundary theorem; it assumes no parity of individual original ground counts.

For each free or vacuum coordinate $f$, let

\[
K_f=L\cap\{x_f=0,\ x_i\in E_i\ (i\ne f)\}.
\]

Then

\[
\dim K_f\ge14m+81-18-2s=r_*.
\tag{3}
\]

For the one-$J$ correction, Fourier transformation supplies the scalar

\[
2^{-5(m-c)-c-4(c+6)+9}=2^{-(5m+15)}.
\]

Normalizing the $s$ remaining $h$ or $v$ factors multiplies the denominator by $2^s$, giving $2^d$. There are $m+2-c$ transformed $v$ factors, an odd number, so the sign is negative. The one-vacuum correction also has a negative sign after one $v$ is removed modulo four. Its normalization exponent is

\[
5(c+4)+(s-(c+4)-1)+c+5(m-c)=6m+23=d.
\tag{4}
\]

The following formulas retain the complete numerator needed later. Write $H_{8,j}=32\delta_{8,j}-Q_{8,j}$ and let $o(I)$ be the least charge-sixteen index outside $I$. For fixed $f$, all charge-sixteen indices in the following sums range over its other $s$ coordinates. Put

\[
\begin{aligned}
A_T(c)&=
\sum_{|J|=c}\prod_{j\in J}H_{8,j}
\sum_{|I|=c+6}\prod_{i\in I}(2h_i)\prod_{i\notin I}(2v_i),\\
A_W(c)&=
\sum_{|J|=c}\prod_{j\in J}(2B_{8,j})\prod_{j\notin J}(32\delta_{8,j})
\sum_{|I|=c+4}\prod_{i\in I}(32B_i)
\prod_{i\notin I\cup\{o(I)\}}(2v_i),\\
A_f&=\sum_{\substack{0\le c\le m-1\\c\text{ even}}}\bigl(A_T(c)+A_W(c)\bigr).
\end{aligned}
\tag{5}
\]

Every numerator belongs to the integral Boolean filtration $\mathcal F$. The complete actual reduction is

\[
\boxed{\dim V_n\equiv-2^{-d}\sum_f\sum_{x\in K_f}A_f(x)\pmod4.}
\tag{6}
\]

All quotients in (6) are integers. At dimension at least $r_*+2$, filtration already makes the fixed-$f$ correction divisible by four. At dimension $r_*+1$, only the weight-$d+1$ even symbol matters. At dimension $r_*$, the weight-$d$ even symbol and degree-$r_*$ odd symbol both matter. The proof below kills both stated even symbols as forms.

## Two polar targets

Use the divided-power notation from the odd next-boundary theorem: the $s$ residual charge-sixteen forms, of rank at most fourteen, have generators $x_i,y_i,z_i$ of weights one, two, four; the $m$ charge-eight forms, of rank at most ten, have $a_j,b_j,d_j$ of the same weights. All generators square to zero, $b_jd_j=0$, and the two sums of polar forms agree. Their first relations are $G_1=\sum_i x_i+\sum_j a_j=0$ and $G_2=\sum_i y_i+e_2(x)+\sum_j b_j+e_2(a)=0$. Define

\[
X=\sum_i x_i\prod_{k\ne i}y_k,\quad Y=\prod_i y_i,\quad
A=\prod_j a_j,\quad\widetilde B=\sum_jb_j\prod_{k\ne j}a_k,
\quad T=\sum_j a_jb_j,\quad C=\sum_jd_j.
\]

Write $E_k=e_k(z)$, $D_k=e_k(d)$, and let $F_k$ be the coefficient of $t^k$ in the product of their even elementary series. Fix one formal omission and put

\[
P=\prod_{i\ne o}x_i,\quad
Q=\sum_{k\ne o}y_k\prod_{i\notin\{o,k\}}x_i,
\quad R=AQ+\widetilde BP.
\]

The preceding omission identity makes $R$ independent of the choice modulo the first two total divided-power relations. The product $AP$ is likewise independent: $A(P_o+P_{o'})=AG_1\prod_{i\notin\{o,o'\}}x_i$. Thus the polar expressions may use a common formal omission. The original choices in (5) are retained when constructing the odd symbol.

Every transformed term has maximum weight $6m+24=d+1$, while every vacuum term has minimum weight $6m+23=d$. Extracting these two weights gives

\[
\boxed{\mathcal P_{d+1}=YE_1F_{m+1}+CRF_{m+3},}
\tag{7}
\]

\[
\boxed{\mathcal P_d=XE_1F_{m+1}+YTCE_1F_{m-1}+CAPF_{m+3}.}
\tag{8}
\]

Here $E_1=\sum_i z_i$. To check the extraction directly, before combining elementary sums the three relevant coefficients are

\[
\sum_{c\text{ even}}E_{m+2-c}D_c=E_1F_{m+1},
\]

\[
T\sum_{\substack{c\text{ even}\\c\ge2}}E_{m+2-c}D_{c-1}
=TCE_1F_{m-1},
\qquad
\sum_{c\text{ even}}E_{c+4}D_{m-c}=CF_{m+3}.
\]

The ranges are $0\le c\le m-1$; the harmless extra term in the middle identity vanishes by $TD_m=0$. Formula (7) uses no decrement on the high side and one increment on the low side. Formula (8) uses one decrement on the high side and no increment on the low side. No lower degree-four choice can enter either weight.

## Uniform polar cancellation

Let

\[
\mathcal L(t)=\prod_i(1+x_it)(1+y_it^2)
\prod_j(1+a_jt)(1+b_jt^2)=\sum_k\ell_kt^k.
\]

The first coefficients satisfy $\ell_1=G_1$ and $\ell_2=G_2+G_1\sum_j a_j$, so they generate the same first-relation ideal. The total divided-power relation gives $E_1=\ell_4+C$ and

\[
F_k=\ell_{4k}+C\ell_4\ell_{4(k-2)}\quad(k\text{ even}),
\]

with $F_0=1$. Since $m$ is odd, substituting in (7)--(8) gives

\[
\mathcal P_{d+1}
=Y\ell_{4m+8}+C\bigl(Y\ell_{4m+4}+R\ell_{4m+12}\bigr),
\tag{9}
\]

\[
\mathcal P_d
=X\ell_{4m+8}
+C\bigl(X\ell_{4m+4}+YT\ell_{4m}+AP\ell_{4m+12}\bigr).
\tag{10}
\]

For $m=1$, the vanishing of both forms is already proved by the [weight-thirty certificate](ten-block-charge168-certificate.md) and [weight-twenty-nine certificate](ten-block-charge168-odd-symbol.md). Omission independence identifies their symmetrized polar forms with (7)--(8). It remains to give the uniform proof for odd $m\ge3$.

Eliminate $a_m,b_m$ using the first two total divided-power relations. With

\[
u=(x_1,\ldots,x_s,a_1,\ldots,a_{m-1}),\quad
v'=(y_1,\ldots,y_s,b_1,\ldots,b_{m-1}),
\]

the exact substitutions are $a_m=\sum u_i$ and $b_m=\sum v'_i+e_2(u)$. There are $2m+7$ generators of each weight one and two, so the maximum low weight is $6m+21$. The first terms of (9) and (10), of weights $6m+24$ and $6m+23$, vanish immediately.

For each remaining factor $C$, use symmetry and $b_jd_j=0$ to set $b_1=0$. The resulting low quotient has $2m+7$ generators $u$ of weight one and $2m+6$ generators $v$ of weight two. Its maximum weight is $6m+19$. The bracket in (9) has weight $6m+20$, so it vanishes as well.

The bracket in (10) has exactly top weight $6m+19$. Its only possible monomial is $\Omega=(\prod u_i)(\prod v_j)$. As in the preceding theorem,

\[
\ell_{4k}=\sum_{r+2t=4k\atop r\text{ even}}e_r(u)e_t(v).
\tag{11}
\]

Its three coefficients are particularly simple.

* Each of the $s=m+8$ summands of $X$ contributes through $e_{2m+6}(u)e_{m-1}(v)$ in $\ell_{4m+4}$. Since $s$ is odd, the coefficient is one.
* The exact substitution gives $YT=Y\sum_{j=2}^{m-1}b_j(e_1(u)+a_j)+Ye_3(u)$. Each first summand could use $e_{2m+6}(u)e_{m-3}(v)$, but $e_1+a_j$ has $2m+6$ terms, an even number. The last summand could use $e_{2m+4}(u)e_{m-2}(v)$, but $e_3e_{2m+4}=\binom{2m+7}{3}e_{2m+7}=0$, because $2m+7\equiv1\pmod4$. The total coefficient is zero.
* One has $AP=\prod u_i$. The pure-$v$ coefficient $e_{2m+6}(v)$ occurs in $\ell_{4m+12}$ with coefficient one. This contributes one.

Thus the coefficient of $\Omega$ is $1+0+1=0$. This proves

\[
\boxed{\mathcal P_d=\mathcal P_{d+1}=0}
\tag{12}
\]

for every odd $m\ge1$, using the separately verified certificates only at $m=1$. These are identities of even exterior forms after every actual pullback satisfying the rank and total-polar constraints.

## Exact odd residue

For a minimal support of dimension $r_*$, use the exact integral-symbol model from the ten-block reduction,

\[
\mathscr R=\mathbb F_2[t,X_1,\ldots,X_{r_*}]/(t^2,\ X_i^2-tX_i),
\qquad \widehat A_f=\lambda(A_f)+t\mu(A_f).
\]

The vanishing of $\mathcal P_d$ removes the degree-$r_*-1$ contribution to its odd summation formula. Hence the fixed-$f$ correction becomes

\[
\boxed{
-2^{-d}\sum_{K_f}A_f
\equiv2[X_1\cdots X_{r_*}]\mu(A_f)\pmod4.}
\tag{13}
\]

The full actual numerator (5) must be pulled back by the XOR rule before its odd part is taken. No odd cancellation follows from (12).

There is a convenient exact local input that avoids discarding coordinate data. On each charge-sixteen residual space use its actual fourteen coordinates and put $\mathcal X=e_2+te_1$, $\mathcal Y=e_4$, $\mathcal Z=e_8$. The saved local calculation gives

\[
\widehat{2h}=\mathcal X+\mathcal Y,\quad
\widehat{32B}=\mathcal Z(\mathcal X+\mathcal Y),\quad
\widehat{2v}=(1+\mathcal Z)(\mathcal X+\mathcal Y),
\]

\[
\widehat Q_R=(1+\mathcal X)(1+\mathcal Y)(1+\mathcal Z).
\]

For a charge-eight module, fix five hyperbolic pairs of coordinates $u_j,v_j$. Its plus-type quadratic phase and vacuum symbol are

\[
\widehat Q_8=\prod_{j=1}^5(1+u_jv_j),
\qquad
D_8=\widehat{32\delta_8}
=\prod_{j=1}^5\bigl(u_jv_j+t(u_j+v_j)\bigr).
\tag{14}
\]

Consequently $\widehat{2B_8}=1+\widehat Q_8$ and $\widehat H_8=D_8+\widehat Q_8$. Formula (14) follows by multiplying the symbols of $(-1)^{uv}=1-2uv$ and $2\delta_{(0,0)}=2(1-u)(1-v)$ on one hyperbolic pair. The fourteen-coordinate phase formula must not be copied to ten coordinates: $e_1+e_2$ in dimension ten has minus type, while the actual charge-eight module has plus type.

All these formulas retain the actual binary-linear coordinate maps. On $K_f$, total singularity gives the exact ungraded phase relation

\[
\prod_{i=1}^s\widehat Q_{R,i}\prod_{j=1}^m\widehat Q_{8,j}=1.
\tag{15}
\]

Equations (5), (13)--(15), and the XOR pullback are reusable input for the remaining odd coefficient. The polar rank relations used to prove (12) cannot simply be imposed on every odd component.

## Support and limitation

Put $\mathcal D_f=A_{16,f}\oplus\bigoplus_{i\ne f}P_i$, of dimension $2m+34$. Since $L=L^\perp$, the support dimension is exactly

\[
\dim K_f=\dim L-\dim\mathcal D_f+\dim(L\cap\mathcal D_f)
=r_*+\dim(L\cap\mathcal D_f).
\tag{16}
\]

The polar identity at weight $d+1$ removes the dimension-$r_*+1$ boundary; larger dimensions were already covered by filtration. Thus only $f$ with $L\cap\mathcal D_f=0$ remain in (6), and each contributes (13). This proves the conditional statement (1), using the established framed factor three. Minimal support has no translation fiber from the distinguished planes, because $\bigoplus_iP_i\subset\mathcal D_f$.

The [companion check](odd_third_boundary_mixed_check.py) verifies the general pattern, scalar, and support formulas, then independently reconstructs the sparse low expressions and the top coefficients $1,0,1$ for several odd $m$. The universal polar identity rests on the exact algebra and parity proof above. It does not rely on an escalating ideal search or enumerate the odd coefficient in (13). Run

```sh
uv run research/lin-pei-divisibility/work/odd_third_boundary_mixed_check.py
```

Two independent readers checked the complete actual reduction, universal polar cancellation, exact odd residue, and companion program. Both mathematical audits and all four saved checks pass. The full odd $N=n+3$ boundary, including the first case $U_8\otimes U_{16}^{10}$, remains open.
