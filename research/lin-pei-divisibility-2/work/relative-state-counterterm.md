# Relative state counterterm

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full, together with the latest status. The actual auxiliary state action extends the selected face cochain to the current module bar without choosing arbitrary scalar extensions. Its current defect has an explicit finite cyclic counterterm. This produces a closed cochain with the prescribed leading value, but the whole cochain is canonically exact, including the old-relative complex. Thus this particular free-color correction supplies the higher component required by the mixed equation while canceling, rather than preserving, an absolute total period. The original degree-two source period remains a separate normalization problem.

## An extension determined by the actual action

Retain the actual one-color current module

\[
\mathsf M_1=(\epsilon M\otimes A_I^\circ)
\oplus(A\otimes\epsilon U),\qquad M=U/C,
\]

with free integrated and auxiliary \(U\)-colors. Let \(\mathfrak l\) be the ordinary allowed \(I\)-current algebra, \(\mathfrak k\) its integrated dual-current module, and \(\mathsf A=U(\mathfrak l\ltimes\mathfrak k)\). The existing current module bar is \(\mathcal B(\mathsf A,\mathsf M)\), with differential \(\beta\).

Fix the actual linking element \(h=h_t\) from [the selected face construction](global-face-correction-period.md#the-selected-correction-is-explicit), under its stated annihilator condition. For an ordinary augmentation word \(x\in U(\mathfrak l)^+\), set

\[
\tau_x(a)=\frac{\operatorname{pr}_0(Y_xa)}d,
\qquad a\in A_I^\circ.
\tag{1}
\]

This is integral. Each allowed ordinary current sends \(A_I^\circ\) into \(I\), and subsequent ordinary actions preserve \(I\). Therefore every positive enveloping word has scalar output in \(I_0=dR\mathbf1\). Formula (1) uses the actual enveloping action and so respects its relations; it does not divide the scalar current label.

Define a degree-one module-bar cochain by

\[
\boxed{
\psi_h((\epsilon u\otimes a)[x])
=-\tau_x(a)B(u,h)\pmod R.
}
\tag{2}
\]

Set it to zero on the auxiliary-color coefficient summand and on degree-one bars with a color-zero coefficient and an integrated dual entry. The physical color decomposition makes these specified linear assignments compatible. In particular no free auxiliary \(U\)-state or integrated \(C\)-label is quotiented out by this definition.

For a current generator \(J\), the actual Chevalley-to-bar map is \([J;m]\mapsto-m[J]\), so (2) recovers exactly

\[
\Psi_h([J;u\otimes a])=\tau_J(a)B(u,h).
\tag{3}
\]

Its defect on the actual ordinary current faces is therefore the known state-action expression

\[
\boxed{
(d\Psi_h)(J,K;u\otimes a)
=\tau_J(a)B(X_Ku,h)
-\tau_K(a)B(X_Ju,h).
}
\tag{4}
\]

Changing only the assigned values on integrated-dual or auxiliary-color faces cannot cancel (4): the differential of an ordinary two-current chain with a main-color coefficient stays in that same ordinary/main-color subcomplex. A correction of (4) must change that restriction or use a genuine higher mixed component.

On the old source, every positive ordinary enveloping word kills the inserted auxiliary vacuum. Thus (2) vanishes on the entire degree-one old module bar, not just on the single displayed old cycle \(\Omega\).

## The actual mixed bar supplies a finite counterterm

Use the actual associative completion and chain retraction from [the current-bar calculation](current-bar-retraction.md):

\[
\mathsf E=\mathsf A\ltimes(\mathsf M\otimes\mathsf A),
\qquad
\rho:C^{(1)}_\bullet(\mathsf E)\longrightarrow
\mathcal B_\bullet(\mathsf A,\mathsf M).
\]

Here the superscript counts the auxiliary coefficient ideal, independently of the physical dual color. All formulas restrict to exactly one physical dual color as well. Let \(b,B\) be the actual normalized mixed operators and let \(e\) be the integral Euler contraction for that auxiliary ideal. The established identities are

\[
\rho b=\beta\rho,\qquad
\rho B=0,\qquad
\rho eB=\rho,\qquad eb=-be.
\tag{5}
\]

They hold with the original torsion main coefficient and free integrated and auxiliary colors. No matrix trace or faithful operator quotient enters.

Put \(\phi_0=\psi_h\rho:C_1^{(1)}\to F/R\), and define

\[
\boxed{\phi_1=-\phi_0 b e:C_3^{(1)}\longrightarrow F/R.}
\tag{6}
\]

The formula is a finite composition of the actual state-action cochain, the actual bar differential, and the integral contraction. In particular it introduces no division by two or three and no injective-module extension choice.

Equations (5) imply

\[
\boxed{
\phi_0b+\phi_1B=0,
\qquad \phi_1b=0,
\qquad \phi_0B=0.
}
\tag{7}
\]

For example,

\[
\phi_1B=-\psi_h\rho b eB
=-\psi_h\beta\rho eB=-\psi_h\beta\rho=-\phi_0b.
\]

Also \(\phi_1b=\phi_0b^2e=0\). Thus

\[
\Phi(x_1+ux_3+u^2x_5+\cdots)
=\phi_0(x_1)+\phi_1(x_3)
\tag{8}
\]

is an actual continuous scalar cyclic cocycle on the negative chain completion, with cutoff one. It satisfies the additional periodic condition as well. The completion convention is the continuous dual of negative chains, as in [the mixed endpoint note](mixed-cyclic-endpoint-period.md#a-scalar-total-cochain-and-its-topology).

This constructs the higher component that was only conditional in the earlier mixed endpoint discussion. It does not construct a bar image of the native collision primitive.

## The counterterm is exact and its period cancels

There is a further identity which is decisive for the normalization. Define a continuous degree-zero cochain with only one nonzero component:

\[
\boxed{
\Theta(x_0+ux_2+u^2x_4+\cdots)=\phi_0 e(x_2).
}
\tag{9}
\]

For \(D=b+uB\), equations (5) give

\[
\Theta D(x_1+ux_3+\cdots)
=\phi_0e(Bx_1+bx_3)
=\phi_0(x_1)-\phi_0be(x_3).
\]

Hence

\[
\boxed{\Phi=\Theta D.}
\tag{10}
\]

The finite cyclic counterterm is therefore canonically exact. It can retain \(\mu\) as the value of its leading component, but it has zero value on every total negative cyclic cycle.

Suppose an actual collision comparison supplies a relative bar two-chain \(p\) with \(bp=z_\sigma\), including its required old component. Then

\[
\boxed{
\phi_0(z_\sigma)=\mu,
\qquad \phi_1(Bp)=-\mu,
\qquad \Phi(Dp)=0.
}
\tag{11}
\]

Thus the higher value is determined by the actual leading state action. It cancels the boundary's leading normalization rather than turning that boundary into a nonzero total period. No assumption that \(\mu=0\) was used in constructing (6).

The same conclusion holds for the old-relative cone. The retraction and Euler operators commute with the actual old-source inclusion, with the usual sign on its shifted summand. Since \(\psi_h\) is zero on the old module bar, the restrictions of \(\phi_0,\phi_1\), and \(\Theta\) are zero. Consequently the relative cocycle is still the relative coboundary of (9). Keeping the old source does not make this particular counterterm acquire a nonzero total period.

## What remains for the selected source

The original selected source class is

\[
\Gamma_{\widetilde t}=(-H(\widetilde t),\widetilde t)
\]

in degree two of the actual source cofiber, with free input \(\widetilde T=A_n\otimes U_n\), relation module \(A_n\otimes C_n\), and its actual lift-period map. It is not a negative cyclic lift of the leading degree-one endpoint. Equations (8)–(11) do not change its degree or replace its prescribed Tor connecting cycle.

The full root coefficient resolution \(Q_M=(C\to U)\) and its cycles \((dv,-v)\) in \(\operatorname{Cone}(d:Q_M\to Q_M)\) remain available. All maps used above act on the actual current coefficients and are natural for their inclusions. None evaluates the allowed scalar label as zero on its Tor kernel or constructs root rotation on that kernel.

The scalar deck operators act on the scalar chart factors, and the state-action formula (2) is compatible with restricting those factors. This does not supply a source map from the prescribed full Tate connecting cycle to the native collision complex. The actual collision filler and its free-color lift compatibility are still needed before its higher component can be evaluated by (6).

The constructive conclusion is therefore specific. The actual state-action defect has a canonical finite cyclic correction in the current bar, retaining every free color and every old-source term. That correction is exact, so it cannot by itself be the required closed relative trace with a nonzero original degree-two period. A successful native comparison needs additional source-relative data whose cochain is not merely (9), or an actual state relation forcing the selected period to vanish. This identifies the normalization cost of this explicit counterterm without demanding a trace on the entire faithful operator quotient.
