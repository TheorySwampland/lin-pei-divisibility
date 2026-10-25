# Root collision and coefficient-bar obstruction

Research date: 2026-10-25. The [entry](../ENTRY.md) and current next step were reread for batch 34 from `f44c147`. At the node, an actual two-mark sphere functional detects the prescribed old boundary of \(Q(\mathbf1)\) in the full new current module bar. Therefore the geometric root correction cannot map to the existing current-coefficient Hochschild bar by a map extending its actual current and old-face comparison. The obstruction uses every allowed new current, including the dual-current action; it is not limited to the scalar subdiagram.

A separate full nodal detector proves that the integrated logarithmic tail from the preceding batch survives all ordinary current-bar boundaries and has a nonzero free-\(C\) multiple. Its nodal class has infinite \(R\)-order, however, so it cannot alone be the torsion kernel component prescribed by the original \(\Gamma,Z\) relation. These results identify a concrete failure of this associative target and a concrete restriction on the tail candidate. They do not assert that the full native collision class vanishes.

## The actual nodal current data

Work over the standing separated-mark nodal base \(S_0\), with \(t\) and \(1-t\) invertible. Keep

\[
W=A\oplus\epsilon U,\qquad
W_{\rm main}=A\oplus\epsilon M,\qquad
W_{\rm aux}=A_I^\circ\oplus\epsilon U,\qquad
M=U/C,
\]
\[
I_0=C_0=dR\mathbf1,\qquad U_0=R\mathbf1.
\tag{1}
\]

The integrated dual labels remain in \(U\). The ordinary current algebra is enlarged by its actual abelian dual-current ideal; call the full labelled Lie algebra \(\mathfrak g\). It includes the actual auxiliary-pole currents and the original node gluing. No passage to the operator image is made.

Write

\[
\mathsf A=U_{S_0}(\mathfrak g),\qquad
\mathsf N=\mathsf M\otimes_{S_0}\mathsf A,\qquad
\mathsf E=\mathsf A\ltimes\mathsf N.
\]

The relevant absolute current complexes are

\[
\mathcal B_{\rm new}=\mathcal B(\mathsf A,\mathsf M),\qquad
\mathcal D_{\rm new}=C_\bullet(\mathsf A,\mathsf N),\qquad
\mathcal C_{\rm new}=C^{(1)}_\bullet(\mathsf E).
\tag{2}
\]

Their actual maps are \(j:\mathcal B_{\rm new}\to\mathcal D_{\rm new}\), coefficient-root inclusion \(i\), signed rotation \(r\), and counit map \(\pi\), with

\[
J=ij,\qquad \rho=\pi r,\qquad \rho J=1.
\tag{3}
\]

Absolute and old-relative complexes are distinguished below. In particular an absolute filling of a prescribed old face is not replaced by a shifted old-source cell.

## A full two-mark functional detects the old scalar current

The [two-mark coefficient calculation](nodal-two-mark-coefficient-functional.md) gives actual invariant functionals

\[
\boxed{
\begin{aligned}
\Phi_1(a\otimes b)
&=\operatorname{pr}_{\epsilon\mathbf1}
  Y_W(a,1-t)t^{L_0}b\pmod d,\\
\Phi_0(a\otimes b)
&=\operatorname{pr}_{\mathbf1}
  Y_W(a,1-t)t^{L_0}b.
\end{aligned}}
\tag{4}
\]

Here \(\Phi_1\) is supported on physical color one and \(\Phi_0\) on color zero. The factor \(t^{L_0}\) is the actual conversion from the auxiliary coordinate \(z/t-1\). Omitting it would give an incorrect Ward identity even for the old holomorphic stress current.

Every homogeneous coefficient in (4) is an integral mode coefficient multiplied by powers of \(t\) and \(1-t\). The main \(\epsilon C\)-ambiguity has scalar output in \(C_0=dR\mathbf1\), so \(\Phi_1\) descends to the actual main quotient. It takes value one on both \(\epsilon\bar{\mathbf1}\otimes\mathbf1\) and \(\mathbf1\otimes\epsilon\mathbf1\); therefore it respects the actual Cauchy transport between these two color positions.

For every allowed new ordinary or dual current \(x\), the actual residue Ward identity gives

\[
\boxed{\Phi_i(xm)=0\qquad(i=0,1).}
\tag{5}
\]

At the two node branches the positive-weight state components annihilate the vacuum. The actual opposite-coordinate operation preserves positive weight and fixes both scalar states. The ordinary and dual scalar node residues cancel in their respective sectors. Thus the proof of (5) includes the full node contribution, rather than discarding it. Auxiliary poles change the marked residues but do not create a node pole outside the prescribed extension.

The scalar part of the node action also gives Lie characters

\[
\chi_0(E_d)=1,\qquad
\chi_1(K_{\mathbf1})=1,
\qquad
E_d=d\mathbf1\,dz/z,\quad
K_{\mathbf1}=\epsilon\mathbf1\,dz/z.
\tag{6}
\]

