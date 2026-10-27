# Charged second placement low weight

Author derivation, batch 46. The [entry](../ENTRY.md) and current next step were read in full. This bounded calculation concerns only the retained finite second placement
\[
J_N=\sum_{a+b=2N}\mathcal B^0_{a,0}*\mathcal B^1_{b,0},
\qquad N=2nm.
\tag{1}
\]
It gives its complete projection through weight two, with both original coevaluations. No infinite exterior tail or first-placement reduction is used.

## Actual finite component

Use the neutral algebra \(U=(V^{\otimes m})^{C_m}\), its invariant form \(B_U\), reflection \(r_0\), and original weight-\(a\) dual bases \(b_\lambda,b^\lambda\). Write
\[
Q_a^\epsilon=\mathcal B^\epsilon_{a,0}
=(-1)^a\sum_\lambda(e^{L_1}r_0^\epsilon b^\lambda)*b_\lambda,
\qquad Q_{a,r}^\epsilon=\operatorname{pr}_{U_r}Q_a^\epsilon.
\tag{2}
\]
This is the original state from [the finite second endpoint](charged-second-endpoint-boundary.md), equation (11). Its explicit homogeneous component is
\[
\boxed{
Q_{a,r}^\epsilon
=(-1)^a\sum_\lambda\sum_{k=0}^{2a-r}
\binom{a-k}{r-a}
(L_1^{[k]}r_0^\epsilon b^\lambda)_{2a-k-r-1}b_\lambda,
\qquad a\le r\le2a.
}
\tag{3}
\]
Other components are zero. Equation (3) follows by selecting the actual output weight in the ordinary star product, and retains every divided \(L_1\) term.

For \(0\le d<2N\), the complete low-weight projection of (1) is therefore
\[
\boxed{
\operatorname{pr}_{U_d}J_N
=\sum_{b=1}^{d}
\sum_{s=b}^{\min(2b,d)}
\sum_{r=2N-b}^{2(2N-b)}
\binom r{d-s}
(Q^0_{2N-b,r})_{r+s-d-1}Q^1_{b,s}.
}
\tag{4}
\]
Terms with an inadmissible binomial index are zero. To prove (4), the star product of weights \(r,s\) has output weights \(r+s-j\), \(0\le j\le r\), so its output is at least \(s\). Thus \(b\le s\le d\). The term \(b=0\) is \(Q^0_{2N}*\mathbf1=Q^0_{2N}\), whose weights start at \(2N\).

Only the right neutral grade is reduced by (4). The left grade \(a=2N-b\), its entire coevaluation and all its components (3) remain.

## Complete stress component

The reflection acts identically on \(U_1\), which is the diagonal copy of \(V_1\). Choose its original dual bases \(u_\lambda,u^\lambda\), and define
\[
\kappa_1=-\sum_\lambda(u^\lambda)_{-1}u_\lambda.
\tag{5}
\]
The current bracket contraction vanishes by the symmetric coevaluation and antisymmetry of the current bracket. Hence
\[
Q^1_{1,1}=0,\qquad Q^1_{1,2}=\kappa_1.
\]

Using the original reflected \(U_2\) coevaluation, define the actual state
\[
\boxed{
\kappa_2^r
=Q^1_{2,2}
=\sum_\lambda\left[
(r_0b^\lambda)_1b_\lambda
+(L_1r_0b^\lambda)_0b_\lambda
\right]\in U_2.
}
\tag{6}
\]
There is no omitted second divided \(L_1\) term: \(L_1U_1=0\), so \(L_1^2U_2=0\). The displayed first divided term cancels in the complete coevaluation. Adjointness gives the exact original-tensor identity
\[
\sum_\lambda L_1r_0b^\lambda\otimes b_\lambda
=\sum_\lambda u^\lambda\otimes L_{-1}u_\lambda.
\]
Applying the indicated zero mode gives \(L_{-1}\sum_\lambda(u^\lambda)_0u_\lambda=0\). Consequently
\[
\kappa_2^r=\sum_\lambda(r_0b^\lambda)_1b_\lambda
\]
as an actual state. This uses no quasiprimary dual replacement or additional coevaluation; the weight-one tensor is the transpose of the original contraction.

