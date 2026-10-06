# Dihedral physical whole-file review

**Verdict: PASS; no mathematical correction required.** Lacia independently read the whole saved [dihedral physical orbifold note](fusion-dihedral-physical-orbifold-gate-2026-10-06.md), including its final explicit bare-phase formulas (C1)–(C2). The actual action, reflection lattices, full quotient anomaly, six physical zero traces, holomorphic extension, coherent cyclic normalization, and character inclusion-exclusion are consistent for every $n\ge1$.

This is the final review of the combined physical argument. It makes no String-trivialization or spectral comparison claim.

## Spin action and conjugacy

The repeated complexification has determinant one because its reflection determinant is raised to $m=12n$. Its underlying real orientation is the required one: the sign relating the complex orientation to the two real copies is $-1$ per defining plane, and the even number $m$ of copies cancels it. The resulting special-unitary Spin lift is an actual homomorphism. The parity correction is $(-1)^{N/2}=(-1)^{12n}=1$, so it has the prescribed positive volume normalization.

Every other lift differs by a character of $D_8$. Its abelianization is $C_2^2$, so the four displayed choices exhaust the lifts, and every character kills parity. Positive volume acts trivially on the positive GSO extension while the scalar Spin kernel acts by the actual quantum involution. The three quotient operators therefore form the claimed faithful $C_2^2$ action on the whole VOA.

The stronger conjugacy statement is correct. A Clifford bivector $J$ for one original real defining plane is fixed under conjugation by the rotation and negated by the reflection. Thus conjugation by $J$ fixes the rotation lift and changes the reflection lift by the scalar $-1$. This changes $\delta$ without changing $\varepsilon$ on the actual Spin and VOA actions. It is not merely a discriminant-label symmetry.

## Reflection lattice and cyclic projection

The canonical reflection parameter is exactly $b=(0,1/2)^m$: adjusting its determinant winding contributes the even correction $(-1)^{m/2}=1$. The two canonical reflections are conjugate inside the actual special-unitary group. Their quantum alternatives are consequently the shifts written in (9).

The reflection minimum is $m/8=3n/2$ for either sign. Both old-label cosets have $m$ half-integral physical coordinates, giving norm bound $m/4$, and the parity of the minimizing half-coordinate signs can be selected without increasing that norm. Thus the bound is attained and the reflection types are zero for all positive $n$.

For $B=D_m\perp D_m$, the original glue is $00,vv,ss,cc$. Pairing the canonical shift $a_s=(\tfrac12(1^m),0)$ with these cosets gives fixed labels $00,ss$ and negative labels $vv,cc$, since $m/4=3n$ is integral. Its twisted energy modulo one is $3n/2+(a_s,\lambda)$, so the integral twisted part is exactly $a_s+L_{n\bmod2}$. Adding its labels gives

\[
\begin{array}{c|c|c}
 &n\text{ even}&n\text{ odd}\\\hline
\text{canonical branch}&00,ss,s0,0s&00,ss,cv,vc\\
\text{quantum alternative}&00,cc,c0,0c&00,cc,sv,vs.
\end{array}
\]

Each glue set is an isotropic subgroup of order four. With $\det B=16$, its extension is even unimodular. For even $n$, the first set is $D_m^+\perp D_m^+$. Simultaneously reversing one coordinate in each factor exchanges $s,c$, preserves the seed glue, and interchanges the two resulting lattices. It also sends the inner automorphism to its quantum alternative modulo an element of $L$, so the involutions are actually conjugate.

The fixed VOA is the fixed lattice VOA, and the Li integral-weight part is its indicated coset module. The even lattice supplies coherent products. The possible order-two scalar multiplication ambiguity is removed by rescaling the nontrivial summand, equivalently by $H^2(C_2,\mathbb C^\times)=0$. Thus these are the actual cyclic orbifolds used in the character formula.

## Exact scalar check

The main note consistently uses the positive-shift Li chart with physical momentum $\lambda+u$. The final added convention sentence is correct: this is initially the inverse twist, but all the bosonic actions are involutions and $2u\in L$, so $L+u=L-u$ and it is the same actual twisted module. Hence

\[
e^{2\pi iL_0^{\mathrm{tw}}}=e^{2\pi i u^2/2}Q_u,
\qquad Q_u e^\lambda=e^{2\pi i(u,\lambda)}e^\lambda,
\]

because the old lattice and oscillator conformal weights are integral. In the exact charts stated in (C2),

\[
\frac{a_\varepsilon^2}{2}=\frac{3(n+\varepsilon)}4,
\qquad
\frac{(b+\gamma e_1)^2}{2}=\frac{3n}{2}+\frac\gamma2.
\]

