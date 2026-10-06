# Component degree candidate

This new elementary candidate uses the frozen [general exchanged-factor reduction](2026-10-06-dyadic-general-swap-weighted-gate.md). It may close a broad class with a decomposable actual fourvolution lattice $J$, including the entire specified $D_{16}^{+}$ pair when $J$ is an orthogonal sum of Niemeier lattices. It has not yet received independent review. The full [entry](../ENTRY.md) governs the task.

## Hypothesis

Retain every hypothesis of the ordinary even order-eight residue, and assume the actual global pair

\[
(P_F,\sigma)\cong(P_0\perp P_0,\mathrm{swap}),
\qquad \operatorname{rank}P_0=r>0.
\]

The frozen reduction gives an actual even unimodular rank-$24m$ lattice $J$ with fourvolution, $m>0$ odd and $r<12m$, and an exchanged finite orthogonal pair $E_1,E_2\cong P_0/2P_0$ inside $J/2J$. Add an actual orthogonal decomposition

\[
J=J_1\perp\cdots\perp J_h,
\qquad d_i=\operatorname{rank}J_i>0,
\qquad d_{\max}=\max_i d_i,
\tag{1}
\]

where every $J_i$ is even unimodular, and suppose

\[
\boxed{r+d_{\max}<16m.}
\tag{2}
\]

No preservation of the individual $J_i$ by the fourvolution is assumed or needed in the proposed argument.

## Degree filtration

Write $\theta^X_a$ for the full theta series of $a+2X$, and use the frozen weight-two forms $C,B$. For an even unimodular lattice $X$ of rank $d$ and a nonzero label $a$, the scalar coset theta series has weight $d/2$ on $\Gamma_0(4)$ and is even by antipodal pairing. Its integral triangular expansion therefore is

\[
\theta^X_a/2=\sum_{j=1}^{d/4}u_j C^{d/4-j}B^j,
\qquad u_j\in\mathbb Z.
\tag{3}
\]

The norm parity permits only $j\equiv q(a)\pmod2$. The zero label is $\theta^X_0=\Theta_X(4\tau)$. It has constant one and even positive coefficients, so uniqueness of the integral basis gives

\[
\theta^X_0\equiv C^{d/4}\pmod2.
\tag{4}
\]

The frozen weighted form is

\[
\beta=\frac14\sum_{a\in P_0/2P_0,\ a\ne0}
\theta^{P_0}_a\,\vartheta_{J,f(a,0)}
=\sum_{a\ne0}\frac{\theta^{P_0}_a}{2}
\frac{\vartheta_{J,f(a,0)}}2.
\tag{5}
\]

All quotients are integral. Decompose $f(a,0)$ into its components in $J_i/2J_i$. If at least two components are nonzero, the product theta series $\vartheta_{J,f(a,0)}$ is divisible by four and this summand of (5) vanishes modulo two. The remaining nonzero labels have exactly one nonzero component, say in $J_i$. For such a term, (3) applies to that component and to $P_0$, while (4) applies to every zero component. Its expansion modulo two has $B$-degree at most

\[
\frac{r+d_i}{4}\le\frac{r+d_{\max}}4<4m.
\tag{6}
\]

Every term has the same total modular weight, so these are polynomial congruences in the fixed integral $C,B$ basis, not comparisons between different weights. Summing gives zero coefficient of $B^{4m}$ in $\beta\bmod2$.

The frozen general-exchange theorem identifies precisely that coefficient with $\mathcal D/8\bmod2$, where $\mathcal D=\operatorname{CT}\eta^{-24m}(\Theta_{Q^*}-\Theta_J)$. Thus (2) should imply $16\mid\mathcal D$ and hence

\[
12\mid\dim(V_L^{\operatorname{orb}(g)})_n.
\tag{7}
\]

## D16 consequence and scope

