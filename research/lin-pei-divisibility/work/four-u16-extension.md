# Four U16 extension

The full [entry](../ENTRY.md), [problem](../input/problem.md), existing quadratic ground-count theorem, and Markdown skill were read for this continuation. This note proves the charge-72 case with one $U_8$ and four $U_{16}$ factors. It derives its own ground-count reduction and Fourier estimates before applying the distinguished-plane quotient comparison.

## Result

Let $V$ be any holomorphic simple-current extension of

\[
U_8\otimes U_{16}^{\otimes4},\qquad
U_8=V_{\sqrt2E_8}^{+},\quad U_{16}=V_{\sqrt2D_{16}^{+}}^{+}.
\]

Then

\[
\boxed{12\mid\dim V_3.}
\tag{1}
\]

There is no assumption on $V_1$, local support, or pair-supported intersections. This theorem concerns $(M,N,n)=(1,4,3)$; it does not assert a classification of other mixed block counts or of all central-charge-72 VOAs.

The actual extension is specified by a maximal totally singular

\[
L\subset A_8\perp A_{16}^4,\qquad \dim L=41.
\]

All module labels retain their original characters and occur with multiplicity one.

## Ground-count reduction

Let $C_{abc}$ count ground labels with $a$ factors of type $S_{16}$, $b$ of type $B_{16}$, and $c$ of type $B_8$, with every other factor vacuum. The [full character reduction](maximal-singular-parity.md) gives

\[
\dim V_3\equiv C_{220}+C_{300}+C_{131}+C_{211}\pmod4.
\]

The [quadratic ground-count theorem](quadratic-ground-count.md) already proves that each $C_{300}$ position pattern is divisible by four, since $N=4\ne n=3$. Every position pattern is even: the Boolean degree bound is at most forty on the 41-dimensional $L$.

Put $C=C_{220}+C_{300}+C_{131}+C_{211}$. The actual [weighted conformal trace](ground-trace-cancellation.md) gives

\[
3(C_{131}+C_{211})\equiv2C\pmod4,
\]

because there is exactly one $U_8$ block. The evenness of $C$ makes the right side zero, so

\[
\boxed{\dim V_3\equiv C_{220}\pmod4.}
\tag{2}
\]

This reduction holds for every actual $L$, including the comparison extension used below.

## Local Fourier input

Write $B$ for the $B_{16}$ indicator, $Q=(-1)^{q_{16}}$, $\delta$ for the local vacuum indicator, and $E=P^\perp$ for the perpendicular space of the distinguished singular plane. Use normalized Fourier transforms on the actual module spaces. The [exact local matrices](module-orbit-fourier.md) give

\[
\begin{aligned}
\mathcal S_8\delta&=1/32,&\mathcal S_8\mathbf1&=32\delta,\\
\mathcal S_{16}\mathbf1&=512\delta,&\mathcal S_{16}\delta&=1/512,&
\mathcal S_{16}Q&=Q,\\
\mathcal S_{16}B&=h/16,&\mathcal S_{16}h&=16B,&
\mathcal S_{16}g&=16B-h/2,
\end{aligned}
\tag{3}
\]

where, in the orbit order $(Z,P_\times,B_2,I_4,I_6,I_8,S_{16},N_{16})$,

\[
h=(15,15,8,3,0,-1,0,0),\qquad
g=h-8B=(15,15,0,3,0,-1,0,0).
\]

Both $B$ and $g$ are invariant under translation by $P$ and vanish outside $E$. More precisely, $g=h\mathbf1_{E_s}$, where $E_s$ is the singular part of $E$, including the vacuum. Thus

\[
g\equiv-\mathbf1_{E_s}\pmod4.
\tag{4}
\]

We use the integral Boolean filtration $\mathcal F$ in which a degree-$d$ monomial coefficient is divisible by $2^{\lceil d/2\rceil}$. Products and binary-linear substitutions preserve it. For $f\in\mathcal F$ on an $m$-dimensional space,

