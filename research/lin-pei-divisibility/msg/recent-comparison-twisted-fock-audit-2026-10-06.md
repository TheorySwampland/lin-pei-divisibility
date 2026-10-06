# Twisted Fock object audit

Date: 2026-10-06. Independent audit of [the explicit object argument](pfaffian-fermion-object-bridge-2026-10-06.md). This is a direct calculation; it does not claim a published equivalence of twisted categories.

**Verdict:** the Fourier construction, framed CAR pullback, Klein-twist transport, and ensuing invertibility are valid. The identification must retain the zero-mode grading and distinguish a left twist from KLW's right-twist convention.

## Fourier sign

For \(Ju=iu\), \(Jv=-iv\), and \(n\geq0\),

\[
p_0 e^{i(n+1/2)t}u=e^{i(n+1)t}u,\qquad
p_0 e^{i(n+1/2)t}v=e^{int}v.
\]

Thus the zero-mode polarization is specifically \(\ker(J+i)\), spanned by the \(v\)'s. Declaring its exterior vacuum even makes \(\mathcal F(p_0)\) even. A different grading on the same ungraded Ramond representation changes this statement. The convention of positive half-integer modes agrees with [KLW, §4](https://arxiv.org/html/2308.05139).

Require explicitly \(p:\mathbb R\to SO(N)\). Then \(q=p_0^{-1}p\) is periodic, since both factors have the same left quasi-periodicity. Smoothness implies implementability: its Fourier off-diagonal Hilbert–Schmidt norm is controlled by \(\sum_k |k|\|\widehat q(k)\|_{\mathrm{HS}}^2<\infty\). A winding-one plane rotation exchanges one creation mode with an annihilation mode, hence has odd implementer. For \(N\geq3\), homotopy gives parity from \(\pi_1 SO(N)=\mathbb Z/2\); for \(N=2\), use winding modulo two instead.

## Endpoint and action

With \(p=\bar\gamma^{-1}\) on the upper interval, and \(\gamma(\pi)=s\), the Spin lift of \(p\) ends at \(s^{-1}\). Consequently

\[
T_p\text{ even}\iff s^{-1}=\widetilde p_0(2\pi).
\]

For support size \(2m\), the reference endpoint squares to \((-1)^m\). The distinction between \(s\) and \(s^{-1}\) disappears for the triply even supports under consideration.

The displayed implementation convention gives

\[
T_p^{-1}c_\beta(h)T_p=c_{\mathrm{NS}}(p^{-1}h).
\]

Hence upper generators pull back by \(\alpha_\gamma=R_0(\gamma)\), while complementary generators framed as \(c_\beta(gf)\) pull back to \(c_{\mathrm{NS}}(f)\). The inverse in \(p\) is correct for this **left-action** formula.

## Klein twist and invertibility

Write \(\kappa\) for CAR grading and use \(Z(\Gamma)=(1-i\Gamma)/(1-i)\). Then

\[
Z(-\Gamma)=i\Gamma Z(\Gamma),\qquad
\operatorname{Ad}_{Z(-\Gamma)}
=\kappa\circ\operatorname{Ad}_{Z(\Gamma)}.
\]

Therefore an even \(T_p\) preserves the framed right action obtained by the fixed reflection/opposite-algebra identification and Klein twist. An odd \(T_p\) adds \(\kappa\) on that side. Reversing the target grading makes \(T_p\) even, but also changes the Klein-defined right action; this is a change of the parity datum, not a scalar rephasing.

In the even case the precise transported correspondence is

\[
{}_{\alpha_\gamma}L^2(A)
\cong L^2(A)_{\alpha_\gamma^{-1}}.
\]

The isomorphism is the canonical implementation \(L^2(\alpha_\gamma^{-1})\). This supplies invertibility, with inverse the correspondence for the inverse automorphism. The odd case remains invertible as an ordinary correspondence, with an additional grading automorphism on the right.

[KLW, *The stringor bundle*, §1.2](https://arxiv.org/html/2206.09797) explicitly uses **right** twists \(L^2(A)_\theta\). Thus the present formula corresponds to \(R_0(\gamma^{-1})\) in that convention. Alternatively, choosing \(p=\bar\gamma\) on the upper interval yields a left twist by \(R_0(\gamma^{-1})\), hence their right-twisted object for \(R_0(\gamma)\); its evenness condition becomes \(s=\widetilde p_0(2\pi)\).

There is an additional scalar convention to retain in future fusion work: equation (1.2.1) of that source sends an intertwining unitary \(U\) to \(L^2(\theta_1)U^*\). On central scalar arrows it therefore sends \(z\) to \(\bar z\). KLW's central-weight-one assertion in the algebra automorphism 2-group must be translated through this convention before stating a numerical scalar identity in the bimodule category.

These checks establish the stated Hilbert-bimodule object comparison with the specified framing. They supply neither conformal-energy preservation nor the tensorator comparing a condensed code category with Connes fusion.