The second identity uses that $e_1$ has zero $b$-coordinate, as the final note explicitly says. It gives $\Phi_{b+\gamma e_1}=(-1)^{n+\gamma}Q_{b+\gamma e_1}$. The rotation formula is likewise correct. For the good rotation choice and either reflection sign, these operators square to one and their fixed spaces are precisely the integral conformal-weight spaces. Changing the lattice representative of a shift changes the bare old-label formula under the corresponding Li relabeling; it preserves the physical conformal operator and selected space.

The mixed-sector square (18) is also exact. With $d=wu-u$ and $wd=-d$, compatibility of the actual charged-state coefficients gives

\[
\epsilon_L(w\lambda,d)\eta_H(w\lambda+d)
=\eta_H(w\lambda)\eta_H(d)\epsilon_L(\lambda,wd).
\]

The coefficient of $(T_dH)^2e^\lambda$ therefore reduces to

\[
\eta_H(\lambda)\eta_H(w\lambda)\eta_H(d)
\epsilon_L(\lambda,wd)\epsilon_L(\lambda+wd,d)
=\eta_H(d)\epsilon_L(-d,d).
\]

Here $H^2=1$ gives the first coefficient product equal to one, and $wd=-d$ removes all remaining $\lambda$ dependence. The oscillator action returns to the identity because $w^2=1$. Thus $\kappa=\eta_H(d)\epsilon_L(-d,d)$, retaining the actual quantum factor in $\eta_H$.

## Trace, anomaly, and extension

The intertwiner $T_dH$ is an actual Li-module intertwiner, with its covariance proved by the displayed cocycle identity. In either chart $d$ is spinorial, and physical pair differences are always half-integral. Hence it has no fixed charge block. All six ordered independent-pair traces vanish on every finite conformal grade, for any scalar normalization and after integral-weight projection. This also checks the reflection-twisted directions directly.

The cyclic types are $(n+\varepsilon,0,0)$. The rank-two restriction map on $H^4(BC_2^2;\mathbb Z)$ is injective and gives precisely $(n+\varepsilon)(u^2+uv)$, independent of $\delta$. Thus the good choices exhaust the anomaly-free actions.

The actual extension route has all its hypotheses. Fixed-point regularity supplies a strongly rational fixed VOA; the chosen coherent anomaly trivialization gives the untwisted double with sixteen invertible simples; every nonvacuum simple has positive conformal weight. Positivity therefore identifies self-braiding with the physical conformal twist. The subgroup $(x,1)$ has integral grading and equals its orthogonal complement, so the positive simple-current theorem gives an actual strongly rational holomorphic extension of central charge $24n$. The source statements and the positivity-dependent ribbon step were independently checked in the [constituent review](fusion-review-dihedral-trace-and-extension-2026-10-06.md) and [independent extension review](walsh-review-dihedral-anomaly-extension-2026-10-06.md).

## Coherent normalization and character

In the chosen coherent trivialization, the centralizer character on $M_{(x,\chi)}$ evaluates the self-insertion as $\chi(x)$. The preceding positive self-braiding calculation gives the same value for $e^{2\pi iL_0}$. Since all these summands occur in the actual twisted module, the two operators agree there. Thus the cyclic restrictions use the integral-weight projection simultaneously; the argument has not chosen unrelated cyclic signs.

The three cyclic squares contain twelve pairs with the identity pair counted three times, and their union has ten pairs. After the six other quotient pairs have zero trace, the total quotient sum is the sum of the three cyclic sums minus twice the seed character. Division by four gives exactly

\[
Z_W=\frac{Z_{L_{3n}}+2Z_{P_n}-Z_{D_{24n}^+}}2.
\]

The nontrivial class of $H^2(A,U(1))$ changes the centralizer phases by its alternating commutator, which is $-1$ exactly on the six independent ordered pairs. Their vanishing makes this character independent of the coherent-trivialization class. The note correctly refrains from inferring isomorphism of the extension algebras.

At $n=1$, the reflection glue adds no root: its three nonzero cosets have minimum squared norms $6,4,4$. Therefore its weight-one dimension is $24+528=552$ and its character is $j-192$. Substituting the frozen quartic character $j-120$ and seed character $j+384$ gives $j-444$, with $300$ currents, as stated.

Every substantive assertion in the final combined physical note passes this read. The global String and spectral boundary remains intact.

The existing independent reviewer also completed a final narrow read of the reflection glue, formulas (C1)–(C2), coherent self-insertion, character inclusion-exclusion, and the $n=1$ check, reporting PASS with no correction. That review is complete, with no further descendant or investigation active.
