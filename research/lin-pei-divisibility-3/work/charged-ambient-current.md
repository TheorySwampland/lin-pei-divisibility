# Charged ambient current

Research date: 2026-10-28. The full [entry](../ENTRY.md) was reread for the fifteenth batch. This bounded calculation lifts the existing scalar ambient primitive to an actual three-field Ward source. All new statements are author derivations awaiting review. The [graph construction](asymmetric-graph-character.md), its conductor, and the good-frame homotopy are inputs, not rederived here.

## Original physical expression

Keep the actual primary ground states \(u,v,w\in M_8[d]\), their dressed states \(U,V,W\) of ordinary weight \(\Delta=d+2/3\), and the full ordinary product

\[
\mathcal O(t,\rho)=Y(W,1)Y(U,\rho t)Y(V,\rho).
\tag{1}
\]

The common physical scale is suppressed in (1), but its coefficient selection is always the original one. The charge path is

\[
1\longrightarrow-7\longrightarrow-11\longrightarrow1,
\qquad \Delta\mathrm{wt}=2,3,-5,
\]

with the last step performed by the actual mode \(J=(e^h)_{10}\), after the retained Heisenberg ground extraction. The current has \([h_m,h_{-m}]=12m\). Work over the original arithmetic fraction field until an integral carrier is explicitly available; no factor-compatible Fock order is chosen.

The original cubic tensor is still obtained from \(\tau_+\) by three original inverse Gram coevaluations. Every equation below is multilinear in \((u,v,w)\), so that tensor may be contracted only after the displayed field, cap, and endpoint terms have been retained.

Put

\[
\eta_* =\omega_t\wedge\frac{d\rho}{\rho b},\qquad
\omega_t=dt/a^2,\quad a^3=t(t-1),\quad
b^3=(1-\rho)(1-t\rho).
\]

The full physical density before its final cap can be written as \(\eta_*\mathcal M\), where

\[
\mathcal M=\kappa(t,\rho)\mathcal O(t,\rho),\qquad
\kappa=\varepsilon^{-1}
\frac{\rho^{2\Delta-2}t(t-1)^{2\Delta-4}}
{(1-\rho)(1-t\rho)}.
\tag{2}
\]

The original cocycle \(\varepsilon\), every collision denominator, the scale coefficient, and the original outer caps remain. Equation (2) is only a rearrangement of the full original \(b^{-4}\) density.

## The coefficient-times-state differential

