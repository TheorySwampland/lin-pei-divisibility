# Four charge-sixteen blocks at charge 120

The full [entry](../ENTRY.md), [problem](../input/problem.md), [charge-72 four-block proof](four-u16-extension.md), [charge-120 three-block proof](three-block-charge120.md), and Markdown skill were read for this continuation. This note verifies the research lead's proposed Fourier reduction and completes the remaining four-block case at charge 120.

## Result

Put $U_8=V_{\sqrt2E_8}^{+}$ and $U_{16}=V_{\sqrt2D_{16}^{+}}^{+}$. Every actual holomorphic simple-current extension $V$ of

\[
U_8^{\otimes7}\otimes U_{16}^{\otimes4}
\]

satisfies

\[
\boxed{12\mid\dim V_5.}
\tag{1}
\]

There is no condition on currents or supported intersections. Together with the preceding results, this proves the full Lin–Pei divisor for every mixed extension with at most four $U_{16}$ blocks. The statement does not cover arbitrary mixed extensions or arbitrary framed VOAs.

## Ground reduction

The actual maximal totally singular extension space is

\[
L\subset A_8^7\perp A_{16}^4,\qquad \dim L=71.
\]

Let $C_{abc}$ count ground labels with $a$ coordinates of type $S_{16}$, $b$ of type $B_{16}$, and $c$ of type $B_8$, all other coordinates vacuum. Counts include all choices of positions. The [full-character ground reduction](maximal-singular-parity.md) gives

\[
\dim V_5\equiv\sum C_{abc}\pmod4,
\qquad 2a+b+c=10,\quad a+b\le4,\quad c\le7.
\tag{2}
\]

Each position pattern is even: the reviewed Boolean degree bound is $14\cdot5-2=68<71$. Summing the actual [charge-sixteen conformal trace identities](ground-trace-cancellation.md) gives

\[
\sum(b+2a)C_{abc}\equiv0\pmod4.
\]

Because every count is even, this cancels the entire odd-$b$ contribution modulo four. The [quadratic pattern theorem](quadratic-ground-count.md) makes every $b=0$ pattern divisible by four because $N=4\ne n=5$. The only remaining patterns are therefore

\[
\boxed{\dim V_5\equiv C_{126}+C_{224}+C_{046}\pmod4.}
\tag{3}
\]

This holds for all actual $L$, including the comparison extension used below.

## Local Fourier and filtration input

Write $\delta$ for a local vacuum indicator, $Q=(-1)^q$, and $B$ for the half-weight type $B_{16}$ on a charge-sixteen block. On $A_{16}$ let $P$ be its distinguished singular plane, $E=P^\perp$, and $E_s$ the singular part of $E$, including the vacuum. Use normalized Fourier transforms. The reviewed [local Fourier matrices](module-orbit-fourier.md) give

\[
\begin{aligned}
\mathcal S_8\delta&=1/32,&
\mathcal S_8 B_8&=H_8/2,& H_8&=32\delta-Q_8,\\
\mathcal S_{16}\delta&=1/512,&
\mathcal S_{16}\mathbf1&=512\delta,&
\mathcal S_{16}Q&=Q,\\
\mathcal S_{16}B&=h/16,&
\mathcal S_{16}g&=16B-h/2,& g&=h-8B.
\end{aligned}
\tag{4}
\]

The actual orbit values are

\[
h=(15,15,8,3,0,-1,0,0),\qquad
g=(15,15,0,3,0,-1,0,0).
\]

The order is $(Z,P_\times,B_2,I_4,I_6,I_8,S_{16},N_{16})$. Both $B$ and $g$ vanish off $E$ and are invariant under $P$ translations. Also

\[
g=h\mathbf1_{E_s}\equiv-\mathbf1_{E_s}\pmod4.
\tag{5}
\]

The integral Boolean filtration $\mathcal F$ requires that every degree-$d$ coefficient be divisible by $2^{\lceil d/2\rceil}$. It is closed under products and binary-linear substitutions, and the sum of an element over an $m$-dimensional linear space is divisible by $2^{\lceil m/2\rceil}$. The reviewed certificates give

\[
H_8\in\mathcal F,\qquad Q\in\mathcal F,\qquad
2h|_E\in\mathcal F,\qquad 32B|_E\in\mathcal F.
\tag{6}
\]

Here $32\delta_8$ has coefficients divisible by $2^5$ through degree ten, and every quadratic sign belongs to $\mathcal F$. The complete finite-difference tables for $2h$ and $32B$ are in the [four-block charge-72 proof](four-u16-extension.md).

We need one more exact transform. Put

\[
\ell=\mathbf1_E+128\mathbf1_P.
\]

The outside-$E$ singular orbit has transform

\[
\boxed{2\mathcal S_{16}\mathbf1_{S_{16}}
=Q+512\delta-Q\ell.}
\tag{7}
\]