The first character is the ordinary scalar node residue divided by its allowed lattice basis \(d\); the second is the free dual scalar residue. Positive-weight currents have zero node vacuum action. On the node vacuum span \(S_0\mathbf1\oplus S_0\epsilon\mathbf1\), the remaining actions are commuting scalar and dual-scalar multiplications. Hence both characters kill actual Lie brackets. Ordinary unary images have zero scalar residue. This argument applies to the full two-mark current algebra, not only its old subalgebra.

Extend \(\chi_0\) to the augmented algebra map

\[
\alpha_0:\mathsf A\longrightarrow S_0[e],
\qquad x\longmapsto\chi_0(x)e,
\]

and put \(\ell_0(a)=[e]\alpha_0(a)\). Thus

\[
\ell_0(ab)=\varepsilon(a)\ell_0(b)+\ell_0(a)\varepsilon(b).
\tag{7}
\]

The actual current-to-module-bar convention sends \([x;m]\) to \(-m[x]\). Define

\[
\boxed{\mathcal D(m[a])=-\Phi_1(m)\ell_0(a)
\in S_0/dS_0.}
\tag{8}
\]

Equations (5) and (7) show directly that \(\mathcal D\beta=0\). For example, on a two-bar the two augmentation terms in (7) cancel the two endpoint terms of the module-bar boundary. No extension of a scalar functional by injectivity or choice of basis is used.

For the original old scalar current with main color,

\[
\mathfrak e_1
=-i_{\rm main}(\bar{\mathbf1})[E_d]
\in\mathcal B_{{\rm new},1},
\]

one has

\[
\boxed{\mathcal D(\mathfrak e_1)=1\pmod d.}
\tag{9}
\]

In particular, this old class remains nonzero after inclusion into the full new current module bar. This is stronger than its previously established nonvanishing in the old bar alone.

## The geometric root correction has no such absolute bar image

The actual root-correction chain has the already computed full boundary

\[
b_{\rm coll}Q(\mathbf1)=i[E_d;\epsilon\bar{\mathbf1}].
\tag{10}
\]

Its kernel is

\[
L_t(x,y)=Z(x/y)-Z(x/t)+Z(y)-Z(t).
\]

The auxiliary and diagonal faces cancel using the true product \(d\mathbf1\cdot\epsilon\mathbf1=d\epsilon\mathbf1\), and the remaining old face is precisely (10).

Suppose an actual comparison extended the given ordinary-current map and sent \(Q(\mathbf1)\) to an absolute chain \(p_Q\in\mathcal C_{{\rm new},2}\), retaining that old face. It would satisfy

\[
bp_Q=J\mathfrak e_1.
\tag{11}
\]

Apply the actual chain retraction \(\rho\) and the cochain (8). Since \(\mathcal D\beta=0\), equation (11) would imply

\[
0=\mathcal D\beta\rho p_Q
=\mathcal D\rho J\mathfrak e_1
=1\pmod d,
\]

a contradiction whenever \(d\) is nonunit. Hence

\[
\boxed{
\text{The prescribed }Q(\mathbf1)\text{ has no absolute image in }
\mathcal C_{\rm new}
\text{ extending its actual current boundary.}}
\tag{12}
\]

The conclusion also permits a chain-homotopic change of the current map: such a change adds an actual boundary to the right side of (11), which (8) kills. It therefore does not depend on one choice of current antisymmetrization.

A comparison over the full integral sewing ring, regular at the node and with the same constant source, would specialize to (11). Thus (12) excludes that full comparison as well. It does not exclude a map defined only on a positive sewing-parameter multiple of the source: the nodal detector kills such a multiple. No torsionfreeness in \(Q\) is asserted.

The obstruction is to this existing current-coefficient target. It does not imply that the genuine collision complex is inconsistent: its state-product face is exactly the additional relation realizing (10). Nor does it exclude a different native derived coefficient algebra that retains that multiplication.

## Relative-cone bookkeeping cannot replace the collision map

In the old-relative collision cone,

\[
\mathcal R_1=(Q(\mathbf1),-[E_d;\epsilon\bar{\mathbf1}])
\]

is the actual cycle, and its free scalar relation remains

\[
\boxed{d\mathcal R_1=(Q(d\mathbf1),0).}
\tag{13}
\]

Equation (12) concerns a map of the actual old/new diagram: the new collision chain maps to the new absolute bar, while the old chain maps through the prescribed old comparison. That is the comparison needed to compute its native coefficient-bar components from its faces.

The new [old collision-period calculation](nodal-old-collision-period.md), including its [vacuum fusion calculation](nodal-collision-vacuum-residue.md), extends the old scalar detector through the specified ordinary old two-field residue generators. Thus adding those established old collision relations does not erase the old scalar period in (13). That result has its stated paired-sewing and source scope; neither it nor the present current-bar detector identifies the complete derived old pushforward.