For the frozen $D_{16}^{+}$ paired case, $r=16$ and every allowed $m$ is odd and at least three. If the actual $J$ is an orthogonal sum of Niemeier lattices, then $d_{\max}=24$ and $16+24=40<16m$. Thus (7) would hold for every allowed parameter in that explicitly decomposed family, with no restriction on the actual finite coupling or how the fourvolution acts relative to the decomposition.

More generally the criterion only requires the bound (2), and allows an arbitrary positive even unimodular $P_0$. It makes no decomposition claim about an arbitrary $J$ or $P_F$. For the singular-family formulation of the $D_{16}^{+}$ gate, the same argument removes every multi-component label modulo two and bounds the remaining $B$-degree by $d_{\max}/4<4m-2$ when $d_{\max}=24$. This agrees with the proposed full weighted argument but is not needed as a separate proof.

The geometry branch is asked to verify the modular-basis integrality and component filtration independently, obtain a whole saved-file review, and if valid save a formal theorem with the complete actual order-eight hypotheses. Do not rerun frozen numerical checks. A failure should be traced to a precise step rather than replaced by finite evidence.

## Stronger cusp degree candidate

There appears to be a stronger universal degree bound for each single nonzero coset that improves (2) to $r+d_{\max}<24m$. This additional argument is also awaiting independent review.

For an even unimodular $X$ of rank $d=8k$, put $\beta_a=\theta^X_a/2$ for $a\ne0$. Poisson summation gives

\[
\mathcal R_a:=2^{d+1}(\beta_a|S)
=\sum_{y\in X}(-1)^{b(a,\bar y)}q'^{y^2/2}
\in1+2q'\mathbb Z[[q']].
\tag{8}
\]

Use $K_0=C^2-64B^2$ and the frozen cusp coordinate $z=B'(C'+8B')/(C'-8B')^2$. If $q(a)=0$, write

\[
\beta_a=\sum_{j=1}^{k}c_j B^{2j}K_0^{k-j}.
\]

After dividing (8) by $(C'-8B')^{2k}$, the coefficient of $z^t$, where $t=k-j$, is $2^{12t-4k+1}c_{k-t}$. Its constant equals one, and all its positive coefficients are even integers, by integral triangular coordinate inversion. Thus $c_j$ is even unless $t\ge\lceil k/3\rceil$; the constant-index case is also even since its multiplier is $2^{1-4k}$. Modulo two the $B$-degree is at most $2\lfloor2k/3\rfloor$.

If $q(a)=1$, write

\[
\beta_a=\sum_{j=0}^{k-1}c_j CB^{2j+1}K_0^{k-1-j}.
\]

Dividing (8) by $(C'+24B')(C'-8B')^{2k-1}$ gives coefficient $2^{12t-4k+4}c_{k-1-t}$. For $k>1$, the constant-index coefficient again forces an even original coefficient, and the positive-index evenness permits an odd $c_j$ only for $t\ge\lceil k/3\rceil$. The maximum $B$-degree is then $2\lfloor2k/3\rfloor-1$. For $k=1$, the constant-index exception is the familiar $E_8$ anisotropic series $CB$ of degree one. These bounds in all cases imply

\[
\boxed{\deg_B(\theta^X_a/2\bmod2)\le\lfloor d/6\rfloor.}
\tag{9}
\]

The changes from the $K_0$ basis to the homogeneous $C,B$ basis have off-diagonal coefficients divisible by sixty-four, so these are the same modulo-two degree bounds. If (9) passes independent review, the single-component contribution in (5) has degree at most $\lfloor r/6\rfloor+\lfloor d_i/6\rfloor$. Hence the stronger sufficient condition is

\[
\boxed{r+d_{\max}<24m.}
\tag{10}
\]

In particular, since the actual branch has $r<12m$, every orthogonal decomposition with $d_{\max}\le12m$ would satisfy (10). This would cover every paired-factor case whose $J$ components have rank at most half the total rank, without assuming those components are preserved by the action. Check all normalization exponents and the exceptional rank-eight odd case before using this strengthening.