\[
2^{\lceil m/2\rceil}\mid\sum_x f(x).
\tag{5}
\]

Every quadratic sign $Q$ belongs to $\mathcal F$. The [preceding Fourier-filtration proof](unrestricted-pair-count.md) verifies $2h|_E\in\mathcal F$. We also need

\[
\boxed{32B|_E\in\mathcal F.}
\tag{6}
\]

Indeed, in the fourteen residual Boolean coordinates, $B$ is the indicator of weights $1,2,13,14$. The exact symmetric multilinear coefficients of $32B$, from degree zero through fourteen, are

\[
(0,32,-32,0,64,-160,288,-448,640,-864,1120,-1408,1728,-2048,2048).
\]

They all satisfy the filtration bound. The distinguished-plane coordinates are free and do not occur in these functions.

## A fixed pair

Fix two $U_{16}$ positions $j,\ell$ for the $B$ labels, and call the other two positions $a,b$. Let $C_{j\ell}$ be the corresponding contribution to $C_{220}$. Every sum below is over actual labels $v\in L$; subscripts indicate local evaluation, and $\delta_8$ is the $U_8$ vacuum indicator.

Put $H_i=(1+Q_i)/2$, the singular indicator. On the support of $\delta_8 B_jB_\ell$, total singularity gives $q_a=q_b$. Since the outside-$E$ singular indicator is $H_i-\mathbf1_{E_s,i}$, equation (4) gives

\[
C_{j\ell}\equiv D+R_a+R_b+Y_{j\ell}\pmod4,
\tag{7}
\]

where

\[
\begin{aligned}
D&=\sum_L\delta_8B_jB_\ell H_aH_b,\\
R_a&=\sum_L\delta_8B_jB_\ell g_a,&
R_b&=\sum_L\delta_8B_jB_\ell g_b,\\
Y_{j\ell}&=\sum_L\delta_8B_jB_\ell g_ag_b.
\end{aligned}
\]

For example, wherever $g_a\ne0$, one has $q_a=0$, which forces $H_b=1$. This justifies removing the other singular indicator from $R_a$; no individual quadratic condition is discarded without total singularity.

We now prove $8\mid D$ and $4\mid R_a,R_b$. These facts imply the key per-position congruence

\[
\boxed{C_{j\ell}\equiv Y_{j\ell}\pmod4.}
\tag{8}
\]

### Unrestricted singular term

Since $q_a=q_b$ on the relevant support,

\[
D=\frac12\sum_L\delta_8B_jB_\ell(1+Q_a).
\]

Poisson summation over $L=L^\perp$ and (3) give the exact identity

\[
D=16W+\frac K{32},\qquad
W=\sum_L\delta_a\delta_bh_jh_\ell,\qquad
K=\sum_L\delta_bh_jh_\ell Q_a.
\tag{9}
\]

The $U_8$ label is unrestricted in $W$ and $K$. In $K$, the vacuum at $b$ and the supports of the two $h$ factors impose at most $18+2+2=22$ linear equations, leaving dimension at least $41-22=19$. On that subspace $4h_jh_\ell Q_a\in\mathcal F$. Equation (5) therefore gives $256\mid K$. Since $W$ is an integer, (9) proves $8\mid D$.

### Single perpendicular term

Another application of (3) gives

\[
R_a=U-\frac V{32},\qquad
U=\sum_L\delta_b B_a h_jh_\ell,\qquad
V=\sum_L\delta_b h_a h_jh_\ell.
\tag{10}
\]

The support of $U$ imposes a vacuum at $b$ and the three perpendicular-space conditions at $a,j,\ell$. The remaining dimension is at least $41-18-6=17$. By (6),

\[
128B_ah_jh_\ell\in\mathcal F.
\]

Hence its sum is divisible by $2^9$, giving $4\mid U$.

For $V$, full Poisson summation provides a stronger divisor directly:

\[
V=\frac{32\cdot16^3}{512}
\sum_L\delta_8B_aB_jB_\ell
=256\sum_L\delta_8B_aB_jB_\ell.
\tag{11}
\]

