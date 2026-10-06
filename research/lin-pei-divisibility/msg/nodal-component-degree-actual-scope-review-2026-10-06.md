# Component degree actual-scope review

Reviewer: Lacia, `geometry/nodal_gluing`. Date: 2026-10-06. **Verdict: PASS, including the stronger cusp-degree appendix.** The [component-degree candidate](root-component-coset-degree-2026-10-06.md) gives the sufficient condition $r+d_{\max}<24m$ for the actual order-eight orbifold divisor. This review supplies the complete hypothesis and transfer chain, independently checks the strengthened component filtration, and confirms the Niemeier-sum consequence for every actual paired factor $P_0$. The frozen proofs are read-only inputs, not numerical tests to rerun.

## Actual hypothesis

Retain all hypotheses of the [ordinary even fourth-residue theorem](../work/order-eight-even-fourth-residue.md):

* $L$ is positive definite even unimodular of rank $24n$, with $n>0$ odd.
* $g=\widehat\nu e^{2\pi i h_0}$ has actual order eight and type zero; $\widehat\nu$ is a standard lift, $\nu$ has order eight, and $h$ is fixed by $\nu$.
* $K=L^\nu\ne0$ and $N=L\cap\ker(\nu+1)$ both have full bilinear pairing content eight. The rational eigenvalue multiplicities are $(r,r,s,s,u,u,u,u)$, with $r=\operatorname{rank}K>0$.
* With $F=L^{\nu^2}$, $Q=L^{\nu^4}$, and $A=L\cap\ker(\nu^2+1)$, one has $e=\log_2|Q^*/Q|-4r=0$, scalar fourth-twisted defect $D_4=1$, and even fixed form $K/\sqrt8$.

The established structure gives $F=2P_F$, with $P_F$ positive definite even unimodular of rank $2r$. Add the actual global isometry

\[
(P_F,\sigma)\cong(P_0\perp P_0,\mathrm{swap}),
\tag{1}
\]

where $P_0$ is any positive definite even unimodular lattice. Its rank equals $r$, not $2r$. In particular $8\mid r$.

The actual lattice

\[
J=A+2A^*,\qquad \operatorname{rank}J=24m,
\qquad m=n-r/4>0
\tag{2}
\]

is even unimodular and has the actual isometry $\iota=\nu|_J$ satisfying $\iota^2=-1$. Since $r/4$ is even, $m$ is odd. The [finite coupling](2026-10-06-even-fourth-finite-coupling.md) supplies the equivariant quadratic embedding

\[
f:(P_0/2P_0)\perp(P_0/2P_0)
\xrightarrow{\sim} E_1\perp E_2\subset J/2J.
\tag{3}
\]

The dimension bound gives $2r\leq24m$. Equality $r=12m$ is impossible because $8\mid r$ and $m$ is odd, so

\[
r<12m.
\tag{4}
\]

Assume in addition the actual orthogonal lattice decomposition

\[
J=J_1\perp\cdots\perp J_h,
\qquad d_i=\operatorname{rank}J_i>0,
\qquad d_{\max}=\max_i d_i,
\tag{5}
\]

where each $J_i$ is even unimodular, and assume $r+d_{\max}<24m$. Positivity of each component follows from positivity of $J$. Neither (5) nor the proof below requires $\iota$ to preserve any component or permute the displayed components.

## Integral component filtration

For a positive definite even unimodular lattice $X$ of rank $d$, let $\theta^X_a$ be the full theta series of the single coset $a+2X$. The established scalar modularity and integral triangular $C,B$ basis give, for $a\ne0$,

\[
\frac{\theta^X_a}{2}
=\sum_{j=1}^{d/4}u_{a,j}C^{d/4-j}B^j,
\qquad u_{a,j}\in\mathbb Z.
\tag{6}
\]

Antipodal pairing justifies division by two, and positivity eliminates a constant term. The norm parity retains only $j\equiv q_X(a)\pmod2$. The zero coset is

\[
\theta^X_0=\Theta_X(4\tau)
\equiv C^{d/4}\pmod2.
\tag{7}
\]

For (7), its positive coefficients are even and its constant is one. Since $C\equiv1\pmod2$, subtraction of $C^{d/4}$ has all coefficients even. Triangular coefficient extraction then makes every coordinate of this difference even in the fixed-weight integral basis. Thus (7) is a polynomial congruence in that basis, not just an informal replacement of two series of different weights.

