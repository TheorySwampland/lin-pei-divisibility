# Balanced charge-72 extension

The [entry](../ENTRY.md), [problem](../input/problem.md), [actual Fourier matrices](module-orbit-fourier.md), [Boolean filtration](mixed-block-filtration.md), and Markdown skill were read for this investigation. This note proves Lin–Pei for every actual balanced extension of three $U_8$ and three $U_{16}$ blocks. A new marginal divisibility reduces the remaining obstruction to a weighted count inside the three distinguished perpendicular spaces. Its exact quotient comparison transfers the known divisor from an actual extension with local singular planes.

## Result

Let $V$ be any holomorphic simple-current extension of $U_8^{\otimes3}\otimes U_{16}^{\otimes3}$, specified by a maximal totally singular $L\subset A_8^3\perp A_{16}^3$. Then

\[
\boxed{12\mid\dim V_3.}
\]

This covers every such extension, including those with $V_1=0$ and no one- or two-block supported labels. It does not assert the target for other mixed block counts or for arbitrary central-charge-72 VOAs.

The first ingredient is a marginal count. Fix a $U_8$ position $i$ and a $U_{16}$ position $k$. Let $a,b$ be the other two $U_8$ positions, and $j,\ell$ the other two $U_{16}$ positions. Define

\[
D_{ik}=\#\{v\in L:v_{8,i}=0,\ q_8(v_{8,a})=q_8(v_{8,b})=1,
\ v_{16,j},v_{16,\ell}\text{ have type }B_{16}\}.
\tag{1}
\]

The label $v_{16,k}$ is unrestricted. Total singularity nevertheless forces $q_{16}(v_{16,k})=0$. Then

\[
\boxed{4\mid D_{ik}\quad\text{for every fixed pair }(i,k).}
\tag{2}
\]

No assumption on currents or supported intersections is needed. Summing (2) gives the same divisor for $D_{BB}=\sum_{i,k}D_{ik}$.

## Fourier proof

Write $\delta$ for a local vacuum indicator and $Q=(-1)^q$. The normalized Fourier transforms on the two module spaces satisfy

\[
\mathcal S_8\delta=\frac1{32},\qquad
\mathcal S_8\mathbf1_{B_8}=16\delta-\frac12Q,
\qquad
\mathcal S_{16}\mathbf1=512\delta,\qquad
\mathcal S_{16}\mathbf1_{B_{16}}=\frac{h}{16}.
\tag{3}
\]

Here $h$ is the integer-valued function from the [balanced dual count](balanced-dual-count.md), with orbit values

\[
h=(15,15,8,3,0,-1,0,0).
\]

It vanishes outside $E=P^\perp$. On $E$, write $r$ for the weight of the fourteen residual Boolean coordinates and $t=\lceil r/2\rceil$. Then

\[
h=t^2-8t+15.
\tag{4}
\]

Use the integral Boolean filtration $\mathcal F$: the coefficient of a degree-$d$ monomial is divisible by $2^{\lceil d/2\rceil}$. Its reviewed properties are preservation under products and binary-linear substitutions, and

\[
f\in\mathcal F\text{ on }\mathbb F_2^m
\quad\Longrightarrow\quad
2^{\lceil m/2\rceil}\mid\sum_x f(x).
\tag{5}
\]

The last statement follows term by term: a degree-$d$ monomial has sum $2^{m-d}$. Every quadratic sign $Q$ belongs to $\mathcal F$, because it is a product of factors $1-2x_I$ with $|I|\le2$.

The symmetric multilinear coefficient of degree $d$ in $h$ is its $d$th finite difference at zero. For $0\le d\le14$, the exact coefficients of $2h$ are

\[
(30,-14,14,-24,44,-80,144,-256,448,-768,1280,-2048,3072,-4096,4096).
\tag{6}
\]

Every entry meets the filtration bound, proving $2h|_E\in\mathcal F$. This is an identity on the complete residual Boolean space, not an inference from selected extension examples.

Poisson summation over $L=L^\perp$ and (3) give the exact integral identity

\[
\begin{aligned}
64D_{ik}=\sum_{v\in L}&\delta_{16,k}\,h_{16,j}h_{16,\ell}\,
\bigl[1024\delta_{8,a}\delta_{8,b}\\
&-32(\delta_{8,a}Q_{8,b}+Q_{8,a}\delta_{8,b})
+Q_{8,a}Q_{8,b}\bigr].
\end{aligned}
\tag{7}
\]

All factors in (7) are integer-valued; no rational-valued congruence is used.

For the last term, restrict to $v_{16,k}=0$ and $v_{16,j},v_{16,\ell}\in E$. These are at most $18+2+2=22$ linear equations on the 42-dimensional $L$, leaving a subspace of dimension at least twenty. On that subspace,

