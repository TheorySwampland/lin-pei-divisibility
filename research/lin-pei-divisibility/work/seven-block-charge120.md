# Seven charge-sixteen blocks at charge 120

The full [entry](../ENTRY.md), fixed problem, actual module coordinates, and Markdown skill were read for this continuation. The [uniform mixed-boundary theorem](uniform-boundary-mixed.md) leaves one mixed presentation at charge 120. Its two residual corrections cancel through an explicit divided-power identity for six alternating forms.

## Result

Let

\[
U_8=V_{\sqrt2E_8}^{+},\qquad U_{16}=V_{\sqrt2D_{16}^{+}}^{+}.
\]

Every actual holomorphic simple-current extension $V$ of $U_8\otimes U_{16}^{\otimes7}$ satisfies

\[
\boxed{12\mid\dim V_5.}
\tag{1}
\]

No condition on currents, local intersections, or local projections is imposed. Together with the existing pure-block theorem and uniform range $1\le N\le n+1$, this proves the Lin–Pei target for every mixed presentation of central charge 120 and for every feasible mixed presentation with $N\le8$ at every charge. The latter statement uses the already established unrestricted six-divisibility when $n$ is even; it does not assert twelve-divisibility at every even parameter.

The additional algebra lemma below is specific to six forms whose sum has rank at most ten. No assertion for an arbitrary number of blocks follows from this certificate.

## Critical pattern

Let $L\subset A_8\perp A_{16}^{7}$ be the actual maximal totally singular extension space. Its dimension is $68$. Use the local notation from the [Fourier calculation](module-orbit-fourier.md): $B=B_{16}$, $S=S_{16}$, $J=(1+Q)/2$, and

\[
h=(15,15,8,3,0,-1,0,0),\qquad
v=Qh=h-16B=(15,15,-8,3,0,-1,0,0).
\]

The orbit order is $(Z,P_\times,B_2,I_4,I_6,I_8,S,N)$. All three functions $h,v,B$ vanish outside $E=P^\perp$ and are invariant under translation by the distinguished singular plane $P$. The identities needed here are

\[
S\equiv J+v\pmod4,\qquad
v|_E\equiv-\mathbf1_{q=0}\pmod4,
\]

\[
\mathcal S_{16}\mathbf1=512\delta,\qquad
\mathcal S_{16}B=h/16,\qquad
\mathcal S_{16}v=-v,\qquad
\mathcal S_8\delta_8=1/32.
\tag{2}
\]

Write $C_{abc}$ for the ground count with $a$ factors $S$, $b$ factors $B$, $c$ factors $B_8$, and vacuum factors elsewhere, summed over all choices of positions. The [full-character reduction](maximal-singular-parity.md) gives

\[
d:=\dim V_5\equiv C_{251}+C_{331}+C_{340}+C_{411}+C_{420}+C_{500}\pmod4.
\tag{3}
\]

These are exactly the feasible triples $2a+b+c=10$, $a+b\le7$, $0\le c\le1$. Their numbers of charge-sixteen vacuum positions $p=7-a-b$ are $0,1,0,2,1,2$, respectively.

The [unrestricted mixed theorem](transverse-plane.md) makes $d$ even. The actual [single-block conformal trace](ground-trace-cancellation.md) therefore implies

\[
3(C_{251}+C_{331}+C_{411})\equiv2d\equiv0\pmod4.
\tag{4}
\]

We will also use the two estimates proved before imposing the range restriction in the uniform mixed-boundary theorem. At the present value $\sigma=\lceil(5-7)/2\rceil=-1$, a term with $k\ge1$ copies of $J$ in the expansion $S\equiv J+v$ has valuation at least $p+k$, after removing one $J$ by total singularity and applying Poisson summation. A term with no $J$, at least one $v$, and $p\ge1$ vacuum positions has valuation at least $p$, after removing one $v$ while retaining its $E$ condition. The proofs and inequalities remain valid at $\sigma=-1$ even though their earlier uniform-four conclusion does not.

It follows that $C_{411}$ and $C_{500}$ vanish modulo four, as do all expanded terms with $p+k\ge2$. Equations (3)–(4) reduce the target to

\[
d\equiv C_{340}+C_{420}\pmod4.
\tag{5}
\]

No individual parity assumption on $C_{251}$ or $C_{340}$ is used: the earlier degree bound is $68$, equal to $\dim L$ here.

