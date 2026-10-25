# Native face representative of the relative period

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full and the current research status inspected. The actual auxiliary action gives a specified cochain on every degree-one color placement. Its coboundary supplies a closed degree-two representative of the original selected cofiber period, with explicit values on ordinary current, moved-color, product, fused, and old faces. Under the existing linking normalization condition, its selected value is carried entirely by actual collision faces rather than the formal source component. This is a change of representative in the original relative complex, not a new carrier or an arithmetic cancellation. The associated finite cyclic counterterm in the current bar is exact, so it cannot replace this degree-two source-relative class.

## The actual action defines all degree-one values

Retain

\[
W=A\oplus\epsilon U,
\qquad W_{\rm main}=A\oplus\epsilon M,
\qquad M=U/C,
\]
\[
J=I\oplus\epsilon U,
\qquad W_{\rm aux}=A_I^\circ\oplus\epsilon U,
\qquad I_0=dR\mathbf1.
\tag{1}
\]

The integrated and auxiliary dual colors remain free. In particular a dual \(C\)-label is not set to zero merely because its main action factors through \(M\).

Let \(h\in\widehat H_I\) be an actual linking element. For an ordinary allowed current \(J\), put

\[
\tau_J(a)=\frac{\operatorname{pr}_0(Y_Ja)}d,
\qquad a\in A_I^\circ.
\tag{2}
\]

This is integral because the actual auxiliary action has scalar output in \(dR\mathbf1\). Define the degree-one cochain \(F_h\) on the full one-color current carrier by

\[
\boxed{
F_h([J;\epsilon u\otimes a])
=\tau_J(a)B(u,h)\pmod R.
}
\tag{3}
\]

Its value is zero on an ordinary current with an auxiliary-color coefficient, and on a dual current with a color-zero coefficient. These are assignments on the actual direct summands of the physical color decomposition; they require no extension of a linear functional to an unspecified larger vector space. On the old relative summand, set the value to zero.

Every old ordinary current is regular at the auxiliary mark and kills its vacuum. Thus (3) vanishes on the old-current inclusion. The scalar extraction uses the actual action, so translation-null and current relations are respected. Formula (3) is precisely the previously normalized face cochain on its original orientation, now with all other degree-one color placements specified.

