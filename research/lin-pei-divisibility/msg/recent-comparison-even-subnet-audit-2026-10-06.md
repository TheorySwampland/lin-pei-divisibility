# Even subnet object audit

Date: 2026-10-06. Scope: the operator step for \(W=(F_N\otimes F_1)_{\mathrm{even}}\), with \(D\) acting by \(\operatorname{diag}(g_\beta,1)\). This supplements [the full Fock audit](recent-comparison-twisted-fock-audit-2026-10-06.md).

**Verdict:** restricting to the appropriate parity subspace gives an invertible ordinary \(W\)-interval bimodule. The NS even subspace is exactly the standard form of the even interval algebra. Both Spin lifts are retained: they select the two parity subspaces of the twisted Fock representation.

## Standard form

Let \(A\) be the local CAR factor in its NS Fock standard representation \(H\), with vacuum \(\Omega\), grading \(\Gamma\), and \(B=A^\kappa\), where \(\kappa=\operatorname{Ad}_\Gamma\). Write \(P_+=(1+\Gamma)/2\) and \(E=(\mathrm{id}+\kappa)/2\). Since \(\Gamma\Omega=\Omega\),

\[
P_+a\Omega=E(a)\Omega,\qquad
H^+=P_+H=\overline{B\Omega}.
\]

The vacuum remains separating for \(B\). The Tomita operator \(S_A(a\Omega)=a^*\Omega\) commutes with \(\Gamma\). Projecting its core \(A\Omega\) by \(P_+\) gives the core \(B\Omega\) for its restriction. Therefore

\[
H^+\cong L^2(B),\qquad
J_B=J_A|_{H^+}.
\]

This also identifies the right \(B\)-action. On complementary **even** CAR fields the Klein transform acts trivially, so the framed complementary action is precisely \(J_B B J_B\), the commutant of the left \(B\)-action on \(H^+\). No claim that the whole NS Fock space is standard for \(B\) is needed.

## Restricted Stringor map

The pointwise Bogoliubov automorphism \(\alpha_\gamma=R_0(\gamma)\) commutes with grading, hence restricts to an automorphism of \(B\). Interval-supported Spin-loop implementers are even elements of \(A\), hence belong to \(B\). Thus both maps of the KLW crossed-module representation restrict, retaining their identities and the central action \(z\mapsto z1_B\). The needed locality and evenness are [KLW Lemma 5.4](https://arxiv.org/html/2308.05139#S5); the remaining restriction is algebraic.

Use \(p=\bar\gamma\) on the upper interval and \(p=g_\beta\oplus1\) on the lower interval. Let \(T_p\) have parity \(\varepsilon\). It restricts to

\[
T_p:H_{\mathrm{NS}}^+\longrightarrow H_\beta^{(-1)^\varepsilon}.
\]

The upper pullback is \(\alpha_\gamma^{-1}\). The lower framed pullback is standard; the additional grading twist when \(T_p\) is odd is the identity on \(B\). Hence the transported correspondence is

\[
{}_{\alpha_\gamma^{-1}|_B}L^2(B)
\cong L^2(B)_{\alpha_\gamma|_B}.
\]

The canonical implementation of \(\alpha_\gamma|_B\) gives the last isomorphism. This is exactly the **right-twist** object convention in [KLW, *The stringor bundle*, §1.2](https://arxiv.org/html/2206.09797). It is invertible.

Evenness requires \(\gamma(\pi)=\widetilde p_0(2\pi)\), since \(p=\bar\gamma\) here. Replacing the Spin endpoint by its negative changes \(\varepsilon\) and selects the other \(H_\beta\) parity subspace. If the target is fixed to \(H_\beta^+\), an odd \(T_p\) instead pulls it back to \(H_{\mathrm{NS}}^-\); one must retain that correspondence.

## Parity object

The fact that \(\kappa|_B=\mathrm{id}\) does **not** remove the fermion object. Choose an odd self-adjoint unitary \(v\in A\), obtained from a normalized local Majorana field. Left multiplication by \(v\) gives a right-\(B\)-linear unitary \(H^+\to H^-\). Its left pullback is \(\operatorname{Ad}_v|_B\), so

\[
H^-\cong {}_{\operatorname{Ad}_v|_B}L^2(B).
\]

This is the ordinary fermion correspondence of the even subnet and is invertible. The test \(\beta=0\), \(\gamma(\pi)=-1\) gives odd \(T_p:H_{\mathrm{NS}}^+\to H_{\mathrm{NS}}^-\), explicitly identifying where the central Spin element goes after restriction.

The extra fermion coordinate stays antiperiodic, while the active \(2m\) zero modes and their exterior grading are unchanged. Thus the construction applies to \(W\)'s two parity-resolved \(g_\beta\)-twisted CAR sectors. This audit establishes their interval objects and the restricted Stringor representation. The ordinary orbifold/de-equivariantization theorem and its tensorators are separate categorical input; this calculation alone does not assert their compatibility.