The stronger appendix sharpens the modulo-two $B$-degree in (6) to

\[
\deg_B(\theta^X_a/2\bmod2)\leq\lfloor d/6\rfloor.
\tag{7a}
\]

For completeness, put $d=8k$, $\beta_a=\theta^X_a/2$, $q'=e^{2\pi i\tau/4}$, $C'=C(\tau/4)$, and $B'=B(\tau/4)$. Its exact Poisson normalization is

\[
2^{d+1}(\beta_a|S)
=\sum_{y\in X}(-1)^{b(a,\bar y)}q'^{y^2/2}
\in1+2q'\mathbb Z[[q']].
\tag{7b}
\]

The factor is $2^{-d}$ for the original coset, followed by one half for $\beta_a$; the phase $(-i)^{d/2}=1$ because $8\mid d$. With $K_0=C^2-64B^2$ and the frozen cusp coordinate $z$, use the even basis $B^{2j}K_0^{k-j}$ for $1\leq j\leq k$ or the odd basis $CB^{2j+1}K_0^{k-1-j}$ for $0\leq j\leq k-1$. Divide (7b) by the respective integral units

\[
(C'-8B')^{2k},\qquad
(C'+24B')(C'-8B')^{2k-1}.
\]

Both units are one modulo eight. The monic integral coordinate $z=q'+O(q'^2)$ then makes the transformed constant one and every positive-index coefficient even. The exact coefficients are respectively

\[
2^{12t-4k+1}c_{k-t},\qquad
2^{12t-4k+4}c_{k-1-t}.
\tag{7c}
\]

For positive $t$, an odd original coefficient is therefore possible only if $t\geq\lceil k/3\rceil$. In the first case the constant coefficient forces $c_k=2^{4k-1}$, which is even. In the second case it forces $c_{k-1}=2^{4k-4}$, which is even for $k>1$; the exceptional $k=1$ term has degree one. The other bounds are $2\lfloor2k/3\rfloor$ in the even case and $2\lfloor2k/3\rfloor-1$ in the odd case. They are at most $\lfloor4k/3\rfloor=\lfloor d/6\rfloor$, with the degree-one exception also satisfying this bound. The $K_0$-to-$C,B$ transitions are the identity modulo two, proving (7a). When no coefficient can survive, the reduced form is zero and satisfies the bound as well.

Use the exact weighted form of the [frozen general-exchange theorem](2026-10-06-dyadic-general-swap-weighted-gate.md):

\[
\beta
=\sum_{a\ne0}
\frac{\theta^{P_0}_a}{2}
\frac{\vartheta_{J,f(a,0)}}2,
\qquad \operatorname{wt}\beta=r/2+12m.
\tag{8}
\]

The label $f(a,0)$ specifies a full class in $J/2J$, including zero in the complementary $H$-space. It is nonzero because $f$ is injective and $a\ne0$. Under the actual decomposition (5), write this label as $(b_1,\ldots,b_h)$. The full theta series factors exactly:

\[
\vartheta_{J,f(a,0)}=\prod_i\theta^{J_i}_{b_i}.
\tag{9}
\]

If at least two $b_i$ are nonzero, the right side has a factor four. Its quotient by two in (8) is therefore even, so the whole summand vanishes modulo two.

If precisely one component $b_i$ is nonzero, (7a) applies to that component and to $P_0$, while (7) applies to every other component. The surviving summand has $B$-degree at most

\[
\lfloor r/6\rfloor+\lfloor d_i/6\rfloor
\leq\left\lfloor\frac{r+d_{\max}}6\right\rfloor<4m.
\tag{10}
\]

Its total homogeneous $C,B$ degree is always $r/4+6m$, as is the degree of every other term in (8). Therefore summing gives zero modulo two for the coefficient of

\[
C^{r/4+2m}B^{4m}.
\tag{11}
\]

This is the coefficient denoted $b_{4m}$ in the frozen weighted gate. No uniformity of the nonzero $P_0$ coset series, alignment of the finite embedding with (5), or action on the components was used. The original fourvolution is used by the established weighted reduction; (9)–(10) use only the separate lattice decomposition.

## Return to the actual orbifold

Define the integer critical difference

\[
\mathcal D
=\operatorname{CT}\left[
\eta^{-24m}(\Theta_{Q^*}-\Theta_J)
\right].
\tag{12}
\]

The frozen general-exchange theorem proves