The remaining $U_{16}$ label at $b$ is unrestricted on the right; this is an integer count. In particular, $8\mid V/32$. Equation (10) proves $4\mid R_a$, and the same argument applies to $R_b$. Every quotient used in a congruence has thus been justified as an integer with the stated divisor. This completes the proof of (8).

## Actual quotient comparison

Define the integer-valued marginal

\[
Y(L)=\sum_{\{j,\ell\}\subset\{1,2,3,4\}}Y_{j\ell}(L).
\]

It may have negative weights, because $g$ takes the value $-1$. Equations (2) and (8) prove

\[
\dim V(L)_3\equiv C_{220}(L)\equiv Y(L)\pmod4.
\tag{12}
\]

Every summand of $Y$ is supported where all four $U_{16}$ labels lie in $E$, and is invariant under their four distinguished-plane translations.

Keep the fixed actual decomposition $A_{16,i}=R_i\perp(P_i\oplus P_i^*)$, where $P_i^*=\langle x_1,x_2\rangle$ is the local singular plane dual to $P_i$. Put

\[
P=\bigoplus_{i=1}^4P_i,\qquad
P^*=\bigoplus_{i=1}^4P_i^*,\qquad
W=A_8\perp\bigoplus_{i=1}^4R_i.
\]

Then $\dim P=\dim P^*=8$, $\dim W=66$, and $P^\perp=W\oplus P$. If $t=\dim(L\cap P)$, nondegeneracy and $L=L^\perp$ give

\[
\dim(L\cap P^\perp)=41-(8-t)=33+t.
\]

Its image $\overline S$ under projection along $P$ has dimension 33 and is maximal totally singular in $W$. Thus

\[
L_0=\overline S\oplus P^*
\]

is a maximal totally singular subspace of the original 82-dimensional mixed module space. It specifies an actual strongly rational holomorphic extension, using the same positivity and pointed-extension hypotheses as $L$; see [Lam–Shimakura, Section 3 and Table 3](https://arxiv.org/html/1010.5303) and [van Ekeren–Möller–Scheithauer, Theorem 4.2](https://arxiv.org/html/1507.08142).

Every local $P_i^*$ is a transverse singular plane in $L_0$, so the established [transverse-plane theorem](transverse-plane.md) gives $12\mid\dim V(L_0)_3$.

Each label in $\overline S$ has exactly $2^t$ preimages in $L\cap P^\perp$. They have identical $U_8$ labels and identical $B$ and $g$ values. Also $L_0\cap P^\perp=\overline S$. Therefore the exact comparison is

\[
Y(L)=2^tY(L_0).
\tag{13}
\]

Apply the universal congruence (12) to both actual extensions:

\[
\dim V(L)_3\equiv2^t\dim V(L_0)_3\equiv0\pmod4.
\]

The existing [framed factor-three theorem](framed-route.md) supplies the coprime divisor three, proving (1). The comparison uses only the invariant marginal (13); it assumes no equality of the full characters or preservation of the original supported intersections.

## Check

The [companion program](four_u16_extension_check.py) verifies all local Fourier identities and constants, the complete Boolean coefficient certificates, the singular-predicate expansion, the trace cancellation, and the exact plane invariance of $B$ and $g$ on every local module label. These are bounded exact checks, with no sampled maximal singular extensions. The arbitrary-extension comparison is the dimension and fiber argument above. Run

```sh
uv run research/lin-pei-divisibility/work/four_u16_extension_check.py
```

The `macwilliams_relation` agent independently passed the complete proof, including the retained quadratic condition, the two Fourier divisors, the stronger exact identity (11), and the actual quotient construction. Its final saved-file readback and all three script checks passed without correction. The independent `framed_arithmetic` reviewer also read the entire saved proof and reran all checks successfully. The route lead independently rederived every Fourier constant and the coefficient certificate (6), read the completed proof, and reran the exact check successfully. These reviews retain the distinction between the per-position congruence (8) and the four-divisibility conclusion for the sum of all six positions.
