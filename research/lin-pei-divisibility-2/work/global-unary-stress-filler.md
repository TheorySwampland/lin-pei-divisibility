# Global unary stress filler

Research date: 2026-10-25. The [entry](../ENTRY.md) and [next step](status.md#next-step) were read for batch 32 from \(\mathtt{2e9d65c}\). The two translation-null terms in the [full Tate stress reduction](full-tate-stress-lift-reduction.md) have explicit integral primitives in the ordinary global Spencer complex. Their products with the retained scalar current give actual degree-three geometric unary chains. The scalar constant kernel, its primitive ambiguity, and the free coefficient resolution remain present.

This fills the displayed null terms in a specified geometric unary configuration complex. It does not supply an ordinary current-bar filler, a quasi-isomorphism from that bar, or a native cyclic comparison preserving the selected degree-two period. After these unary corrections, the nodal stress relation leaves one explicit nonvacuum coefficient cycle.

## The actual ordinary unary complex

Use the supplied free state lattices \(U\) and \(C\subseteq U\), their integral coordinate operations, and the accepted old Tate curve with its retained marked pole. Let \(\mathscr S_L^0\) be the actual global raw state sections for \(L=U,C\), regular in the prescribed node extension and allowed the old marked poles. Let \(\mathscr S_L^1\) be the corresponding current sections with values in the relative dualizing sheaf. All completions are \(Q\)-adic with coefficientwise finite conformal support.

The ordinary connection gives the two-term complex

\[
\boxed{
\mathscr K_L=
\bigl(\mathscr S_L^0
\xrightarrow{\ \nabla\ }\mathscr S_L^1\bigr).
}
\tag{1}
\]

For degree bookkeeping below, raw state zero-forms have internal degree one, and current one-forms internal degree zero. An integrated field adds one to this internal degree: a zero-form field has total degree two and a current field has total degree one.

On an ordinary coordinate patch,

\[
\nabla=d+T\,dz.
\tag{2}
\]

This is the ordinary order-one connection already used for the accepted current relations. It is not a Hasse-saturated quotient. The characteristic-zero unary connection is also the one used in [Nafcha II, §4.2](https://arxiv.org/html/2606.13986v2#S4.SS2). Here the integral assertion is only the explicit complex (1), its supplied coordinate gluing, and the chains constructed below; no integral factorization theorem is inferred from that source.

For homogeneous \(v\in L_k\) and an actual old elliptic coefficient \(h\), define the global zero-form in its ordinary-coordinate realization by

\[
\boxed{\mathsf u_v(h)=\epsilon v\,z^k h(z,Q).}
\tag{3}
\]

In the logarithmic state frame, this is simply the section \(\epsilon v h\). The connection gives

\[
\boxed{
\nabla\mathsf u_v(h)
=J_{\epsilon Tv}(h)
+J_{\epsilon v}\bigl((D+k)h\bigr)
=:\mathcal N_v(h),
\qquad D=z\partial_z.
}
\tag{4}
\]

Equation (4) is an equality of raw sections, not a statement that its right side is zero. For a scalar state \(m\mathbf1\),

\[
\boxed{
\mathsf u_{m\mathbf1}(G)=\epsilon m\mathbf1\,G,
\qquad
\nabla\mathsf u_{m\mathbf1}(G)
=J_{\epsilon m\mathbf1}(DG).
}
\tag{5}
\]

Thus the scalar term \(\mathcal N_{m\mathbf1}(G)\) and the state term \(\mathcal N_c(R_*-30PV)\) from the preceding stress calculation have the specified primitives (5) and (3). Their kernels \(G,R_*,P,V\) are the actual integral old functions already constructed there. Only seven is inverted in the coefficients of \(G\), and seven is a unit at both primes under consideration.

## The primitive extends through the node

On the node chart

\[
\mathscr B=S[[Q,z,w]]/(zw-Q),\qquad
\lambda_{\rm node}=dz/z=-dw/w,
\]

write

\[
\delta=z\partial_z-w\partial_w,\quad
K_0=T+L_0,\quad
\gamma=e^{L_1}(-1)^{L_0}.
\tag{6}
\]

The accepted [node transport](nodal-current-transport.md#the-local-logarithmic-extension) gives the actual branch realizations

\[
Fv\longmapsto
\bigl(Fz^{L_0}v,\;F w^{L_0}\gamma v\bigr),
\]

and the integral connection

\[
\boxed{
\nabla(Fv)=\bigl((\delta F)v+F K_0v\bigr)\lambda_{\rm node}.
}
\tag{7}
\]

Its compatibility follows from
\(\gamma K_0\gamma^{-1}=-K_0\) and the sign change of \(\lambda_{\rm node}\). No power of \(Q\) is inverted. Every coefficient \(h\) in (3) belongs to the regular old node ring, so (3), not just its differential, is a section of this extension.

For the conformal label \(c=(m/\kappa)\omega\), one has \(L_1c=0\) and

\[
\gamma c=c,\qquad
\gamma (T+2)c=-(T+2)c.
\tag{8}
\]

The scalar primitive has \(\gamma(m\mathbf1)=m\mathbf1\). These formulas make the node gluing of the two selected primitives completely explicit. The nonprimary term \(Tc\) in their differentials is retained by (8).

The same statement holds coefficientwise at a sewing truncation. The old functions and the logarithmic frame are invariant under the Tate deck transition; therefore their zero-form primitives descend before applying the connection. The primitive is not obtained by choosing a quasiperiodic antiderivative such as \(Z\).

At a fixed old root \(r\), use its normalized coordinate \(s=z/r\) in (3). The formula is then \(\epsilon v\,s^k h(s,Q)\), with the same connection and the same integral branch transition. This proves coordinate covariance for the primitive at every fixed root. It does not construct a permutation moving the root state into the field list.

## The signed two-variable filler

Let \(e=E_d\), with the original scalar label \(d\mathbf1\), and let \(\mathfrak v\) be the actual vacuum pair. The current \(e\) is central and acts by zero on the full two-mark coefficient module. For a zero-form \(u\) of total degree two with \(\nabla u=N\), define

\[
\boxed{
\mathsf U_e(u)
=-\mathfrak v[e|u]-\mathfrak v[u|e].
}
\tag{9}
\]

These symbols denote the two actual ordered external products on the two-point configuration space. The first factor has its original scalar one-form kernel; the zero-form factor is the actual section (3) or (5). They are not formal cells specified only by a desired boundary.

The tensor differential uses the total field degrees. Consequently,

\[
d(e|u)=-e|N,\qquad d(u|e)=N|e.
\]

Thus

\[
\boxed{
d\mathsf U_e(u)
=\mathfrak v[e|N]-\mathfrak v[N|e]
=A_2(\mathfrak v;e,N).
}
\tag{10}
\]

The plus between the two primitive orderings in (9) is necessary. Antisymmetrizing those zero-form terms with the same signs as two ordinary current entries would give the wrong differential. There is no division by two.

There are no omitted faces in (10). The external product kernel has no moving-diagonal pole, and the scalar field has no nonnegative products with the other state, so its collision face vanishes. The scalar marked action is zero. A zero-form factor has no marked residue face before its Spencer differential; after that differential, the whole connection image has zero marked residue by the actual translation identity. Both node representatives extend by (7), and their current residues obey the accepted full forward sewing. No node branch is discarded separately.

The same construction works with \(e=D_{d\mathbf1}\). Its separate actions \((-d,+d)\) are retained, and their sum is zero on the coefficient tensor product. All formulas continue to use its actual global Cauchy coefficient.

Equations (3), (5), and (9) therefore give explicit geometric degree-three primitives of both null-current terms in the stress relation. They do not give degree-three words in the original ordinary enveloping-algebra bar: (9) contains a genuine state zero-form field.

## The corrected full Tate stress relation

Keep the notation of [the full Tate calculation](full-tate-stress-lift-reduction.md): \(c=(m/\kappa)\omega\in C\), \(\lambda\omega\in I\), \(k_g=J_{\epsilon c}(g)\), and

\[
c_4=1-48a_4,\qquad
H=R_*-30PV.
\]

Its geometric-adjoint three-chain \(\mathscr F\) has boundary

\[
\begin{aligned}
\beta\mathscr F={}&
\lambda c_4q_0(c)+\lambda j e_0(c)
-\lambda n_0(m;G)\\
&+\lambda\alpha q_0(m\mathbf1)
-\lambda\gamma_0e_0(m\mathbf1)
-30\lambda A_2(i_1(K_0\omega);E_d,k_V).
\end{aligned}
\tag{11}
\]

Here \(\gamma_0\) denotes the scalar coefficient called \(\gamma\) in that note, to distinguish it from the node transition in (6). Its raw OPE representative has the additional term \(\lambda A_2(\mathfrak v;E_d,\mathcal N_c(H))\).

The two actual unary corrections are

\[
\boxed{
\lambda\mathsf U_{E_d}(\mathsf u_{m\mathbf1}(G)),
\qquad
-\lambda\mathsf U_{E_d}(\mathsf u_c(H)).
}
\tag{12}
\]

The first cancels the negative scalar null term in (11). The second cancels the positive raw OPE null term when that representative is used. After those corrections the remaining boundary is exactly

\[
\boxed{
\lambda c_4q_0(c)+\lambda j e_0(c)
+\lambda\alpha q_0(m\mathbf1)
-\lambda\gamma_0e_0(m\mathbf1)
-30\lambda A_2(i_1(K_0\omega);E_d,k_V).
}
\tag{13}
\]

This is a comparison on the specified stress and unary chains. It does not assert that the entire raw OPE complex has been identified with an associative current bar.

## The nodal remainder is a single coefficient cycle

At \(Q=0\), use \(x=(z-1)^{-1}\), \(P=x(x+1)\), and the integral mixed stress combination from [the nodal calculation](full-tate-stress-lift-reduction.md#an-integral-cancellation-of-the-nodal-scalar-period). Its geometric current representative is

\[
-35\mathscr B_1+36\mathscr B_3
=\lambda J_{\epsilon c}(P)
+\lambda\mathcal N_{m\mathbf1}(H_{\rm mix}),
\]

where

\[
H_{\rm mix}
=560x^9+1575x^8+840x^7
-1330x^6-1680x^5-525x^4.
\tag{14}
\]

The raw OPE correction is \(\lambda\mathcal N_c(H_{\rm raw})\), with

\[
H_{\rm raw}
=-35F+36F_3-1050P^2x+1260P^2x^3.
\tag{15}
\]

All these polynomials have equal values at the two node branches. Apply (9) to the primitives of both null terms, with negative signs to cancel their positive occurrences. The resulting actual degree-three unary/configuration chain \(\widehat{\mathscr F}_{\rm mix}\) has boundary

\[
\boxed{
d\widehat{\mathscr F}_{\rm mix}
=-\lambda q_0(c)
+210\lambda
A_2\!\left(
i_1(K_0\omega);E_d,
J_{\epsilon c}\!\left(Px(6x^2-5)\right)
\right).
}
\tag{16}
\]

Thus the scalar period and both retained null terms can be removed by explicit chains in this ordinary geometric unary extension. The remaining coefficient state in (16) is \(K_0\omega\) at the fixed main mark. It is not the boundary of an integrated-field Spencer zero-form.

The [nonvacuum transfer obstruction](nonvacuum-stress-transfer-obstruction.md) gives an actual integral detector for the corresponding coefficient remainder. It shows why adding arbitrary finite divided translates to the holomorphic stress-current argument does not supply the missing filler. Pole-current actions or further actual coefficient-state relations remain possible.

## The kernel and the primitive ambiguity remain

The ordinary unary complex is not replaced by its quotient in degree zero. On the actual free state lattice,

\[
\boxed{
\ker(\nabla:\mathscr S_U^0\to\mathscr S_U^1)
=S[[Q]]\,\epsilon\mathbf1,
}
\tag{17}
\]

and on \(C\) its kernel is \(S[[Q]]\,\epsilon C_0=S[[Q]]\,d\epsilon\mathbf1\).

Here is a direct proof using the specified completion. In a coefficient with finite conformal support, take the highest positive state weight occurring in a horizontal zero-form. The next-weight component of (7) is its \(T\)-image. The operator \(T\) is injective on every positive-weight space in characteristic zero. Indeed \(Tv=0\) makes \(Y(v,z)\) constant; locality then makes that constant operator commute with \(L_0\), which forces a positive-weight \(v\) to vanish. The free lattice embeds in that characteristic-zero space, so the same kernel assertion holds integrally. Descending through the finitely many weights leaves only the scalar state. Its coefficient is killed by \(\delta\), hence is constant along the curve. On the node this follows directly from its Laurent monomials; globally it follows from the same identity on the connected smooth open. The argument applies to each \(Q\)-coefficient and each finite truncation.

Consequently another primitive of the same retained null current can differ from (3) or (5) by an arbitrary scalar constant zero-form. As an integrated unary field that difference has total degree two. Its product with \(E_d\) changes (9) by a closed degree-three chain. Neither ambiguity is erased.

This is the ordinary Spencer kernel, not the Hasse-saturation comparison from [the integral unary bar](integral-derived-sewing.md#the-first-unary-arithmetic-comparison). No operation here replaces its scalar generator by a fraction or inverts the residue characteristic. The [old unary source calculation](old-unary-source-period.md) tracks the resulting degree-two constant class in the actual coefficient resolution.

## Coefficient and root compatibility

The primitive assignments are linear on the actual free labels. In particular,

\[
\mathsf u_{dv}(h)=d\,\mathsf u_v(h),\qquad
\nabla\mathsf u_{dv}(h)=d\,\nabla\mathsf u_v(h),
\tag{18}
\]

and the maps for \(C\hookrightarrow U\) commute literally. They never substitute the main quotient \(U/C\) for an integrated or auxiliary label.

For the retained root resolution \(Q_M=(C\to U)\), a root Tor representative \((dv,-v)\) is therefore carried to the actual pair

\[
\boxed{(\mathsf u_{dv}(h),-\mathsf u_v(h)).}
\tag{19}
\]

Its unary boundary is the corresponding pair of null currents, while its coefficient-resolution boundary is zero by (18). Thus the homotopy respects that representative and its full free resolution. It does not evaluate the allowed scalar tensor \(dR\otimes M\) by multiplication by \(d\).

The node and deck covariance proved above applies before taking these coefficient cones. This is enough to carry the displayed unary homotopies over the specified charts and at each fixed root. It is not a construction of the full cyclic root exchange.

## The original relative period is not cancelled

The [native face cochain](native-face-relative-period.md) depends on actual marked actions. It vanishes on the connection-image current (4), because that current has zero action at each mark, and in the dual-integrated placement its assigned value is zero as well. Hence extending the ordinary geometric complex by these actual unary chains is compatible with that face cochain. Its relative degree-two representative remains

\[
\Theta_{\rm src}-d^*F_h.
\tag{20}
\]

Its value on the original source cycle \(\Gamma\) is unchanged. This uses the unchanged source map and the actual differential of the new cells; it does not identify a degree-three unary primitive with \(\Gamma\), or prove that a previously nonzero source period is a boundary.

There is a separate cyclic limitation. The ordinary current-bar primitive may lie entirely in the canonical Hopf section, whereas a source-compatible native cyclic comparison needs the additional kernel component specified by the original degree-two connecting data. The geometric zero-form chains above have not been supplied with such a comparison. Their existence therefore does not furnish the missing nonzero class in the kernel of the bar retraction.

The established result is the integral geometric filling (9)–(12), with actual global node-compatible state sections, together with the explicit reduced nodal boundary (16). The scalar constant kernel, the coefficient-state remainder, the original old source, and the full root resolution remain. The universal current-bar and arithmetic vanishing questions are still open.