Indeed the Fourier matrix gives $256\delta-64\mathbf1_P+\tfrac12(1-\mathbf1_E)Q$ before multiplication by two, and $Q=1$ on $P$. On $E$, the residual quotient $R=E/P$ has dimension fourteen, so

\[
\ell|_E=1+128\delta_{0,R}\in\mathcal F.
\tag{8}
\]

The coefficient $128$ meets the required valuation seven through degree fourteen. The free $P$ coordinates do not occur.

## One outside singular coordinate

Fix a position pattern in $C_{126}$: one $S_{16}$ coordinate $a$, two $B$ coordinates $j,\ell$, one charge-sixteen vacuum, six $B_8$ coordinates, and one charge-eight vacuum. Denote its count by $C$. Write $F_6$ for the product of $H_8$ over the six indicated charge-eight positions. Poisson summation and (4), (7) give

\[
2^{29}C=\sum_{v\in L}h_jh_\ell F_6
\bigl(Q_a+512\delta_a-Q_a\ell_a\bigr).
\tag{9}
\]

The denominator exponent is $5+6+8+9+1=29$: it includes the charge-eight vacuum, six half-weight charge-eight factors, two half-weight charge-sixteen factors, its vacuum, and its outside singular factor.

The three terms on the right have the following rigorous bounds. The displayed dimension is the lower bound on the linear subspace left after the support restrictions; the filtration loss is the exponent of the power of two multiplying the remaining integrand to put it in $\mathcal F$.

| Term | Support condition | Dimension | Filtration loss | Valuation of the complete term |
| --- | --- | ---: | ---: | ---: |
| $h_jh_\ell F_6Q_a$ | $E_j,E_\ell$ | $67$ | $2$ | $\lceil67/2\rceil-2=32$ |
| $512h_jh_\ell F_6\delta_a$ | $E_j,E_\ell,v_a=0$ | $49$ | $2$ | $9+\lceil49/2\rceil-2=32$ |
| $h_jh_\ell F_6Q_a\ell_a$ | $E_j,E_\ell,E_a$ | $65$ | $2$ | $\lceil65/2\rceil-2=31$ |

For the last row, (8) supplies the filtration statement after restriction to $E_a$. Thus the numerator in (9) is divisible by $2^{31}$, proving

\[
\boxed{4\mid C_{126}.}
\tag{10}
\]

In fact this holds for every individual position pattern.

## Two outside singular coordinates

Fix a pattern in $C_{224}$, with outside singular positions $a,b$, half-weight charge-sixteen positions $j,\ell$, four $B_8$ positions, and three charge-eight vacua. Let $\Phi_8$ be this product of actual charge-eight indicators, and put $J_i=(1+Q_i)/2$ for the singular indicator on $A_{16,i}$.

On the support of $\Phi_8B_jB_\ell$, total singularity gives $q_a=q_b$. From (5), the outside singular indicator is congruent to $J_i+g_i$ modulo four. Therefore the selected count satisfies

\[
C\equiv D+R_a+R_b+Y\pmod4,
\tag{11}
\]

where all sums are over $L$ and

\[
\begin{aligned}
D&=\sum\Phi_8B_jB_\ell J_aJ_b,\\
R_a&=\sum\Phi_8B_jB_\ell g_a,&
R_b&=\sum\Phi_8B_jB_\ell g_b,\\
Y&=\sum\Phi_8B_jB_\ell g_ag_b.
\end{aligned}
\]

The other singular indicator may be removed in $R_a$ because $g_a\ne0$ forces $q_a=q_b=0$. Similarly $J_aJ_b=J_a$ on the relevant support. These uses of total singularity are necessary.

Write $F_4$ for the product of $H_8$ at the four indicated charge-eight positions. Direct Fourier transformation gives

\[
D=2^{-10}W+2^{-19}K,
\quad W=\sum\delta_a\delta_bh_jh_\ell F_4,
\quad K=\sum\delta_bQ_ah_jh_\ell F_4.
\tag{12}
\]

The common scalar before transforming $J_a$ is $32^{-3}2^{-4}16^{-2}512=2^{-18}$, and $\mathcal S_{16}J_a=256\delta_a+Q_a/2$, giving exactly (12).

The support of $W$ has dimension at least $71-36-4=31$. Multiplication of its summand by four puts it in $\mathcal F$, so $v_2(W)\ge14$. Likewise the support of $K$ has dimension at least $71-18-4=49$, and $v_2(K)\ge23$. Thus both terms in (12) are integral multiples of sixteen, proving $16\mid D$.

For the single-$g$ term, (4) gives

\[
R_a=2^{-14}U-2^{-19}V,
\quad U=\sum\delta_bB_ah_jh_\ell F_4,
\quad V=\sum\delta_bh_ah_jh_\ell F_4.
\tag{13}
\]

