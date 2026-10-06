# D16 pair cusp prospect

This is a new candidate, not an established theorem. It is governed by the full [entry](../ENTRY.md). The [exceptional-factor theorem](../work/order-eight-even-exceptional-factor.md) is complete and frozen. The arithmetic branch is separately deriving a general paired-factor reduction; this note isolates the first nonexceptional factor and proposes a sharper finite Fourier calculation.

## Actual scope

Retain all hypotheses of the [ordinary even residue](../work/order-eight-even-fourth-residue.md), and add the global hypothesis

\[
(P_F,\sigma)\cong(U\perp U,\mathrm{swap}),\qquad U=D_{16}^{+}.
\]

Thus the fixed rank is $r=16$, $n=m+4$, and $m$ is positive odd with $16\le12m$, hence $m\ge3$. The actual rank-$24m$ even unimodular lattice $J$ has a fourvolution $\iota$, and its finite quadratic space is

\[
J/2J=H\perp E_1\perp E_2,
\]

where $E_1,E_2\cong U/2U$ are plus sixteen-spaces exchanged by $\bar\iota$. The original exact dual graph is retained. The target is sixteen-divisibility of $\mathcal D=\operatorname{CT}\eta^{-24m}(\Theta_{Q^*}-\Theta_J)$.

## Candidate coset formula

Use the frozen series $B=\vartheta_2(2\tau)^4/16$, $C=\vartheta_3(2\tau)^4-8B$, and $\mathcal A=CB$. For the full coset series $\theta_a$ of $a+2U$, a weight-eight level-four calculation is expected to give

\[
\begin{aligned}
q(a)=1:&\quad \theta_a=j_1(a)C^3B+(32-64j_1(a))CB^3,\\
q(a)=0,\ a\ne0:&\quad \theta_a=j_2(a)C^2B^2+(256-64j_2(a))B^4.
\end{aligned}
\]

Here $j_k$ counts norm $2k$ vectors in the coset, and $\theta_0=E_4(4\tau)^2$. These coefficients need an independent proof using modularity, triangularity, and the opposite-cusp constant; they are not to be accepted from finite agreement.

The candidate low-shell classification is as follows. Anisotropic root cosets have $j_1=2$ and there are $240$ of them; the other anisotropic classes have $j_1=0$. Among nonzero singular classes, the class $v=[2e_1]$ has $j_2=32$, integer classes represented by four-coordinate sign vectors have $j_2=8$, and the $16384$ half-integral classes with $b(v,a)=1$ have $j_2=2$. Other singular classes have $j_2=0$. In particular the last collection is intrinsically

\[
S=\{a:q(a)=0,\ b(v,a)=1\}.
\]

Since $C^2\equiv1\pmod{16}$, the only relevant single-label terms would then be the root classes with series $2\mathcal A$, the half-integral singular classes with series $2B^2$, and the integer norm-four classes with series $8B^2$.

## Candidate contraction

Define $F_R$ and $F_S$ by summing the actual $J$ coset series over these two label sets in $E_1$, with all other components zero. All nonzero coset series of $U$ have even coefficients. For two nonzero labels, the fourvolution exchanges the labels, preserving their product theta weight; the momentum union is zero-free with four-element orbits. Its total contribution therefore vanishes modulo sixteen. The two choices of one nonzero factor are paired, and integer norm-four single labels have coefficient $2\cdot8=16$. The anticipated exact congruence is

\[
\Theta_{Q^*}-\Theta_J
\equiv4\mathcal A(\tau/4)F_R(\tau/4)
+4B(\tau/4)^2F_S(\tau/4)\pmod{16}.
\]

The zero-label term uses $E_4^4\equiv1\pmod{16}$. Each $F$ is even by antipodal pairing. If $\beta_R=F_R/2$ and $\beta_S=F_S/2$ are expanded in the integral $C,B$ basis of weight $12m$, the proposed remaining parity is

\[
b_{R,4m-1}+b_{S,4m-2}\pmod2.
\]

No cancellation of this sum is yet claimed. The differing odd/even basis support is essential.

## Fourier direction

Finite quadratic Fourier transformation of $S$ should be

\[
\sum_{a\in S}(-1)^{b(a,y)}
=16384(\delta_{y,0}-\delta_{y,v})
+128(-1)^{q(y)}\mathbf1_{b(v,y)=1}.
\]

The root-set transform is half the character sum over the 480 roots of $D_{16}$. For an integer representative $y$, it equals $(\sum_i(-1)^{y_i})^2-16$; for a half-integer representative the two signs for each coordinate pair cancel, so it is zero. These formulas also need checking under representative changes by $2U$.

The task is to establish or refute the coset and contraction formulas, then determine whether their combined signed opposite-cusp series has a congruence strong enough to force the displayed critical parity for every allowed $m$. Preserve any exact obstruction if it fails. A scalar perturbation is not an actual VOA counterexample. Do not assert that every $P_F$ admits the paired decomposition. Do not rerun frozen checks or modify canonical status/result files.