Equation (4) now gives the complete actual state identity
\[
\boxed{
\begin{aligned}
\operatorname{pr}_{U_0}J_N&=0,
&\operatorname{pr}_{U_1}J_N&=0,\\
\operatorname{pr}_{U_2}J_N
&=o(Q^0_{2N-1})\kappa_1
+o(Q^0_{2N-2})\kappa_2^r.
\end{aligned}}
\tag{7}
\]
For output weight two, the right state has weight two, and the only relevant term of the left star product is its actual zero mode. Thus (7) sums every pair in (1) that can contribute; it is not the contribution of a selected summand.

Here \(o(Q^0_a)\) means the zero mode of the whole fused state (2), acting on \(U_2\). Since \(U_2\) is not the vacuum module's bottom, it cannot be replaced by a product of separately compressed zero modes using the ordinary bottom product theorem.

## Exact transpose normalization

Put \(\alpha_a=\operatorname{Tr}_{U_a}r_0\), and let \(\omega\) denote the neutral conformal vector. The two retained right states have the exact pairings
\[
\boxed{
B_U(\omega,\kappa_1)=\alpha_1,
\qquad
B_U(\omega,\kappa_2^r)=2(\alpha_2-\alpha_1).
}
\tag{8}
\]
The first follows from \(u_1v=-B_U(u,v)\mathbf1\) for currents and \([L_2,u_{-1}]=u_1\).

For the second, set \(\theta=e^{L_1}(-1)^{L_0}\). The actual adjoint identity \(o(\theta x)^\dagger=o(x)\) gives
\[
B_U(\omega,\kappa_2^r)
=\sum_\lambda B_U(o(r_0b^\lambda)\omega,b_\lambda).
\]
For \(x\in U_2\), skew symmetry and the vacuum translation identity give
\[
o(x)\omega=x_1\omega=2x-L_{-1}L_1x.
\]
Consequently
\[
\begin{aligned}
B_U(\omega,\kappa_2^r)
&=2\alpha_2-\operatorname{Tr}_{U_2}(r_0L_{-1}L_1)\\
&=2\alpha_2-\operatorname{Tr}_{U_1}(r_0L_1L_{-1})\\
&=2\alpha_2-2\alpha_1.
\end{aligned}
\tag{9}
\]
The middle equality is rectangular trace cyclicity through the actual \(U_1\). The last uses \(L_1L_{-1}=2\) on \(U_1\). The correction \(-2\alpha_1\) in this transpose trace remains even though the explicit \(L_1\)-label term in (6) cancels.

If \(V_1=0\), then \(\kappa_1=0\), \(L_1U_2=0\), and (7) reduces exactly to
\[
\operatorname{pr}_{U_2}J_N
=o(Q^0_{2N-2})
\left(\sum_\lambda(r_0b^\lambda)_1b_\lambda\right).
\tag{10}
\]
This is a conditional simplification of the same complete source, not an assumption on the target VOA class.

## Original cost and gap

If \(\pi^{\delta_a}\) clears the original weight-\(a\) neutral coevaluation, every contribution to (4) has its original cost \(\delta_{2N-b}+\delta_b\). In (7), the only costs are
\[
\delta_{2N-1}+\delta_1,\qquad
\delta_{2N-2}+\delta_2.
\tag{11}
\]
All mode and divided-coordinate operations are the supplied actual ones. No new inverse pairing, factorial division or saturation appears. This is a cost statement for the displayed low-weight projection; it does not lower the source cost of the entire \(J_N\).

The remaining finite problem in this component is the action of the two large fused states \(Q^0_{2N-1},Q^0_{2N-2}\) on the specified right states (5)–(6). Their coevaluations have not been replaced by an action-algebra dual. Equations (8)–(9) alone do not show that (7) is nonzero or that its two terms cannot cancel.

All formulas above are actual state projections before taking a quotient. They neither make the higher components of \(J_N\) vanish nor imply that \(J_N\) is a physical circle. The original bottom junction of (1) remains unchanged when evaluating its selected trace; the weight-two projection is not substituted for that full trace. The complete second-placement relation and its arithmetic cancellation remain open.