Both sums are supported on a subspace of dimension at least $71-18-6=47$. The integrands $128B_ah_jh_\ell F_4$ and $8h_ah_jh_\ell F_4$ belong to $\mathcal F$. Hence

\[
v_2(U)\ge\lceil47/2\rceil-7=17,
\qquad
v_2(V)\ge\lceil47/2\rceil-3=21.
\]

The two terms in (13) are integral multiples of eight and four respectively. This proves $4\mid R_a$, and the same holds for $R_b$. Equation (11) consequently reduces to the positionwise congruence

\[
\boxed{C\equiv Y\pmod4.}
\tag{14}
\]

Every quotient in (12)–(13) is justified before it is used modulo four.

## Exact quotient transfer

Let $Y(L)$ be the sum of $Y$ over all position choices in $C_{224}$, and define the integer-valued marginal

\[
F(L)=C_{046}(L)+Y(L).
\]

Equations (3), (10), and (14) give the universal reduction

\[
\dim V(L)_5\equiv F(L)\pmod4.
\tag{15}
\]

The two counts need not be individually divisible by four. Their combined predicate is supported where all four charge-sixteen coordinates belong to $E_i$, and it is invariant under each $P_i$ translation. This holds because both $B$ and $g$ have those properties. The charge-eight coordinates are unchanged by these translations.

Keep the fixed actual Witt splitting and put

\[
P=\bigoplus_{i=1}^4P_i,\qquad P^*=\bigoplus_{i=1}^4P_i^*,\qquad
\mathcal W=A_8^7\perp\bigoplus_{i=1}^4R_i.
\]

Here $\dim P=\dim P^*=8$, $\dim\mathcal W=126$, and the full module space has dimension 142. If $t=\dim(L\cap P)$, the pairing map from $L$ to $P^\vee$ has rank $8-t$. Thus $L\cap P^\perp$ has dimension $63+t$, and its image $\overline S$ in $\mathcal W$ has dimension 63, with kernel $L\cap P$. This image is maximal totally singular. Set

\[
L_0=\overline S\oplus P^*.
\tag{16}
\]

It is a maximal totally singular space of dimension 71 in the same original mixed module group. The actual module positivity and extension hypotheses of [Lam–Shimakura, Lemmas 3.3 and 3.6 and Table 3](https://arxiv.org/html/1010.5303) and [EMS Theorem 4.2](https://arxiv.org/html/1507.08142) give a strongly rational holomorphic extension $V(L_0)$. Its local transverse singular planes $P_i^*$ satisfy the established [transverse-plane theorem](transverse-plane.md), so

\[
12\mid\dim V(L_0)_5.
\]

Each element of $\overline S$ has exactly $2^t$ preimages in $L\cap P^\perp$, on which the marginal predicate is constant. Also $L_0\cap P^\perp=\overline S$. Hence

\[
F(L)=2^tF(L_0).
\tag{17}
\]

Apply (15) to both actual extensions. This yields $\dim V(L)_5\equiv2^t\dim V(L_0)_5\equiv0\pmod4$. The already proved framed divisor three proves (1). The comparison does not require equality of full characters, a conformal replacement, or an arbitrary orthogonal map lifting to a VOA automorphism.

## Coverage and check

The preceding [three-block theorem](three-block-charge120.md) gives Lin–Pei for $N\le3$. For $N=4$, even $n$ is covered by uniform mixed six-divisibility; $n=3$ is the [four-block charge-72 theorem](four-u16-extension.md); $n=5$ is (1); and odd $n\ge7$ has $N\le n-3$ and lies in the earlier [filtration range](mixed-block-filtration.md). The case $n=1,N=4$ is infeasible. This proves the full target for every feasible $N\le4$, without asserting a uniform stronger divisor twelve at even $n$.

The [companion check](four_block_charge120_check.py) verifies the complete ground-pattern list and residue reduction, all exact local Fourier transforms, both finite-difference certificates, the additional $\ell$ filtration, all three new Fourier formulas and their valuation bounds, and the actual plane invariance and singular partition on all local module labels. It does not sample maximal singular extension spaces. Run

```sh
uv run research/lin-pei-divisibility/work/four_block_charge120_check.py
```

The independent `u16_pair_review` agent passed the complete saved proof and inspected and ran the companion script. All five checks passed, including the 14,336 one-singular Fourier combinations, 61,440 two-singular combinations, and all 262,144 local labels. The reviewer separately rederived every Fourier scalar, support dimension, filtration loss, use of total singularity, quotient dimension, and the exact invariant-marginal comparison. It confirmed that the actual module and positive pointed-extension hypotheses previously checked from Lam–Shimakura and EMS apply unchanged at charge 120, that the comparison extension is in the universal scope of the reduction, and that the full $N\le4$ coverage list is complete. No substantive mathematical correction was required.