\[
\mathcal D\in8\mathbb Z,
\qquad \mathcal D/8\equiv b_{4m}\pmod2.
\tag{13}
\]

In particular it already disposes of the pure $P_0^2$ contribution using (4); the component argument is not silently dropping that term. Equations (10)–(13) imply $16\mid\mathcal D$.

Here is the complete passage from this divisor to the original VOA. Let $L_c,g_c,W_c$ be the actual [even companion](../work/order-eight-even-companion.md), and put $W=V_L^{\operatorname{orb}(g)}$. The companion retains $Q$, its action, and hence $A$ and $J$; it preserves the required actual order, type, fixed shift, and all ordinary-residue hypotheses. Its critical comparison gives

\[
\dim W_n\equiv\dim(W_c)_n\pmod{12}.
\tag{14}
\]

For each ordinary even unimodular lattice $X$ in the residue theorem, let $C_X=\operatorname{CT}(E_2Z_X)$. Each $C_X$ is divisible by $24$. The frozen [dual-theta reformulation](2026-10-06-arithmetic-even-dual-theta-gate.md) gives

\[
C_{L_c}+C_J\equiv-\mathcal D\pmod{16}.
\tag{15}
\]

Applying the ordinary-residue equivalence to the actual companion, and using $\operatorname{lcm}(16,24)=48$, yields the exact chain

\[
\begin{aligned}
16\mid\mathcal D
&\Longleftrightarrow 16\mid C_{L_c}+C_J\\
&\Longleftrightarrow 48\mid C_{L_c}+C_J\\
&\Longleftrightarrow 12\mid\dim(W_c)_n\\
&\Longleftrightarrow 12\mid\dim W_n.
\end{aligned}
\tag{16}
\]

Thus the component bound proves the divisor for the original canonical order-eight orbifold, with no new companion-divisor assumption. One could also express the ordinary residue using the polynomial constants, but no replacement of those constants by an unproved seed-dimension congruence is needed here.

## Complete decomposed-family consequence

If the supplied decomposition satisfies $d_{\max}\leq12m$, then (4) gives

\[
r+d_{\max}<24m.
\tag{17}
\]

This closes every actual paired-factor case with such a decomposition, for arbitrary positive definite even unimodular $P_0$.

If the actual $J$ is an orthogonal sum of Niemeier lattices, including the rootless one if it occurs, each supplied component has rank $24$. For every odd $m\geq3$, one has $24\leq12m$, so (17) applies for every actual allowed $r$ and $P_0$.

The remaining positive odd value is $m=1$. Then (4) and $8\mid r$ force $r=8$. The already proved [fixed-rank-eight theorem](../work/order-eight-even-rank-eight.md) supplies the desired divisor, without any decomposition hypothesis on $J$. This is a separate established input; the new strict component inequality is not asserted in that case. Together, the two arguments close the Niemeier-sum family for **every allowed $m$ and every actual paired factor $P_0$**.

In particular, for $P_0=D_{16}^{+}$ one has $r=16$ and $n=m+4$. The established positivity, oddness, and (4) already imply odd $m\geq3$. Thus a Niemeier decomposition gives

\[
d_{\max}=24,\qquad r+d_{\max}=40<72\leq24m.
\tag{18}
\]

Every allowed $m$ in this decomposed $D_{16}^{+}$ family satisfies the strict bound directly. The result imposes no additional restriction on the actual finite coupling or the relation of $\iota$ to the Niemeier decomposition.

The conclusion is conditional on the complete actual order-eight hypotheses, the global swapped pair (1), and the stated actual decomposition. It does not assert that every $J$ admits a qualifying decomposition, that every finite coupling is realizable, or that the undecomposed $D_{16}^{+}$ pair is now settled. The original weaker condition $r+d_{\max}<16m$ follows already from (6), but the independently checked cusp argument proves the stronger final condition.

## Review

The reviewer read the complete candidate including its stronger appendix, general weighted gate, ordinary residue, exact finite coupling, dual-theta reformulation, even companion proof, and fixed-rank-eight theorem, independently derived the component and transfer arguments above, and freshly read the entire assembled review. A separate child independently confirmed the actual companion chain, rank identification, strict bound (4), absence of any component-invariance requirement, and the full strengthened Niemeier-sum scope including the $m=1$ case. No numerical coefficient inventory, frozen-file edit, canonical update, or commit was performed. The strengthened candidate needs no mathematical correction.
