# Discriminant coefficient return

Research date: 2026-10-25. The [entry](../ENTRY.md) and [next step](status.md#next-step) were read for batch 35 from `0cfd4ca`. The companion [elliptic stress identity](elliptic-stress-discriminant-relation.md) cancels the complete nonscalar fused current and gives an integral scalar relation proportional to \(4\Delta(Q)^2\). This note computes its actual old coefficient, free coefficient, integrated-tail and root consequences. The only remaining current-bar returns are explicit coefficient creations; they are not omitted.

The result does not give an unscaled \(Q^2\) filler for the scalar old period. In the relevant dyadic branch the proved scalar coefficient contains the main denominator \(d\). The free integrated tail has a different coefficient placement and retains the resulting relation, with its full return. No comparison of the geometric root with that bar is assumed; the [nodal obstruction](root-collision-bar-obstruction.md) still excludes the prescribed absolute comparison at the constant term.

## The full current identity

Work in the standing dyadic base, with \(\kappa=12n\) and the actual allowed state \(\lambda\omega\in I\). Write \(a_f=J_{\lambda\omega}(f)\). The companion calculation constructs a finite weighted sum of actual old pairs

\[
\Xi=\sum_i c_i\,(f_i\boxtimes g_i),
\qquad a_i=a_{f_i},\quad b_i=a_{g_i},
\tag{1}
\]

whose full raw fused representative is

\[
\boxed{
\sum_i c_i\mathscr O(f_i,g_i)
=\nabla_z U+\Theta E_d,
\qquad
\Theta=-4\frac{\lambda^2\kappa}{d}\Delta^2.
}
\tag{2}
\]

Here \(E_d=d\mathbf1\,dz/z\), and \(\Delta=Q\delta(Q)\) with \(\delta(0)\) a unit. The coefficient \(\lambda^2\kappa/d\) is integral because the actual scalar OPE lies in \(I_0=dR\mathbf1\).

Both terms of the unary primitive are retained:

\[
U=2\lambda^2\mathsf u_\omega(F)
+\lambda^2\kappa\mathsf u_{\mathbf1}(G'),
\tag{3}
\]
\[
F=13u_1X^4Y-4u_2X^3Y+\frac{89a_4}{3}X^2Y.
\tag{4}
\]

The polynomial \(G'\) has coefficients in \(\mathbb Z[1/15][a_4,a_6]\); its complete certificate and the polynomials \(u_1,u_2\) are in the companion note. Thus (2) is an integral dyadic unary identity, not a rational de Rham reduction whose denominators have been forgotten. The current pairs are the explicitly expanded product cycles \(13u_1T_2-4u_2T_1+(89a_4/3)T_0\).

The notation \(\boxtimes\) is the actual ordered two-field section from the companion note; it does not impose antisymmetry on raw OPE representatives. After taking the actual unary quotient, (2) gives the ordinary current-algebra identity \(\sum_i c_i[a_i,b_i]=\Theta E_d\). These two statements are kept separate below.

All functions are genuine old Tate functions. The full scalar period is the last term of (2), and no additional \(X\)-period remains. Every kernel is independent of the auxiliary mark. Its node faces use the accepted paired forward sewing.

## The old vacuum coefficient

Set \(m=\epsilon\bar{\mathbf1}\otimes\mathbf1\), with \(\bar{\mathbf1}\in M_0=R/dR\). Every ordinary old \(I\)-current kills this coefficient over the full sewing base: a creation output lies in \(I\subseteq C\), a nonnegative mode kills the vacuum, and there is no auxiliary pole.

Let \(\mathcal X_m\) be the actual ordered old two-field sum (1), with the companion orientation giving positive fused representative. Its marked faces are zero, so \(b\mathcal X_m=[\nabla_zU;m]+\Theta[E_d;m]\). The actual unary generator \(m\langle U\rangle\) has boundary \([\nabla_zU;m]\). Hence

\[
\boxed{
F_m^{\rm coll}=\mathcal X_m-m\langle U\rangle,
\qquad bF_m^{\rm coll}=\Theta[E_d;m].
}
\tag{5a}
\]

There is a separate ordinary current-bar calculation. Use its established convention and put

\[
S_m=\sum_i c_i\bigl(m[a_i|b_i]-m[b_i|a_i]\bigr).
\tag{5}
\]

In this quotient current algebra its boundary is \(-\Theta m[E_d]\). Thus

\[
\boxed{
F_m^{\rm bar}=-S_m,
\qquad \beta F_m^{\rm bar}=\Theta m[E_d].
}
\tag{6}
\]

Equation (5a) retains the raw unary correction, whereas (6) uses the supplied current quotient. No map from arbitrary state-product collisions to that bar is asserted. The geometric marked actions vanish for the stated coefficient, rather than being discarded, and the full node pair cancels before taking any scalar projection.

In the odd-\(n\) dyadic branch with \(\lambda\) a unit, \(dR=4R\) and \(\kappa/d\) is a unit. Therefore

\[
\Theta=4Q^2\times\text{an integral unit}.
\tag{7}
\]

In particular \(\Theta m=0\) already on chains. Equations (5a) and (6) supply specified old two-cycles in their respective complexes. They do **not** show that \(Q^2m[E_d]\) is a boundary. Dividing these identities by four would discard precisely the integral conductor established in (2).

## The main free coefficient return

Lift only the main coefficient to \(\widetilde m=\epsilon\mathbf1\otimes\mathbf1\in\widetilde{\mathsf M}_1\). The free kernel is \(\mathsf N_C=\epsilon C\otimes A_I^\circ\). The same stress currents now have nonzero creation outputs in \(\mathsf N_C\).

Define

\[
R_C=\sum_i c_i
\left((b_i\widetilde m)[a_i]
-(a_i\widetilde m)[b_i]\right).
\tag{8}
\]

Every displayed coefficient is the actual free main output, including its allowed-label factor. If \(a_f=J_{\lambda\omega}(f)\), that output is the finite expression

\[
a_f\widetilde m
=\lambda\sum_{r\ge0}
[s^{-r-1}]\bigl((1+s)f(1+s,Q)\bigr)
\epsilon T^{[r]}\omega\otimes\mathbf1.
\tag{9}
\]

Only the finite old principal part contributes. The auxiliary action is zero because the current is regular there.

In the actual ordinary current bar, the free version \(F_{\widetilde m}^{\rm bar}=-S_{\widetilde m}\) of (6) has the exact boundary

\[
\boxed{
bF_{\widetilde m}^{\rm bar}
=\Theta\widetilde m[E_d]-R_C,
\qquad bR_C=0.
}
\tag{10}
\]

The second equality follows either from the actual module Jacobi identity and (2), or by applying \(b\) to the first. Both the scalar current and the unary image act by zero. Thus (10) retains the full free return; it does not impose the main quotient prematurely.

In the literal coefficient resolution, use the cone differential

\[
\partial(x,y)=(bx+jy,-by),
\qquad j:\mathcal B(\mathsf N_C)\to
\mathcal B(\widetilde{\mathsf M}_1).
\]

Then the actual pair has

\[
\boxed{
\partial(F_{\widetilde m}^{\rm bar},R_C)
=\Theta\widetilde m[E_d].
}
\tag{11}
\]

This is the full free-coefficient lift of (6). It is an identity on the supplied chains and needs no flatness assertion about an arbitrary tensor resolution.

## The free integrated tail

For the actual current-coefficient bar retain

\[
\mathsf A=U(\mathfrak g),\qquad
\mathsf N=\mathsf M\otimes\mathsf A,
\qquad n=\mathfrak v\otimes K_{\mathbf1},
\qquad \mathfrak v=\mathbf1\otimes\mathbf1.
\tag{12}
\]

The integrated scalar dual current \(K_{\mathbf1}=\epsilon\mathbf1\,dz/z\) is central and has zero marked action. It remains a free enveloping coefficient, not a main quotient coefficient. Set

\[
\zeta=n[E_d],\qquad \eta_{\log}=Bi\zeta.
\tag{13}
\]

Here \(i\) is the coefficient-root inclusion and \(B\) is the actual Connes operator of the one-coefficient bar. The ordinary current algebra imposes the actual unary image relation; equation (2), with its specified raw primitive, becomes \(\sum c_i[a_i,b_i]=\Theta E_d\). No native Connes operator on raw collision cells is inferred from this quotient.

Define the genuine coefficient two-chain and its whole return by

\[
P_n=\sum_i c_i\bigl(-n[a_i|b_i]+n[b_i|a_i]\bigr),
\tag{14}
\]
\[
R_n=\sum_i c_i
\left(((a_i\mathfrak v)\otimes K_{\mathbf1})[b_i]
-((b_i\mathfrak v)\otimes K_{\mathbf1})[a_i]\right).
\tag{15}
\]

There is no missing dual-current commutator in (15): \([a_i,K_{\mathbf1}]=[b_i,K_{\mathbf1}]=0\). The Hopf coefficient action therefore gives exactly

\[
\boxed{bP_n=\Theta\zeta+R_n,\qquad bR_n=0.}
\tag{16}
\]

The coefficient states \(a_i\mathfrak v,b_i\mathfrak v\) are the ordinary versions of (9). Although they lie in the ordinary ideal \(I\), that does not make them zero in the ordinary coefficient factor \(A\). The main quotient only removes physical dual coefficients in \(\epsilon C\).

Applying the existing mixed-bar operation gives the explicit three-chain relation

\[
\boxed{
\Theta\eta_{\log}=bW_n+\mathcal T_n,
\qquad
W_n=-BiP_n,\qquad
\mathcal T_n=-BiR_n.
}
\tag{17}
\]

Both \(b\mathcal T_n\) and \(B\mathcal T_n\) are zero. The return has no positive counit contribution, since every enveloping coefficient still contains \(K_{\mathbf1}\). Consequently

\[
\rho\mathcal T_n=\rho e\mathcal T_n=0,
\qquad re\mathcal T_n=-R_n.
\tag{18}
\]

Thus it remains in the free integrated-tail summand of the [actual retraction kernel](integrated-tail-kernel-class.md). It has not been moved into a Hopf-section term or erased by the retraction.

Every formula is linear in the free integrated label. Replacing \(K_{\mathbf1}\) by \(K_{d\mathbf1}\) gives the identical relation for \(d\eta_{\log}\), with all terms multiplied by \(d\). In particular that free multiple is not set to zero. In the branch (7), equation (17) replaces a specified \(4Q^2\)-multiple by the concrete creation return (15). An actual filler of that return would fill the displayed multiple; none is supplied here.

## The root and parameter face

Use the geometric chain \(F_m^{\rm coll}\) from (5a), with \(\mathsf e_1=[E_d;\epsilon\bar{\mathbf1}]\). For the actual root chain \(b\mathcal Q(\mathbf1)=i\mathsf e_1\), one obtains the concrete absolute two-cycle

\[
\boxed{
S_\Theta=\Theta\mathcal Q(\mathbf1)-iF_m^{\rm coll},
\qquad bS_\Theta=0,
\qquad dS_\Theta=\Theta\mathcal Q(d\mathbf1).
}
\tag{19}
\]

The last equality uses that every coefficient of \(F_m^{\rm coll}\) is in the same main \(R/dR\) line. Its right side remains the actual free integrated lift period. Equation (19) is not a degree-three filling of that period and does not identify \(S_\Theta\) with (13).

All old pairs, the primitive \(U\), and the coefficients in (5)–(18) are independent of the moving mark and have the auxiliary vacuum. Their actual marked connection is therefore zero. The known root derivative gives the remaining exact face

\[
D_tS_\Theta
=\Theta[A_t,K_{\mathbf1};\mathfrak v],
\qquad
A_t=J_{d\mathbf1}\bigl(P(t)-P(z/t)\bigr).
\tag{20}
\]

This retains the current-product derivative of \(\mathcal Q\); horizontal old terms do not cancel it by assertion.

The sewing coefficient is also retained as a function: \(D_Q\Theta=-8(\lambda^2\kappa/d)\Delta D_Q\Delta\), for constant lattice parameters. Differentiating a proposed sewing-parameter attachment must differentiate \(U\), every actual kernel and coefficient, and the full node coevaluation as well as \(\Theta\). In particular the extra term \((D_Q\Theta)\eta_{\log}\) in the derivative of (17) must be retained. No sewing connection on a new native target is constructed by the scalar relation (2).

The completed positive-sewing input is the full integral bracket identity and its explicit coefficient return (17). Its conductor prevents an unscaled \(Q^2\) conclusion in the main torsion coefficient, while its free integrated version keeps an explicit return to be filled. The actual root lift period, original Tor data and a valid target retaining fused state multiplication remain separate attachment conditions.