An arbitrary map between the total relative cones has more freedom. It could send \(Q(\mathbf1)\) to a shifted old-source cell, possibly plus an arbitrarily chosen closed two-chain. This supplies a formal cone differential but does not compute the image of the fused collision. It can also send \(\mathcal R_1\) to zero or to a chosen class without preserving its geometric origin. Such an assignment is not a repair of (12).

For the same reason, a scalar Moore generator annihilated by \(d\) cannot be identified with \(\mathcal R_1\) unless its relation cell actually fills \(Q(d\mathbf1)\). The original \(\Gamma,Z\), free \(C\hookrightarrow U\) relation, and root Tor data cannot be replaced by this freedom of total-cone maps.

Thus the three components of an actual image of \(Q\) in the decomposition of \(\ker\rho\) are not currently unknown coefficients of an available map: with the full prescribed scalar source, a map into this bar is obstructed already by (12).

## The integrated logarithmic tail survives the full nodal current bar

The same actual sphere data sharpen the status of the free-tail candidate. Combine the two characters in (6) into

\[
\alpha:\mathsf A\longrightarrow A_{\rm sc}=S_0[e,k],
\qquad
x\longmapsto\chi_0(x)e+\chi_1(x)k.
\tag{14}
\]

Using the ordinary functional \(\Phi_0\), define

\[
\Psi_{\mathsf N}(m\otimes a)=\Phi_0(m)\alpha(a).
\tag{15}
\]

Equation (5) and the Hopf counit identity make (15) a bimodule map to the regular \(A_{\rm sc}\)-bimodule. For instance,

\[
\sum\Phi_0(a_{(1)}m)\alpha(a_{(2)}u)
=\Phi_0(m)\alpha(au).
\]

It therefore induces an actual coefficient-bar map

\[
\Psi_{\mathcal D}:\mathcal D_{\rm new}
\longrightarrow C_\bullet(A_{\rm sc},A_{\rm sc}).
\tag{16}
\]

No nonscalar current is set to zero independently of its bracket: the map is induced by the actual node characters and invariant coefficient functional.

On the target coefficient bar, the integral one-cocycle

\[
\lambda_e(n[a])=n\,\partial_ea
\tag{17}
\]

kills boundaries by the Leibniz rule. Therefore

\[
\boxed{
\mathcal L=\lambda_e\Psi_{\mathcal D}re:
\mathcal C_{{\rm new},2}\longrightarrow S_0[e,k]
}
\tag{18}
\]

kills every two-boundary. The sign identity \(re\,b=-b\,re\) is sufficient; no division or Hochschild–Kostant–Rosenberg normalization is needed.

For the actual horizontal integrated-tail cycle

\[
\eta_{\log}
=Bi\bigl((\mathfrak v\otimes K_{\mathbf1})[E_d]\bigr),
\tag{19}
\]

the integral identity \(reBi=1\) gives

\[
\boxed{\mathcal L(\eta_{\log})=k,\qquad
\mathcal L(d\eta_{\log})=dk\ne0.}
\tag{20}
\]

Thus both the tail and its free-\(C\) multiple survive all full nodal current-bar boundaries. This improves the preceding restricted scalar-subdiagram detector.

The original old source has physical color in its main coefficient and only ordinary current labels. Its image is killed by \(\Phi_0\), so (18) vanishes on the actual old inclusion and extends to the old-relative cone. The survival statement in (20) holds there as well. It is not a statement about adding arbitrary native collision relations; (10) already shows that those add relations missing from the bar.

## The free tail cannot by itself preserve a torsion connecting class

The target \(S_0[e,k]\) is \(R\)-torsionfree. Hence (20) proves that \(\eta_{\log}\) has infinite \(R\)-order, even after the actual old-relative current quotient.

For a genuine native comparison preserving the specified finite connecting data, suppose

\[
Z=[a\eta],\qquad mZ=0
\]

with nonzero scalars \(a,m\in R\). Then \(am[\eta]=0\), so every \(R\)-linear map from its homology class to an \(R\)-torsionfree target must vanish. Applying (18) gives the necessary condition

\[
\boxed{\mathcal L(\eta)=0.}
\tag{21}
\]

Consequently an unscaled nonzero scalar multiple of \(\eta_{\log}\) cannot alone be that prescribed torsion kernel class. Other actual components would have to cancel its detected free value. The three-summand decomposition remains useful for locating such a cancellation; it cannot supply one by itself.

This is a nodal restriction. Positive powers of the sewing parameter have zero nodal specialization, and (21) does not decide their full-sewing behavior. The \(Q^2\) pole-current return remains a possible source of further relations at positive sewing order, with every nonvacuum and integrated-current return retained.

The concrete outcomes are (12) and (20): the current-coefficient bar does not admit the prescribed full scalar root-collision map, while its horizontal integrated tail survives the full nodal current system as a free class. Neither result cancels the selected phase. A viable continuation must change the coefficient comparison to retain the actual fused multiplication, or construct a justified comparison on a more restricted positive-sewing source together with all its free-lift and connecting relations.
