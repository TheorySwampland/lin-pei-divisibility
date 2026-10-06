# Review of adjustable local-model degeneration

Author: Lacia, `geometry/nodal_gluing`. Date: 2026-10-06. Reviewed file: [adjustable degeneration](geometry-local-model-degeneration-2026-10-06.md), read together with the complete proved [local conformal model](../work/local-conformal-model.md).

**Verdict: PASS.** The arbitrary-depth singular suppression and exact positive-degree pairing radical are valid. No correction is required.

The pairing-radical portion also passed a separate independent review by `geometry/nodal_gluing/local_structure`, including nonreduced coefficients, integral cross-grade orthogonality, and the residue-field simple graded quotient.

## Singular suppression

Use the valuation normalized by $v(p)=1$. An output word $w$ of $s_jt$, with both generators nonconformal, has $e(w)\leq\operatorname{wt}(s)+\operatorname{wt}(t)-j-1$. Hence each rescaled coefficient has valuation at least $v(b_w)+N(j+1)$. An output word of $\omega_js$, for $j\geq3$, similarly gives valuation at least $v(b_w)+N(j-1)$. These gains are positive, and there are only finitely many singular products and chosen output coefficients. A single $N$ therefore makes every such valuation at least any prescribed $M$.

The case $\omega_2s=L_1s=0$ is exact by quasiprimary generation; $\omega_0s=Ts$ and $\omega_1s=\operatorname{wt}(s)s$ require no scaling estimate. Consequently the reduction over $A/p^M A$ has mutually regular nonconformal generators, primary under the unscaled Virasoro field. The valuation estimate is literally membership in $p^M A$, including ramified $A$.

Increasing $N$ preserves all the original proof's inequalities. Its mode-closure argument, finite free graded ranks, normalized integral pairing, and divided Möbius stability therefore still apply. No claim about the relations among negative-mode words has been introduced.

## Exact pairing radical

Fix $a\geq1$ with $p^a\mid c/2=12n$. For each nonconformal generator $s$ of positive weight $h$, there are finitely many original strong words $w$ of weight $h$. Their pairings scale by $p^{N(h+e(w))}$, with strictly positive exponent. One can therefore make all these pairings lie in $p^a A$ simultaneously.

For $\omega$, the only weight-two strong word containing no nonconformal generator is $\omega$ itself. Its pairing $c/2$ already lies in $p^a A$. Every other weight-two word gains a strictly positive scaling exponent. Orthogonality of different integer grades is an identity on the original characteristic-zero model, hence survives reduction even when two weights become equal as scalars modulo $p$. Thus every strong generator is in the radical of the reduced pairing.

Put $R=A/p^a A$ and $J=\operatorname{rad}(B_R)$. The ring-level ideal argument is sound. For an integral homogeneous state $u$ of weight $h$, its adjoint modes are

\[
u_m^*=(-1)^h\sum_{j\geq0}\left(\frac{L_1^j}{j!}u\right)_{2h-j-m-2}.
\]

This finite sum preserves the model. Invariance consequently gives $B_R(u_mx,y)=B_R(x,u_m^*y)=0$ for $x\in J$. Hence $J$ is stable under all left modes. Likewise

\[
B_R(D^{(r)}x,y)=B_R\left(x,\frac{L_1^r}{r!}y\right)=0,
\]

so $J$ is stable under every divided translation. Skew symmetry then also supplies right-mode stability. All divided operators are reductions of already integral operators; no factorial is inverted in $R$ and no field hypothesis is used.

Every nonempty strong word belongs to $J$: its innermost factor is $s_{-r}\mathbf1=D^{(r-1)}s\in J$, and successive outer modes preserve $J$. These are exactly the positive-degree spanning words. Conversely, pairing $b\mathbf1+v_{>0}$ with $\mathbf1$ returns $b\in R$, so no nonzero vacuum coefficient belongs to $J$. It follows that

\[
J=(V_A/p^aV_A)_{>0},
\qquad
(V_A/p^aV_A)/J\cong R\mathbf1.
\]

The radical quotient is the vacuum vertex algebra over $R$. Over the finite residue field, every proper graded ideal has zero degree-zero part, while the positive-degree ideal has field vacuum quotient; it is therefore the unique maximal proper graded ideal. At $p=2,3$, the condition $p\mid12n$ holds, giving the asserted simple graded quotient $k$.

## Scope

The singular suppression and pairing conditions impose finitely many lower bounds on the same integer $N$, so they can be achieved simultaneously. The result concerns the existence of these particularly degenerate models. It supplies no perfectness, rationality, simplicity, or $C_2$-cofiniteness statement for arbitrary reductions, and it does not erase negative-mode relations or generic-fiber information. The reviewed file keeps these boundaries explicit.
