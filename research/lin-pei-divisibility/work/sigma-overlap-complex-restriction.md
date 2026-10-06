# Complex description on the overlap subgroup

Status: proved reduction for the [sigma/Clifford reference comparison](framed-sigma-comparison.md), now completed using this theorem. A fixed normalized Spin lift and a fixed String structure admit complex descriptions on every subgroup needed for the three-input overlap law. This restriction theorem alone does not prove that law for the sigma character.

## Statement

Let $D\subset\mathbb F_2^r$ be a triply-even binary code containing the all-one word $t$, with $16\mid r$. Give its coordinate-sign representation $\rho_D$ the ordered real orientation. Its Spin lifts exist, as proved in the [topological construction](tmf-k2-character-obstruction.md). Fix one for which $t$ lifts to the positive Clifford volume element $\omega$, and fix a String structure $\ell$ on this Spin bundle.

For every $K\le D$ containing $t$ with $\dim K\le4$, there is an equivariant complex structure on $\rho_D|_K$ with the following properties:

* Its complex orientation is the fixed real orientation.
* Its complex representation takes values in $SU(r/2)$, and its induced Spin lift is the restriction of the fixed one.
* It admits a $BU\langle6\rangle$ structure whose realification is the restriction $\ell|_{BK}$.

The complex structures need not agree on intersections. The underlying Spin and String structures are restrictions of the same globally fixed data.

## Character multiplicity

The occurring characters of $K$ lie in the affine space $P_K=\{p:p(t)=1\}$, of dimension $d=\dim K-1\le3$. Let $m$ be their integer multiplicity vector. By the Walsh formulation of the [virtual representation lemma](framed-sigma-phase-gap.md),

\[
H_dm\in16\mathbb Z^{2^d}.
\]

Since $H_d^{-1}=2^{-d}H_d$, every entry of $m$ is divisible by $2^{4-d}$, hence is even. Pair equal real characters into two-planes and choose complex structures on them. Reversing one plane if needed makes the complex orientation agree with the fixed real orientation.

Write $p_1,\ldots,p_N$ for the resulting complex sign characters, including multiplicity, where $N=r/2$. Every $v\in K$ is negative on $|v|/2$ complex lines. This number is divisible by four, so the complex determinant is one.

## Fixed Spin lift

Write $E_j=e_{2j-1}e_{2j}$ for the oriented Clifford bivector of the $j$th plane. Then $E_j^2=-1$, and the bivectors commute. The Spin lift induced from the $SU(N)$ representation is

\[
s_J(v)=\prod_{p_j(v)=1}E_j.
\tag{1}
\]

To verify the sign, let $k_v=|v|/2$. A determinant-one torus path to a sign matrix with $k_v$ negative entries gives $(-1)^{k_v/2}$ times the indicated product: assign angle $\pi$ to each negative entry, then subtract $2\pi(k_v/2)$ from one angle so that the sum of all angles is zero. Here $4\mid k_v$, so the correction is one.

The formula is multiplicative. Its product correction is $(-1)^{|v\cap w|/2}$, which equals one since real pair intersections are divisible by four. Also

\[
s_J(t)=\prod_jE_j=\omega.
\]

Reversing the complex structure on a plane replaces its bivector by its negative and twists (1) by that plane's character. An even number of reversals preserves the fixed real orientation.

The occurring coordinate characters span $K^*$, since the sign representation of the code, and hence its restriction, is faithful. As each occurring $p$ satisfies $p(t)=1$, their even sums are exactly the characters $\chi$ with $\chi(t)=0$. Every two Spin splittings with value $\omega$ on $t$ differ by such a character. Reversing an appropriate even set of planes therefore makes (1) equal the prescribed restricted Spin splitting.

The initial global normalization is available: the volume element has order two because $16\mid r$, any lift of $t$ is $\pm\omega$, and twisting a Spin splitting by a character nonzero on $t$ exchanges these two choices.

## Fixed String structure

For the now matched Spin bundle, realification of an $SU$ bundle satisfies $\lambda=-c_2$. The already proved vanishing of $\lambda(\rho_D)$ therefore gives $c_2=0$. The homotopy fibres defining the complex $c_2$ trivialization and the real $\lambda$ trivialization are both $K(\mathbb Z,3)$; realification acts by degree minus one on these fibres. Thus it induces a bijection of the $H^3(BK;\mathbb Z)$ torsors of lifts over these fixed underlying bundles. Choose the complex lift mapping to the prescribed $\ell|_{BK}$.

This uses the standard realification comparison already stated and reviewed in the topological construction. The Spin matching is performed before applying it; an unrelated complex structure with a different Spin lift would not suffice.

## Scope of the reduction

The Clifford overlap correction involves three codewords,

\[
f_{\beta,\delta}(u)
=E(\beta u,\delta u)+\frac{|\beta\delta u|}{2}\pmod2.
\]

Its relevant subgroup is $\langle t,\beta,\delta,u\rangle$, of rank at most four. Every restriction of a fixed normalized String choice to this subgroup therefore has the complex description proved above. An explicit complex sigma-transgression calculation can test the desired overlap law without an unresolved real square root on that subgroup.

No equality of sigma and Clifford phases follows merely from the existence of these complex descriptions. In particular, this note does not retune String structures separately at each subgroup, assert their vacuum normalization, or identify an analytic theta expression with an HKR Euler character. Those additional tasks are completed by the [spectral complex calculation](complex-sigma-clifford-comparison.md) and [global partial Thom comparison](framed-sigma-comparison.md), which retain the matched-data requirement proved here.

## Review

An independent reader checked the complete argument in its message form and then passed this complete saved note, including the multiplicity divisibility, the exact $SU$ Spin-lift sign, the even-plane reversal argument, and the map of String-choice torsors. No frozen theorem or checker was altered.