\[
4h_{16,j}h_{16,\ell}Q_{8,a}Q_{8,b}\in\mathcal F.
\]

Formula (5) makes its sum divisible by $2^{10}$, so the sum without the factor four is divisible by $256$.

Each middle term adds one $U_8$ vacuum condition, imposing at most ten more linear equations. The remaining dimension is at least ten, and $4h_{16,j}h_{16,\ell}Q\in\mathcal F$. Its sum without the factor four is divisible by eight; its coefficient $32$ in (7) therefore supplies $256$. The first term already has coefficient $1024$. Thus $256\mid64D_{ik}$, proving (2).

## Weighted reduction

Let $E_s$ be the singular labels inside $E$, including the vacuum, and put

\[
g=h-8\mathbf1_{B_{16}}=h\mathbf1_{E_s}.
\]

Its orbit values are $(15,15,0,3,0,-1,0,0)$. Let $X_0,X_s,X_b$ be independent formal variables for the three $U_8$ orbits, and define the actual weighted enumerator

\[
\mathcal G(X_0,X_s,X_b)
=\sum_{v\in L}\prod_{i=1}^3X_{\operatorname{type}(v_{8,i})}
                        \prod_{k=1}^3g(v_{16,k}).
\]

Set $Z=[X_0X_b^2]\mathcal G$ and $Z_0=[X_0^3]\mathcal G$. Then

\[
\boxed{64\mid Z,\qquad C_{122}\equiv-\frac Z{64}\pmod4,\qquad
Z_0\equiv\frac{N_B}{8}\pmod4.}
\tag{8}
\]

Here $C_{122}$ and $N_B$ are the actual counts from the [ground-trace theorem](ground-trace-cancellation.md) and balanced dual theorem. In particular, the remaining target is equivalently

\[
\boxed{Z\equiv8N_B\pmod{256},\quad\text{or equivalently}\quad
Z\equiv64Z_0\pmod{256}.}
\tag{9}
\]

The quotient comparison below proves both congruences in (9).

To prove (8), first define $\mathcal P_h$ by replacing $g$ with $h$ in $\mathcal G$, and set $T=[X_0X_b^2]\mathcal P_h$. The exact formal MacWilliams identity, with $\mathcal S_{16}h=16\mathbf1_{B_{16}}$, gives

\[
\mathcal P_h(X)=4096\,\Phi(\mathcal S_8X),
\qquad
\Phi=C_{033}X_b^3+A_0X_bX_0^2+A_1X_bX_0X_s+A_2X_bX_s^2.
\]

The profile counts $A_r$ are those of the [exact character reconstruction](quadratic-character-substitution.md), and $N_B=C_{033}+A_0+A_1+A_2$. Extracting the indicated coefficient gives

\[
T=128C_{033}+32768A_0-32N_B\in256\mathbb Z.
\tag{10}
\]

The divisor uses the proved evenness of $C_{033}$ and $16\mid N_B$. This is a formal polynomial identity for actual label counts, so it has no ambiguity from relations among scalar characters.

On the $U_8$ profile $X_0X_b^2$, the number of nonsingular $U_{16}$ coordinates is even. The function $h$ vanishes on nonsingular types other than $B_{16}$ and equals eight on $B_{16}$. Hence

\[
T=Z+64R_h,
\]

where $R_h$ counts the two-$B_{16}$ configurations with the remaining label in $E_s$, weighted by its value of $h$. If $R$ denotes the same count without that weight, then $R_h\equiv-R\pmod4$, since $h\equiv-1$ on $E_s$. Also $D_{BB}=C_{122}+R$. The new theorem gives $C_{122}\equiv-R\equiv R_h\pmod4$, while (10) gives $R_h\equiv-Z/64\pmod4$. This proves the first two statements in (8).

Finally $[X_0^3]\mathcal P_h=N_B/8$ by the exact balanced dual identity. Its difference from $Z_0$ has exactly two nonsingular $U_{16}$ labels in every contributing term and is therefore divisible by $64$. This proves the last statement in (8). The already proved evenness of $C_{122}$ also strengthens the displayed divisor to $128\mid Z$.

More explicitly, the reviewed ground-trace and balanced dual theorems combine with (8) to give the universal congruence

\[
\boxed{\dim V_3\equiv Z_0-\frac Z{64}\pmod4.}
\tag{11}
\]

The divisor $64\mid Z$ was proved before this quotient was used. Formula (11) holds for every actual maximal singular $L$, including the comparison extension constructed next.

## Quotient comparison

Keep the actual local coordinates