## Weighted comparison

Define the fully nonvacuum weighted function and its two charge-eight parts by

\[
F=[T^{10}](\delta_8+TB_8)\prod_{i=1}^{7}(TB_i+T^2v_i)=F_0+F_1,
\]

\[
F_0=\delta_8\sum_{|I|=4}\prod_{i\in I}B_i\prod_{j\notin I}v_j,
\qquad
F_1=B_8\sum_{|I|=5}\prod_{i\in I}B_i\prod_{j\notin I}v_j.
\tag{6}
\]

Each is supported on $P^\perp$ for $P=\bigoplus_iP_i$ and invariant under $P$. The [exact weighted quotient transfer](weighted-quotient-transfer.md) supplies an actual comparison extension

\[
L_0=\overline S\oplus P^*,\qquad \dim\overline S=54,
\qquad S_{F_j}(L)=2^tS_{F_j}(L_0),\quad t=\dim(L\cap P).
\tag{7}
\]

Here $P^*=\bigoplus_iP_i^*$ consists of the fixed local transverse singular planes, so $12\mid\dim V(L_0)_5$.

For $L_0$, every term containing a $J$ vanishes modulo four directly. After removing one $J$ by total singularity, its coordinate is free. Translation by the corresponding four-element $P_i^*\subset L_0$ preserves every remaining factor and partitions the sum into fibers of size four.

Every weighted term with $p\ge1$ vacuum positions also vanishes modulo four on $L_0$. Imposing $E$ at every active coordinate and zero at every vacuum coordinate first sets all $P^*$ coordinates to zero. Each charge-sixteen vacuum then costs at most fourteen residual dimensions, rather than the sixteen additional dimensions in the generic support bound after imposing $E$. Thus the support estimate improves by $2p$. Every feasible pattern has a $v$ available, and the same removal and filtration calculation gives valuation at least

\[
\sigma+2p+1=2p\ge2.
\tag{8}
\]

These arguments hold separately for the two choices $c=0,1$. Consequently

\[
S_F(L_0)\equiv\dim V(L_0)_5\equiv0\pmod4,
\qquad
S_{F_1}(L_0)\equiv C_{251}(L_0)+C_{331}(L_0)+C_{411}(L_0)\equiv0\pmod4.
\]

The second congruence uses (4) for the actual comparison extension. Subtraction and (7) prove

\[
S_{F_0}(L)\equiv0\pmod4.
\tag{9}
\]

For a fixed charge-sixteen coordinate $f$, order the other six coordinates as $1,\ldots,6$ and define the integer sums

\[
T_f=\sum_{x\in L}\delta_8(x)
\sum_{|I|=2}\prod_{i\in I}v_i(x)\prod_{j\notin I}B_j(x),
\]

\[
W_f=\sum_{x\in L}\delta_8(x)\delta_f(x)
\sum_{|I|=2}\prod_{i\in I}B_i(x)\prod_{j\notin I}v_j(x).
\tag{10}
\]

There is no factor at $f$ in $T_f$. Expanding $C_{340}$ leaves the core $S_{F_0}(L)$ and exactly the one-$J$ terms $\sum_fT_f$, since terms with at least two $J$ vanish. Expanding $C_{420}$ leaves exactly $\sum_fW_f$, since every term with a $J$ has $p+k\ge2$. Thus

\[
d\equiv\sum_{f=1}^{7}(T_f+W_f)\pmod4.
\tag{11}
\]

## Common support and filtration

Fix $f$ and put

\[
K=\{x\in L:x_f=0,\ x_i\in E_i\ (i\ne f)\},\qquad r=\dim K\ge68-18-12=38.
\tag{12}
\]

The charge-eight coordinate is unrestricted in $K$. By Poisson summation on the self-dual space $L$ and (2),

\[
T_f=2^{-12}\sum_{x\in K}\sum_{|I|=2}\prod_{i\in I}v_i(x)\prod_{j\notin I}h_j(x)
=2^{-18}\sum_{x\in K}A_T(x),
\]

\[
A_T=\sum_{|I|=2}\prod_{i\in I}(2v_i)\prod_{j\notin I}(2h_j).
\tag{13}
\]

The scalar is $512/(32\cdot16^4)=2^{-12}$, and the two transformed $v$ factors have positive combined sign.