The [action counterterm construction](relative-state-counterterm.md#an-extension-determined-by-the-actual-action) also extends (3) to all ordinary enveloping words. It uses the same scalar extraction and proves integrality from the actual ideal action. No scalar-current label is divided, and no faithful operator quotient enters.

## Its degree-two values retain every physical face

Let \(Y\) be the actual old-relative colored collision diagram, with differential \(d_Y\). Define

\[
\boxed{\mathcal A_h=-F_h d_Y:Y_2\longrightarrow K/R.}
\tag{4}
\]

This cochain is determined by actual state actions on the full boundary, including its fused face. It is not an assignment only to the ordered face.

For two ordinary currents and a main-color coefficient, the exact value is

\[
\boxed{
\mathcal A_h([J,K;\epsilon u\otimes a])
=-\tau_J(a)B(X_Ku,h)
+\tau_K(a)B(X_Ju,h).
}
\tag{5}
\]

The auxiliary commutator terms cancel by the actual identity
\(\tau_{[J,K]}(a)=\tau_J(Y_Ka)-\tau_K(Y_Ja)\).

For an ordinary current \(J\), a dual current \(K\), and color-zero coefficient \(a\otimes b\), use the ordered convention
\(d[J,K;m]=[J;Km]-[K;Jm]-[[J,K];m]\).
Then

\[
\boxed{
\mathcal A_h([J,K;a\otimes b])
=-\tau_J(b)B(X_Ka,h).
}
\tag{6}
\]

The main action of \(K\) gives the term displayed. Its auxiliary action lies in the free auxiliary-color summand, on which (3) is zero; the bracket and the other ordered current both have a dual label, also with zero value under (3). These zero values do not delete their states or chains. For a literal dual \(C\)-label, its main output is zero in \(M\), so (6) vanishes while its auxiliary and integrated data remain present.

On the genuine global product homotopy, including all three old-current correction families,

\[
d_Y H_{b,a}(u)=\kappa_{b,a}(u)-\sigma(c_0,u),
\]

the [complete face calculation](global-face-correction-period.md#compatibility-with-every-product-face) gives

\[
\boxed{\mathcal A_h(H_{b,a}(u))=0.}
\tag{7}
\]

In particular the ordered and fused faces have the same value \((c_0/d)B(u,h)\); their cancellation in (7) is established by their actual actions. It is not a rule discarding the fused OPE state.

For the actual color-moving unit primitive,

\[
\widehat P(v)=(P(v),-\Omega(v)),
\qquad d_Y\widehat P(v)=\sigma(\bar v),
\]

one obtains

\[
\boxed{\mathcal A_h(\widehat P(v))=-B(\bar v,h).}
\tag{8}
\]

The old scalar current has zero auxiliary vacuum action, so the old correction contributes zero to the cochain. The two cancelling dual-current faces in the geometric primitive also have their prescribed zero values under (3). Its scalar endpoint gives exactly (8).

The horizontal old-current primitive \(C_0(v)\) has boundary \(-i\Omega(v)\), hence

\[
\boxed{\mathcal A_h(C_0(v))=0.}
\tag{9}
\]

The degree-two old scalar path \(A_2(w)\) likewise has zero value, since its boundary is an old scalar current with auxiliary vacuum. Thus the [old lift relation](old-collision-lift-transgression.md) \(dR(v)=dC_0(v)-A_2(K_0\bar v)\) retains both of its terms with compatible cochain values. No division by \(d\) is used to remove its integral lift period.

Finally,

\[
\boxed{\mathcal A_h d_Y=0}
\tag{10}
\]

on every actual degree-three collision relation, because \(d_Y^2=0\). This uses the genuine differential containing all marked, diagonal, and old faces. Replacing it by a partial operator boundary would not establish (10).

## The original cofiber receives the closed relative cochain

Keep the actual selected free carrier and relation module

\[
\widetilde T=A_n\otimes_R U_n,
\qquad N=A_n\otimes_R C_n,
\qquad T=\widetilde T/N.
\tag{11}
\]

The original cycle assignment is \(q:T[1]\to X\), with \(j:X\to Y\). Its free resolution has \(P_2=N\to P_1=\widetilde T\), and the actual map is

\[
f_1=jq\pi,\qquad f_2=0.
\]

Use the original cone convention

\[
\operatorname{Cone}(f)_r=Y_r\oplus P_{r-1},
\qquad d(y,t)=(d_Yy+f t,-d_Pt).
\tag{12}
\]

The actual primitive \(H:\widetilde T\to Y_2\) has \(d_YH=jq\pi\), and therefore

\[
\Gamma_{\widetilde t}=(-H(\widetilde t),\widetilde t)
\]

is the original degree-two selected cycle. No Connes transgression is substituted for it.

Let

\[
\ell(p\otimes\bar w)=\lambda\nu B(w,p)\pmod R
\tag{13}
\]

be its established selected functional. Define the explicit state correction

\[
\boxed{\Delta_h=\ell-F_hjq:T\longrightarrow K/R.}
\tag{14}
\]

On the conformal current carrier this is the actual linking coefficient

\[
\Delta_h(p\otimes\bar w)
=B\left(w,\lambda\nu p-\frac{c_0(p)}d h\right)\pmod R.
\tag{15}
\]

It belongs to the allowed state-correction domain already proved for the selected pairing. The corresponding degree-two relative cochain is

\[
\boxed{
\Theta_h(y_2,\widetilde t)
=-F_h(d_Yy_2)+\Delta_h(\pi\widetilde t).
}
\tag{16}
\]

It is closed on the actual cofiber. A useful direct proof also identifies its class. The original source functional is
\(\Theta_{\rm src}(y_2,\widetilde t)=\ell(\pi\widetilde t)\).
Regard \(F_h\) as a degree-one cochain on the cone by its \(Y_1\)-component. Then

\[
\boxed{\Theta_h=\Theta_{\rm src}-d_{\rm Cone}^{\,*}F_h.}
\tag{17}
\]

Its two components are exactly (4) and (14). This proves closure and shows that changing \(h\) changes only the representative by a specified relative coboundary. It does not enlarge the source or assert a trace on the full faithful operator quotient.

Evaluation on the original cycle is exact:

\[
\boxed{
\Theta_h(\Gamma_{\widetilde t})
=F_hjq(\pi\widetilde t)+\Delta_h(\pi\widetilde t)
=\ell(\pi\widetilde t).
}
\tag{18}
\]

In particular the canonical coevaluation has value \(\mu=\lambda\nu d_n\).

## When the physical faces carry the whole selected value

The preceding construction works for every allowed \(h\); no endpoint normalization is assumed in (16). To put the entire selected value on the physical face component, retain the exact existing linking condition. Write

\[
v_0=(\lambda/d)L_{-n}\mathbf1\pmod C,
\qquad v_n=f_{2,n+1}(t,Q)v_0.
\]

An \(h_0\in H_{I,n}\) with \(B(v_0,h_0)=\mu\) exists precisely when

\[
\boxed{\operatorname{Ann}_R(v_0)\,\mu=0.}
\tag{19}
\]

If it exists, set \(h_t=f_{2,n+1}^{-1}h_0\). The scalar factor is an actual geometric unit, not an inverted arithmetic denominator. For the canonical selected element \(e\in T\), the established product-face calculation gives

\[
F_{h_t}jq(e)=B(v_n,h_t)=\mu,
\qquad \Delta_{h_t}(e)=0.
\tag{20}
\]

Thus (16) has no source correction on the selected line, and its value \(\mu\) is supplied by the actual color-moving primitive (8). Pointwise equality on all of \(T\) is neither required nor claimed: (15) retains the allowed state-dependent correction on other inputs.

If (19) fails, the same closed representative exists, but a nonzero part of the selected value remains in the explicitly displayed source correction. The free-color discrepancy alone does not manufacture an \(h_0\) violating the finite linking condition.

When an actual ordinary-current filler \(p_\sigma\) of the endpoint is available, (4) has the equally concrete value

\[
\boxed{d_Yp_\sigma=\sigma(v_n)\quad\Longrightarrow\quad
\mathcal A_{h_t}(p_\sigma)=-\mu.}
\tag{21}
\]

The [divided-translation endpoint construction](divided-translation-endpoint-filler.md) supplies such a filler on its stated weight sector, while retaining its integrated \(C\)-lift period. Equation (21) therefore places the same obstruction on an actual current two-chain in that sector; it does not infer ordinary closure of \(F_{h_t}\) from existence of the filler.

## Free lift and root periods remain actual chains

For \(n\in N\), the integral primitive has \(H(n)\in Z_2(Y)\). Hence

\[
\Theta_h(H(n),0)=\mathcal A_h(H(n))=0.
\tag{22}
\]

The same holds for \(P(c)\), \(C_0(c)\), and any other actual closed lift-change two-chain. Their values are zero because (4) is evaluated on their true boundaries, not because those cycles were removed from the complex. This keeps the full lift-period extension of the original cofiber.

The root coefficient resolution remains \(Q_M=(C\to U)\). For \(\bar v\in M[d]\), its cycle \((dv,-v)\) remains in \(\operatorname{Cone}(d:Q_M\to Q_M)_1\). Neither (3) nor (16) replaces the allowed scalar label \(d\mathbf1\) by \(\mathbf1\), or evaluates the tensor \(dR\otimes M\) by multiplication by \(d\). The full root kernel therefore remains source data. No root rotation on that kernel is constructed here.

All formulas use the actual global current coefficients over the separated-mark sewing ring. Chart and coefficient restrictions apply to them literally. The full scalar Tate class and its deck primitive have not been replaced by a nodal residue. Conversely, these cochains do not supply a new map from that scalar class into the native collision complex.

The chosen \(h_t\) is not automatically horizontal by itself: \(dh_t=-d\log f_{2,n+1}\,h_t\). Its pairing with \(v_n=f_{2,n+1}v_0\) is constant, as in (20). An absolute marked-parameter comparison must retain both terms; no scalar gauge is used to declare the individual cochain flat.

## The finite cyclic correction has a different total value

The [actual current-bar counterterm](relative-state-counterterm.md) provides a useful comparison. With the genuine bar retraction \(\rho\), Euler contraction \(e\), and state-action cochain \(\phi_0\), it gives

\[
\phi_1=-\phi_0be,
\qquad \phi_0b+\phi_1B=0.
\]

That construction retains the free colors and old source, but its whole cyclic cochain is explicitly exact:

\[
\Phi=\Xi D,
\qquad \Xi(x_0+ux_2+\cdots)=\phi_0e(x_2).
\tag{23}
\]

For an actual endpoint filling, its higher component has value \(-\mu\) and cancels the leading \(\mu\). Thus it cannot be substituted for the degree-two relative class (16). In (17), the nonzero source normalization is precisely what prevents the physical coboundary \(-F_hd_Y\) from being a relative coboundary by itself.

The positive conclusion is a fully specified native face representative of the original relative period, including its state correction and free lift behavior. Its values need not be integral: (8), (20), and (21) retain the selected fractional period. No actual holomorphic multiplication relation has yet made this class vanish in the fixed relative complex. Proving such a relation, with the fused face, root kernel and prescribed cyclic connecting data retained, is still the arithmetic step; the closed representative itself does not prove Lin–Pei divisibility.