For the original base operator \(\mathscr Lg=3t(t-1)g'+(2t-1)g\), set

\[
H_g=3ga\frac{d\rho}{\rho b},\qquad
\mathcal J_g=g(t)\nu_1\wedge\nu_2,\qquad \nu=dt/a.
\]

The scalar input identity is \(\Sigma(\mathscr Lg)=dH_g-\mathcal J_g\). For an actual operator-valued coefficient \(\mathcal M\), the product rule instead gives

\[
\boxed{
\Sigma(\mathscr Lg)\mathcal M
=d(H_g\mathcal M)-\mathcal J_g\mathcal M
-3g\,t(t-1)(\partial_t\mathcal M)\eta_*.
}
\tag{3}
\]

The last term is an actual state derivative. On the full ordinary product,

\[
\partial_t\mathcal O
=\rho\,Y(W,1)Y(L_{-1}U,\rho t)Y(V,\rho),
\tag{4}
\]

and

\[
\partial_\rho\mathcal O
=t\,Y(W,1)Y(L_{-1}U,\rho t)Y(V,\rho)
+Y(W,1)Y(U,\rho t)Y(L_{-1}V,\rho).
\tag{5}
\]

For (2), the derivative of \(\kappa\) must be included as well:

\[
\partial_t\log\kappa
=\frac1t+\frac{2\Delta-4}{t-1}+\frac\rho{1-t\rho},\qquad
\partial_\rho\log\kappa
=\frac{2\Delta-2}\rho+\frac1{1-\rho}+\frac t{1-t\rho}.
\tag{6}
\]

Thus the scalar ambient primitive is not already a primitive of the actual VOA density.

The same mismatch is explicit for the good-frame input \(\eta_*=dH_*+3\mathcal K\). In the original standard coordinates, put

\[
c(t)=\frac{t-1/2}{\alpha_0^2},\qquad
A=\frac1t+\frac1{t-1}+\frac\rho{1-t\rho},\qquad
B=\frac1{\rho(1-t\rho)}.
\]

Then \(H_*=c(A\,dt+B\,d\rho)\), and the complete product identity is

\[
\boxed{
\eta_*\mathcal M=d(H_*\mathcal M)+3\mathcal K\mathcal M
-c(B\partial_t\mathcal M-A\partial_\rho\mathcal M)
dt\wedge d\rho.
}
\tag{7}
\]

On the field factor alone, its two descendant coefficients are

\[
(B\partial_t-A\partial_\rho)\mathcal O
=-\frac{t}{t-1}\mathcal O_{L_{-1}U}
-A\mathcal O_{L_{-1}V},
\tag{8}
\]

where the indicated field is replaced at its original insertion point. Equations (6) and (8), together, are the full coefficient-times-state mismatch. They have not been replaced by a scalar geometric derivative or by the different closed Möbius triple density.

## An actual first current chain

The first contact (4) has a concrete Virasoro current source. Use

\[
q(z)=z(z-\rho)(z-1),\qquad
Q=\operatorname{Res}_zq(z)Y(\omega_V,z)
=L_2-(\rho+1)L_1+\rho L_0.
\tag{9}
\]

The unscaled conformal vector \(\omega_V\) is the original accepted seed vector. For three ordinary primary fields of weight \(\Delta\), the exact Ward identity is

\[
\boxed{
\rho t(t-1)(\rho t-1)\partial_t\mathcal O
=[Q,\mathcal O]-\Delta S_q(t,\rho)\mathcal O,
}
\tag{10}
\]

where

\[
S_q=\sum_{z_i\in\{\rho t,\rho,1\}}q'(z_i)
=3\rho^2t^2-2\rho(\rho+1)t+\rho^2-\rho+1.
\tag{11}
\]

Indeed, the full primary Ward action is \(\sum_i(q(z_i)\partial_{z_i}+\Delta q'(z_i))\), and \(q(\rho)=q(1)=0\). This proves (10) on the complete product, without expanding or dropping any lower OPE return.

In the current Chevalley complex, take the degree-one current \(q(z)\omega_V\) acting on the tensor of the three inserted states and the two original outer states. Its boundary consists of the three field terms in (10), the weight term (11), and the two outer actions \(Q\) and its contragredient transpose. This is an actual Ward chain, not a scalar exact differential. With the coefficient

\[
\frac{3g}{\rho(\rho t-1)}\eta_*,
\tag{12}
\]

its field part is exactly the descendant term in (3) for \(\mathcal M=\mathcal O\). For (2), multiply by \(\kappa\) and retain the extra derivative (6). The factor \(1/\rho\) in (12) raises the marked pole order: its complete Hasse residue must be retained in a finite source comparison.

This degree-one current source supplies a precise lifting obligation. After removing its Ward boundary, the scalar weight contact and both outer current actions remain. No assertion here puts the complete resulting chain, including its original caps and ground projection, inside a saturated integral finite carrier.

## Motion of the actual lattice return

The current cannot be moved through the physical return while holding it fixed. Since \(e^h\) is primary of weight six, its original modes satisfy

\[
[L_m,(e^h)_{10}]=5(m-1)(e^h)_{10+m}.
\]

Consequently

\[
\boxed{[Q,J]=5(e^h)_{12}-5\rho J.}
\tag{13}
\]

Let \(P_H\) denote the actual characteristic-zero Heisenberg ground projector in charge \(\ell=-11\). Its original factors \(12m\) are retained. The first two projection contacts are

\[
[L_1,P_H]=-\frac\ell{12}P_Hh_1,\qquad
[L_2,P_H]=-\frac\ell{12}P_Hh_2-\frac1{24}P_Hh_1^2,
\qquad [L_0,P_H]=0.
\tag{14}
\]

These follow from the original Heisenberg Virasoro operator and the fact that a positive Heisenberg Virasoro mode kills a ground vector; the commutant Virasoro action commutes with \(P_H\). Thus the complete return contact is

\[
\boxed{
[Q,JP_H]
=\bigl(5(e^h)_{12}-5\rho J\bigr)P_H
+J\left(-\frac\ell{12}P_Hh_2-\frac1{24}P_Hh_1^2
+\frac{\ell(\rho+1)}{12}P_Hh_1\right).
}
\tag{15}
\]

The term \((e^h)_{12}P_H\) vanishes on the stated charge ground space, but the projection commutator in (15) remains. The displayed denominators are original physical factors, not a claimed valuation of the complete capped return. In a comparison with the commutant Ward action, these terms must be combined with the full lattice factor and the weight shift five; none can be used alone as a nonintegrality argument.

For an original charge-one ground input \(a\), put \(p_m=(\rho t)^m+\rho^m+1\). The actual charged commutator gives \(h_m\mathcal Oa=-4p_m\mathcal Oa\). Thus the ground-capped projection term in (15) is exactly

\[
J[Q,P_H]\mathcal Oa
=\left(\frac\ell3\bigl(p_2-(\rho+1)p_1\bigr)
-\frac23p_1^2\right)JP_H\mathcal Oa.
\tag{15a}
\]

Both the even oscillator and the repeated first oscillator remain. Equation (15a), the \(-5\rho\) return contact, and the full \(\Delta\)-weight term must recombine with the actual lattice factor before comparison with the commutant weight \(d\) and original selected weight \(E\).

There is also a state-level distinction at the first derivative:

\[
\boxed{L_{-1}^{V}U
=(L_{-1}^{C}u)\otimes e^{-h/3}-\frac13h_{-1}U.}
\tag{16}
\]

Thus replacing the actual ordinary descendant in (4) by a commutant descendant already requires a current correction with the original nonunit factor three.

## Motion of the original cap and selected trace

The cubic ground coevaluation is not translation invariant by itself. If \(u_i,v^i\) are original dual ground bases of \(M_8[d]\) and \(M_4[d]\), then the first descendant cap is exactly

\[
\operatorname{coev}_{T U}
=\frac1{2d}\sum_iL_{-1}^{C}u_i\otimes L_{-1}^{C}v^i,
\]

and

\[
\boxed{
(L_{-1}^{C}\otimes1)\operatorname{coev}_{U}
=(1\otimes L_1^{C})\operatorname{coev}_{T U}.
}
\tag{17}
\]

More generally the original factor is \(r!(2d)_r\). These identities retain the original ground inverse Gram matrices; they do not replace the three coevaluations defining the cubic tensor by perfect forms. Transporting a derivative to that cubic cap therefore introduces an actual descendant cap and its transpose action on the opposite three-point coupling. Formula (16) retains the additional Heisenberg part for the ordinary dressed derivative.

The two outer current actions likewise cannot be discarded by trace cyclicity at one fixed grade. For a homogeneous map \(R_m:X_g\to X_{g+m}\), the exact finite rectangular identity is

\[
\operatorname{Tr}_{X_g}(L_mR_m)
=\operatorname{Tr}_{X_{g+m}}(R_mL_m).
\tag{18}
\]

The resulting commutator comparison involves the original neighboring grade, unless another complete relation cancels it. Restoring the suppressed common scale in (1) selects precisely the matching homogeneous component; it does not turn (18) into zero at the critical grade. The current (9) retains both the first and second neighboring-grade returns. The full cubic contraction is linear and preserves these identities, but does not remove their terms.

## Bounded conclusion

Equations (3)–(8) give the exact coefficient-times-state failure of the scalar primitives. Equations (9)–(12) realize its first field derivative by an actual conformal-current chain. The physical lifting problem is now explicit: retain the weight contact (11), the lattice-return and ground-projection contact (15), the original descendant cap (17), and the neighboring-grade actions (18), together with every original lower OPE coefficient and higher-pole residue.

No current-free commutant assertion deletes these terms. No integral nullhomotopy of the full original cubic return, modulo-three scalar identity, or cancellation of the selected index has been proved. The scalar good-frame homotopy and its strict-character conductor remain inputs; the displayed physical current chain is the bounded additional source needed to test their transport.