For each pair $I\subset\{1,\ldots,6\}$, let $o(I)$ be the least index outside $I$. On the support of its summand in $W_f$, total singularity allows the factor $v_{o(I)}$ to be replaced by $-1$ modulo four. If another $v$ has nonsingular charge, both expressions vanish modulo four; otherwise the two $B$ charges and the remaining singular charges force the omitted coordinate to be singular. Its $E$ condition is retained in $K$. Therefore

\[
W_f\equiv-2^{-18}\sum_{x\in K}A_W(x)\pmod4,
\]

\[
A_W=(32\delta_8)\sum_{|I|=2}(32B_i)(32B_j)
\prod_{k\notin I\cup\{o(I)\}}(2v_k),\qquad I=\{i,j\}.
\tag{14}
\]

The normalization in each summand is $2^{5+10+3}=2^{18}$. Equations (13)–(14) are equalities or congruences of integers; no even denominator is inverted in a residue ring.

The integral Boolean filtration $\mathcal F$ requires the coefficient of degree $d$ to be divisible by $2^{\lceil d/2\rceil}$. It is closed under multiplication and binary-linear pullback. The established local certificates give $2h,2v,32B\in\mathcal F$ on $E$, while $32\delta_8\in\mathcal F$ on the ten-dimensional charge-eight module space. Thus $A_T,A_W\in\mathcal F$ on $K$.

If $r\ge39$, summation gives divisibility by $2^{\lceil r/2\rceil}\ge2^{20}$, so $4\mid T_f+W_f$ already. Only $r=38$ remains.

## Leading exterior form

For an integral Boolean polynomial $A\in\mathcal F$ in coordinates $x_1,\ldots,x_r$, define its even leading symbol in the exterior algebra over $\mathbb F_2$ by

\[
\lambda(A)=\sum_{|I|\text{ even}}
\left(2^{-|I|/2}[x_I]A\bmod2\right)x_I.
\tag{15}
\]

This symbol is multiplicative and natural under binary-linear substitutions. To see this, a product of two odd-degree terms has an extra factor two relative to its even total degree. Overlapping variables likewise introduce an extra factor two, since Boolean multiplication lowers the degree without lowering coefficient valuation. Under a binary-linear substitution, the nonlinear term of degree $s$ in the integer parity polynomial has a factor $2^{s-1}$; any contribution using such a term has extra valuation at its eventual even degree. The surviving terms are precisely the disjoint products and ordinary linear pullbacks in the exterior algebra.

For $r=38$ and $A\in\mathcal F$,

\[
\frac{\sum_{x\in\mathbb F_2^{38}}A(x)}{2^{19}}
\equiv[x_1\cdots x_{38}]\lambda(A)\pmod2.
\tag{16}
\]

Indeed, a degree-$d$ monomial is summed $2^{38-d}$ times. For every $d<38$, its valuation is at least $\lceil d/2\rceil+38-d\ge20$. Only the degree-38 coefficient remains after division by $2^{19}$ modulo two.

Let $q_i\in\Lambda^2K^*$ be the pulled-back residual alternating form of the $i$th remaining charge-sixteen block, and let $q_8\in\Lambda^2K^*$ be the pulled-back charge-eight form. The symbol $q_i$ here denotes the quadratic leading two-form, rather than the full quadratic function. Their ranks satisfy

\[
\operatorname{rank}q_i\le14,\qquad
q_8=\sum_{i=1}^{6}q_i,\qquad
\operatorname{rank}q_8\le10.
\tag{17}
\]

The middle identity follows by polarizing total singularity on $K$, where the $f$th label is zero and the other charge-sixteen labels lie in $E$.

For an alternating form $q$, write $\gamma_k(q)\in\Lambda^{2k}K^*$ for its Pfaffian divided power. These satisfy

\[
\gamma_k(q+q')=\sum_{a+b=k}\gamma_a(q)\gamma_b(q'),\qquad
\gamma_a(q)\gamma_b(q)=\binom{a+b}{a}\gamma_{a+b}(q),
\]

\[
\gamma_k(q)=0\quad\text{if }2k>\operatorname{rank}q.
\tag{18}
\]

Put

\[
H_i=\gamma_1(q_i)+\gamma_2(q_i),\qquad
B_i^*=\gamma_5(q_i)+\gamma_6(q_i),\qquad
V_i=H_i+B_i^*.
\tag{19}
\]