\[
A_{16,i}=R_i\perp(P_i\oplus P_i^*),\qquad
q(z,p,x)=q_{R_i}(z)+p_1x_1+p_2x_2,
\]

where $P_i=\langle p_1,p_2\rangle$ and $P_i^*=\langle x_1,x_2\rangle$ are totally singular dual planes. Put

\[
\begin{aligned}
P&=P_1\oplus P_2\oplus P_3,& P^*&=P_1^*\oplus P_2^*\oplus P_3^*,\\
W&=A_8^3\perp R_1\perp R_2\perp R_3,&
\mathcal E&=P^\perp=W\oplus P.
\end{aligned}
\]

Thus the ambient nondegenerate space is $W\perp(P\oplus P^*)$, with $\dim W=72$ and $\dim P=\dim P^*=6$. Let $t=\dim(L\cap P)$ and $S=L\cap\mathcal E$.

The pairing map from $L$ to $P^\vee$ has rank $6-t$: its transposed map has kernel $P\cap L^\perp=P\cap L$, since $L=L^\perp$. Therefore

\[
\dim S=42-(6-t)=36+t.
\]

Project $S$ along $P$ to $W$, and call its image $\overline S$. Its kernel is $L\cap P$, so $\dim\overline S=36$. The quadratic form descends unchanged through this projection, making $\overline S$ a maximal totally singular subspace of the nondegenerate 72-dimensional $W$.

Now define

\[
L_0=\overline S\oplus P^*.
\tag{12}
\]

The two summands are orthogonal and totally singular, and their dimensions sum to 42. Thus $L_0$ is an actual maximal singular extension space in the same original mixed module group. The positive pointed extension theorem applies to it just as to $L$: the module positivity and extension hypotheses are those of [Lam–Shimakura, Lemmas 3.3 and 3.6 and Table 3](https://arxiv.org/html/1010.5303) and [van Ekeren–Möller–Scheithauer, Theorem 4.2](https://arxiv.org/html/1507.08142).

Each $P_i^*$ is a local transverse singular plane in $L_0$. The already proved [transverse-plane theorem](transverse-plane.md) therefore gives

\[
12\mid\dim V(L_0)_3.
\tag{13}
\]

It remains to compare the weighted enumerators, rather than the full characters. The function $g$ is zero outside $E$ and is exactly invariant under translation by the local $P_i$. This includes the residual zero class: the vacuum and all three nonzero $P_i$ labels have the same value $15$. For every other residual class its value is likewise independent of the $P_i$ offset.

Consequently only $S=L\cap\mathcal E$ contributes to $\mathcal G_L$. Each element of $\overline S$ has exactly $2^t$ preimages in $S$, and all these preimages have the same $U_8$ labels and the same product of $g$ values. Also $L_0\cap\mathcal E=\overline S$, since $P^*\cap\mathcal E=0$. Hence the exact formal polynomial identity is

\[
\boxed{\mathcal G_L=2^t\mathcal G_{L_0}.}
\tag{14}
\]

No full-character equality, character-preserving isometry, or conformal replacement of the original factors is asserted. The original residual coordinates and their actual module predicates remain fixed throughout.

Taking the two coefficients in (11), with their previously proved integral quotients, gives

\[
\dim V(L)_3
\equiv2^t\left(Z_0(L_0)-\frac{Z(L_0)}{64}\right)
\equiv2^t\dim V(L_0)_3
\equiv0\pmod4.
\tag{15}
\]

Finally the established [framed factor-three theorem](framed-route.md) applies to the original mixed extension $V(L)$, proving $12\mid\dim V(L)_3$. In particular, (9) now holds for every actual balanced extension.

## Check

The [companion program](unrestricted_pair_count_check.py) verifies the exact local Fourier identities, every coefficient in (6), the integral Fourier expression (7) for all orbit-value combinations, the dimension-based divisibility bounds, the formal coefficient (10), and the exact $P_i$-translation invariance of $g$ on all local module labels. It also checks the canonical local dual plane. It does not sample maximal singular extensions; the arbitrary-$L$ quotient comparison is proved in (12)–(15). Run

```sh
uv run research/lin-pei-divisibility/work/unrestricted_pair_count_check.py
```

The `macwilliams_relation` agent independently passed the theorem's Fourier normalization, all dimension bounds, the filtration argument, the per-position conclusion, the signs in the weighted reduction, and the complete quotient comparison. Its separate geometry and realization reviewers also passed the transfer. The independent `framed_arithmetic` audit passed the completed saved proof and script, and reopened the primary sources to check actual-extension existence and positivity. The route lead and research lead each read the completed proof and reran the expanded check successfully. These reviews cover the unrestricted balanced family, rather than only the checked local coordinates or previously enumerated examples.