The exact local leading symbols are

\[
\lambda(2h_i)=H_i,\qquad
\lambda(32B_i)=B_i^*,\qquad
\lambda(2v_i)=V_i,\qquad
\lambda(32\delta_8)=\gamma_5(q_8).
\tag{20}
\]

For the charge-sixteen statement, the actual residual coordinates have $q_R=e_1+e_2$. The degree-$d$ coefficient of a symmetric integer Boolean function with weight values $a(s)$ is $\sum_{s=0}^d(-1)^{d-s}\binom ds a(s)$. Applying this to the fifteen values of $2h$ and $32B$ gives odd normalized even coefficients only at degrees $2,4$ and $10,12$, respectively. The local alternating form is $e_2$, whose divided powers are $\gamma_k(e_2)=e_{2k}$: every even principal Pfaffian of its all-one off-diagonal matrix is one. The formula for $v$ also follows from $2v=2h-32B$. For $32\delta_8$, only its degree-ten coefficient has odd normalization. It is the top exterior form of the nondegenerate ten-dimensional local quadratic space, namely $\gamma_5(q_8)$. Naturality proves all four statements after restriction to $K$, including rank drops.

Give $\gamma_k$ weight $k$, half its exterior degree. By (13)–(20), the only possible obstruction to $4\mid T_f+W_f$ is the weight-19 form

\[
\mathcal O=
\left[\sum_{|I|=2}\prod_{i\in I}V_i\prod_{j\notin I}H_j\right]_{19}
+\gamma_5(q_8)
\left[\sum_{|I|=2}\prod_{i\in I}B_i^*
\prod_{k\notin I\cup\{o(I)\}}V_k\right]_{14}.
\tag{21}
\]

The minus sign in (14) becomes a plus sign in characteristic two. The fixed least-index omission rule in (21) is the one used by the certificate.

## Algebra certificate

The independently replayable [divided-power certificate](seven-block-charge120-certificate.md) proves the formal identity

\[
\mathcal O=\Gamma_6R_{13}+\Gamma_8S_{11},
\qquad
\Gamma_k=\gamma_k(q_1+\cdots+q_6),
\tag{22}
\]

in the truncated divided-power algebra over $\mathbb F_2$ with basis $\prod_i\gamma_{a_i}(q_i)$, $0\le a_i\le7$. The explicit multipliers have 133 and 126 monomials and are stored in the [JSON certificate](seven-block-charge120-certificate.json). Their direct multiplication reproduces (21); no numerical sampling of extension spaces or unknown VOA data is used.

The algebra maps to $\Lambda^{\mathrm{even}}K^*$ by the actual forms in (17). Its local truncations are valid because each form has rank at most fourteen. Both $\Gamma_6$ and $\Gamma_8$ map to zero because the sum has rank at most ten. Hence $\mathcal O=0$ in $\Lambda^{38}K^*$. Equations (16) and (21) show that the numerator in (13)–(14) is divisible by $2^{20}$, proving

\[
4\mid T_f+W_f
\]

also when $r=38$. Apply this to each of the seven choices of $f$ in (11). This proves $4\mid d$, and the [framed factor-three theorem](framed-route.md) proves (1).

## Check and scope

The [independent companion program](seven_block_charge120_check.py) reconstructs (21) and multiplies the supplied certificate using exponent tuples and binomial coefficients modulo two. It does not import the elimination code or the certificate author's replay. It also checks the complete local finite-difference symbols, the six feasible ground patterns and all scalar/support valuations, and the symbol formulas after nontrivial binary-linear pullbacks into twelve variables using independently computed Pfaffians. Run

```sh
uv run research/lin-pei-divisibility/work/seven_block_charge120_check.py
```

The proof of the passage from an arbitrary actual extension to the certificate is (3)–(21). The finite certificate establishes the exact six-form identity (22); it is not evidence for the same identity at larger block counts.

The `u16_pair_review` agent independently rederived and passed the arbitrary-extension bridge, then passed the complete saved-file readback. The research lead and `modular` agent also independently read and passed the primary proof, including the six-pattern reduction, the separate $c=1$ comparison on $L_0$, the common normalization, naturality of the leading symbol, both rank bounds, and the stated coverage. The independent companion program passed all four checks; the certificate author's separate replay passed all three checks.
