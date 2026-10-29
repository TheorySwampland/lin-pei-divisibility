# The binary opposite-frame correction

Fourteenth-batch author derivation, awaiting independent review. There are three new explicit target comparisons. The original marked coevaluation has a bounded weighted-adjoint frame map, retaining its fifth and sixth normal terms. The already-contracted sixth endpoint has an exact node/Hodge multiplier whose difference from one is a specified primal state; an actual degree-two coefficient row moves that correction to the opposite leg without deleting its regular target endpoint. Finally, a global current on the smoothed family fills the translated-stress part of the frame return while retaining the opposite-node, moving-modulus, and auxiliary stress contributions.

These maps do not yet identify the full geometric marked coevaluation with the transported \(q_b\) carrier through normal order six. In particular the scalar genus-two evaluator remains unconstructed. The existing parameter-face filler and its regular endpoint are inputs, not repeated or set to zero.

The [entry](../ENTRY.md) was reread in full. Inputs are the [lifted binary overlap](binary-lifted-overlap.md), its [higher projective coefficients](binary-higher-projective-jet.md), the [original marked physical cap](binary-higher-physical-cap.md), the [full divided frame return](binary-complete-divided-return.md), and the [original quaternion coefficient/current cone](q8-current-hasse-comparison.md). Both \(n\) odd and \(n\equiv2\pmod4\) are retained; no division by \(n\) is used.

## The comparison direction

Write \(s'=sT\) for the new smoothing parameter and
\[
\gamma^*\lambda_{\rm old}=M\lambda_{\rm new}.
\]
The original physical comparison transports a new normal coefficient back to the old Hodge frame. Thus an already-contracted column
\(s'^jv_{\rm new}\lambda_{\rm new}^{12n}\) has the scalar factor
\[
\boxed{K_j=T^jM^{-12n}.}
\tag{1}
\]
The sign of the exponent of \(T\) is fixed by the accepted moved-CM calibration \(u^2M^{-12n}a_r^2f_{a_r}e=-rf_0\omega\). An old-to-new formula must invert both relevant transitions; one cannot invert \(T\) alone.

The actual node germs are
\[
u_{\rm old}=u\chi,\qquad
v_{\rm old}=\frac{v}{T\chi},\qquad
\chi=\frac{(A+Bu^2R)D_{\rm n}^2}{N_{\rm n}},
\tag{2}
\]
where
\[
D_{\rm n}=1+\frac{uv^3C_1}{T^3R},
\quad
N_{\rm n}=E+Q_0u^3R+Q_1u+
\frac{uv^2U_2}{T^2R}+
\frac{uv^4U_3}{T^4R^2}.
\tag{3}
\]
All powers of \(T\) remain. The physical right coordinate is the one obtained after the actual attachment translation; it has leading parameter \(q_2=v\). The leading original physical plumbing parameter is \(\epsilon=-s\).

At the specified lifted \(a=0\) boundary, put
\[
c^3=3,\qquad
\zeta^2+\zeta+1=0,\qquad
\theta=1+2\zeta,\qquad
u=-\theta/c.
\]
Then
\[
u^2=-c,\quad u^3=\theta,\quad u^6=-3,\qquad
T_0=u,\quad M_0=u^{-1}.
\tag{4}
\]
The opposite boundary germ is exactly the identity: \(A/E=u^{-1}\) and \(T_0(A/E)=1\) in (2). Its nonconstant normal terms are not discarded.

The residual rank-sixty-four base is not lifted unchanged modulo four. All integral comparisons use the actual stable quotients of the mixed-characteristic deformation ring described in the lifted-overlap note. The full CM boundary order \(R[a]/(a^4-24a)\), rather than its branch product, is retained for descent.

## The marked-coevaluation frame map

Let
\[
\Omega_{\le6}(\epsilon)=\sum_{h=0}^6\epsilon^h\Omega_h
\]
be the original physical coevaluation, with the original invariant form and physical dual. For \(v=\sum_{h\le d}v_h\in L_e\), use the actual integral mark
\[
\ell_{d,v}(\epsilon)(x_h)=\epsilon^{d-h}B(v_h,x_h).
\]
The original marked-cap construction proves
\[
(\ell_{d,v}\otimes1)\Omega_{\le d}(\epsilon)=\epsilon^d v.
\]

There is a useful exact frame identity. For any specified integral left coordinate operator \(U(f)\), adjunction in the original form gives
\[
\boxed{
(\ell_{d,v}\otimes1)(U(f)\otimes1)\Omega(\epsilon)
=\epsilon^d\,
\epsilon^{L_0}U(f)^\dagger\epsilon^{-L_0}v.
}
\tag{5}
\]
The identity is coefficientwise, with the source truncated at the required normal order. It follows by applying the original coevaluation to the functional
\(x\mapsto B(\epsilon^{-L_0}v,U(f)x)\). No perfect Gram matrix is used.

For the actual residual first-node germ
\[
f_r(u)=u+r^2u^2+0\cdot u^3+O(u^4),
\]
the positive-coordinate expansion through state-weight drop two is
\[
U(f_r)
=1+r^2L_1+r\bigl(L_2+L_1^{[2]}\bigr)+\text{higher drop}
\quad\text{in characteristic two}.
\tag{6}
\]
Indeed the \(L_2\) parameter is \(f_3-f_2^2=r\). The inverse germ has the same coefficients through this order. Using \(L_m^\dagger=L_{-m}\) gives
\[
\boxed{
\epsilon^{L_0}U(f_r)^\dagger\epsilon^{-L_0}
=1+r^2\epsilon T+
r\epsilon^2\bigl(L_{-2}+T^{[2]}\bigr)
+O(\epsilon^3).
}
\tag{7}
\]

Applied to the actual \(q_b\) mark, (5) therefore gives the literal target
\[
\boxed{
\epsilon^4q_b
+r^2\epsilon^5Tq_b
+r\epsilon^6\bigl(L_{-2}q_b+T^{[2]}q_b\bigr)
\pmod{\epsilon^7}.
}
\tag{8}
\]
All three columns belong to the original \(L_e\): only ordinary conformal modes and the established Hasse translation are used. This is not a general divided negative-coordinate action.

The inputs \(\Omega_5,\Omega_6\) are essential in (8), even though the original mark was selected by \(q_b\) of weights at most four. A positive left coordinate operator lowers their weights before the original vacuum projection. Keeping only \(\Omega_4\) would delete these actual opposite-mark contributions.

Equation (8) describes “change the left frame, then apply the specified mark.” It is distinct from transporting the already-contracted output by (1). The complete geometric comparison must include the corresponding conjugation of the mark and the actual right-coordinate action. Equating those two paths without their correction is not used.

## The complete highest-normal endpoint factor

For the retained sixth endpoint \(s'^6\widehat H_3(b')\), every nonconstant normal term of the right germ or of \(b'\) contributes only beyond order six. Thus the already-contracted target has the exact boundary factor
\[
\boxed{K_6=u^{12n+6}=-3^{2n+1}.}
\tag{9}
\]
Let
\[
y_b=4\widehat H_3(b)\in S,\qquad
\kappa_6=\frac{-3^{2n+1}-1}{4}\in\mathbb Z_2^\times.
\]
The numerator has two-adic valuation exactly two. Consequently
\[
\boxed{
K_6\widehat H_3
=\widehat H_3+\kappa_6y_b.
}
\tag{10}
\]
This is a specified primal correction, not a vanishing assertion. It holds on both active dyadic branches.

The original two-input coefficient complex supplies an actual opposite-leg transfer. With \(C=[S\to L]\), the degree-two tensor row satisfies
\[
\boxed{
d(\mathbf1_{S,L}\otimes y_{b,S,R})
=\mathbf1_{L,L}\otimes y_{b,S,R}
-\mathbf1_{S,L}\otimes y_{b,L,R}.
}
\tag{11}
\]
Thus the correction \(\kappa_6y_b\) may be moved from one degree-one leg to the other by this explicit row, with its full normal coefficient attached.

Under the original chain map,
\[
\widetilde\mu_1(\mathbf1_S\otimes y_L)
=\widetilde\mu_1(\mathbf1_L\otimes y_S)
=Y(\mathbf1,z)y=y.
\tag{12}
\]
Both legs have the same regular target-degree-one endpoint. Their difference is the image of (11), and is zero; neither endpoint is individually zero.

There is a second normalization level after the original left elliptic vacuum is contracted. On the specified moved-CM branch,
\(f_{a_r}=9^{-n}f_0\), and therefore
\[
\boxed{
K_6 f_{a_r}\widehat H_3
=-3 f_0\widehat H_3
=f_0\widehat H_3-f_0y_b.
}
\tag{13}
\]
This is compatible with the original grade-two moved-CM calibration. It is not extended branchwise to replace the full CM order or erase its conductor.

## A forced quartic frame term at normal order six

The quartic scalar frame factor has a structural form which isolates a term without knowing the second coefficient of the overlap:
\[
K_4=(T M^{-3n})^4.
\]
For the \(r=1\), source-\(a=0\) chart, the exact first normal units give
\[
T=u\left(1+\frac{5b}{3\theta}s+O(s^2)\right),
\qquad
M=u^{-1}\left(1+\frac{4b}{3\theta}s+O(s^2)\right).
\]
Write
\[
\frac{TM^{-3n}}{u^{3n+1}}
=1+\alpha s+\beta s^2+O(s^3),
\qquad
\alpha=\frac{(5-12n)b}{3\theta}.
\tag{14}
\]
The coefficient \(\beta\) is the actual second coefficient of this unit, not a free normal correction. Then
\[
\boxed{
K_4=K_{4,0}
\left(1+4\alpha s+(6\alpha^2+4\beta)s^2\right)
+O(s^3),
\quad K_{4,0}=c^{6n+2}.
}
\tag{15}
\]
Its boundary difference obeys
\[
v_2(K_{4,0}-1)=3+v_2(3n+1).
\tag{16}
\]
In particular \((K_{4,0}-1)q_b\) is an explicit primal correction.

Put \(x_b=4q_b\in S\), so \(\mathcal C_4=2q_b\). The fifth normal frame term is primal:
\[
4\alpha q_b=\alpha x_b.
\]
The sixth one is
\[
\boxed{
(6\alpha^2+4\beta)q_b
=\alpha^2\mathcal C_4+(\alpha^2+\beta)x_b.
}
\tag{17}
\]
The second summand is primal and retains its original endpoint. The first is a specified half-column frame contribution, with
\[
\alpha^2=-\frac{(5-12n)^2b^2}{27}\equiv b^2\pmod2.
\tag{18}
\]
It is distinct from the previously constructed parameter contribution involving \(\Delta^3\widehat H_3\). The unknown coefficient \(\beta\) cannot alter this particular nonprimal part modulo primal columns.

Equations (15)–(18) isolate the scalar frame face. They do not suppress the nonconstant opposite germ, coefficient pullback of \(q_b\), the first normal source \(W_1\), or the variation of the left vacuum. Those are additional faces of the full comparison. In particular, reduction of a state into \(L_e/2L_e\) is not used as a substitute for its potentially fractional original evaluator.

## The opposite translation and parameter face

The geometry calculation gives an actual residual factorization on the second component. Let \(R_b(v)\) satisfy
\[
R_b^2+(1+bv)R_b+v^3=0.
\]
For \(r=1\), the opposite node map through normal order two is
\[
v_{\rm old}
=v+s(1+bv)+s^2\left(\frac1v+\frac{v^5}{R_b^2}\right).
\tag{19}
\]
The actual elliptic translation has
\[
T_\tau(v)
=v+\tau(1+bv)+
\tau^2\left(v^2+\frac{bv^3}{R_b}\right)+\cdots,
\]
and the meromorphic Ward lift is
\[
H_b(v)=\frac{R_b/v+b^2v}{1+b^3}.
\]
Hence the coordinate identity is
\[
\boxed{
v_{\rm old}
=T_{\iota_{\rm FG}(s)}
\left(v+(1+b^3)s^2H_b(v)\right)\pmod{s^3},
\qquad \iota_{\rm FG}(s)=s+bs^2.
}
\tag{20}
\]
Here \(\iota_{\rm FG}\) is the formal-group inverse at the displayed precision. For a general \(r\), the translation parameter is \(r^2s+rbs^2\), and the parameter displacement is \(r(1+b^3)s^2\).

After these actual translation and parameter faces are removed, the residual positive opposite germ is the identity through this order. This is a characteristic-two statement. It does not remove the regular translation endpoint, and it does not imply the mixed-characteristic positive-frame return is zero on a quarter-valued module. The latter uses the full lifted germ, not only (20).

## A full-curve current for the translated-stress return

The exact five-jet frame formula in the divided-return note has the form
\[
U(f)q_b-a_1^4q_{b'}
=A_\gamma Te+B_\gamma e+C_\gamma\mathbf1,
\tag{21}
\]
with every scalar endpoint retained. The actual opposite boundary germ is the identity, so \(A_\gamma\in s\mathscr B\). A smooth-family current now fills its translated-stress part, with explicit additional outputs.

On the full integral curve, define
\[
D_X=(2y+h)\partial_x+(3x^2-h'y)\partial_y,
\qquad V=x^{-1}D_X.
\tag{22}
\]
It is an actual vertical derivation. Its only poles are the two smooth sections \(x=0,y=0\) and \(x=0,y=-1\), which may be retained together with their quaternion orbits. Their simple-pole stress coefficients are \(+1\) and \(-1\).

In the actual node chart \(uv=s\), the vector field has
\[
\boxed{
V(u)=-u^2\Phi,\qquad V(v)=s\Phi,\qquad
\Phi=1-bv-\frac{2v^3}{R}+u^3R^2.
}
\tag{23}
\]
Thus it is regular on the node ring and preserves the two branch ideals. The factor \(s\) in the right translation is part of the global vector field; it is not divided away.

Use the residue-current convention in which a local coefficient \(f(z)\partial_z\) acts by \(\operatorname{Res}Y(\omega,z)f(z)\,dz\). Its original right action on \(e\), through the needed order, is
\[
\boxed{
\rho_v(V)e
=s(Te-2be-2n\mathbf1)-2abn s^2\mathbf1+O(s^3).
}
\tag{24}
\]
The moving-\(a\) correction is present. On a left \(e\) input the opposite action is
\[
\rho_u(V)e=2bs\,e-nb^2s^2\mathbf1+O(s^3),
\tag{25}
\]
while on a left vacuum it begins in normal order three. The two auxiliary pole endpoints remain \(+\omega_+-\omega_-\).

Multiply the actual global current by \(s^3A_\gamma\). Since \(A_\gamma\) starts in normal order one, equation (24) controls its complete right output through order six. Subtracting this named current row from the weighted return \(s^4(A_\gamma Te+B_\gamma e+C_\gamma\mathbf1)\) leaves
\[
\boxed{
s^4\left((B_\gamma+2bA_\gamma)e+
(C_\gamma+2nA_\gamma)\mathbf1\right)
+2abn s^5A_\gamma\mathbf1,
}
\tag{26}
\]
together with the opposite and auxiliary outputs of the same global current.

For the specified two-input column with a left vacuum, its opposite-node output lies beyond order six. Its auxiliary stress outputs do not: they are multiplied by \(s^3A_\gamma\), which begins in order four. If the current is applied before the physical marked coevaluation, its action on the left mark must also be retained. No zero-endpoint conclusion is inferred from the left-vacuum specialization.

Equation (26) is an actual smoothed-family current correction, not only an elliptic invariant-vector identity. It advances the translated-stress face while leaving the original stress-dual coefficient and all scalar/auxiliary endpoints available for the complete comparison.

## The raw first-order face and the physical component frame

The last completed first-order calculation is recorded here with its corrected geometric scope. For the specified raw opposite frame at \(a=0,r=1\), its linear data are
\[
a_1=1-\frac{2\theta b}{9}s+O(s^2),\qquad
a_2=O(s^2),\qquad
b'=b-\frac{2\theta b^2}{9}s+O(s^2).
\]
Substitution in the full five-jet state formula gives
\[
A_\gamma=-180\theta b^2s+O(s^2),
\tag{26a}
\]
and, with \(\Delta=b^3-27\),
\[
\begin{aligned}
\Xi_\gamma:=B_\gamma+2b'A_\gamma
=12\theta s\biggl(
&-216(3n+1)-4(12n+1)b^3\\
&-\frac{4b^3}{\Delta}
+\frac{3b^6}{\Delta^2}
\biggr)+O(s^2).
\end{aligned}
\tag{26b}
\]
Thus this particular raw frame face has a literal primal stress term \(\Xi_\gamma e=(\Xi_\gamma/12)\omega\). The scalar endpoint and the auxiliary outputs of the same current remain.

This raw face is not the final physical positive germ. The actual punctured right component requires a further integral normalization. Write \(t_c=as\). Through normal order two its Weierstrass model is
\[
Y^2+(bZ+1+bt_c)Y
=Z^3+2t_cZ^2+t_c^2Z.
\tag{26c}
\]
The geometric normalization has
\[
u_c=1+\frac{bt_c}{9}-\frac{4b^2t_c^2}{81},\qquad
r_c=-\frac{2t_c}{3}-\frac{bt_c^2}{9},\qquad
\sigma_c=-\frac{t_c^2}{3},\qquad \tau_c=0,
\]
and physical elliptic parameter
\[
\bar b=b-\frac{b^2t_c}{9}
+\left(\frac{5b^3}{81}-\frac23\right)t_c^2.
\tag{26d}
\]
After the actual attachment translation, the old good mark \(v\) and canonical mark \(q\) obey
\[
v=u_c^{-1}q+(r_c/u_c^3)w_{\bar b}(q)
+(\sigma_c/u_c^2)q^2,\qquad
w_{\bar b}(1-\bar bq-w_{\bar b})=q^3.
\tag{26e}
\]
All displayed denominators are units at two.

Composing this normalization on the moved CM target cancels the previously isolated first raw positive germ in the physical frame comparison. Equations (26a)–(26b) remain a specified raw source face, with their compensating normalization face retained; they are not an additional uncanceled physical obstruction. The complete second-normal physical germ and its marked action still have to be combined with the other source rows. This bounded record does not repeat or independently review the completed opposite-frame calculations.

## The bounded physical positive-germ comparison

The [canonical finite-transport derivation](binary-higher-normal-overlap.md#the-achieved-finite-transport), with its [computed opposite jet](binary-opposite-normal-jet.json) and [explicit construction](binary-opposite-normal-jet.py), now closes the named positive-germ interface at the precision needed for the quartic mark. It keeps the full moved target, and works modulo eight through normal order two, point order five, and base degree four on the specified source chart.

After the actual right Weierstrass normalization, attachment translation, and normalized Ward parameter transport, the remaining positive germ is the identity at that precision. The effective parameter and translation are
\[
\boxed{
\delta\bar b_r=r(3-b^3)s^2\equiv-r\Delta s^2\pmod8,\qquad
\tau_r=-\theta r^2s-rbs^2.
}
\tag{26f}
\]
The additional right-component Hodge normalization is one modulo eight. These assertions do not delete the original Ward scalar phase or the global factors \(K_j=T^jM^{-12n}\).

The other quaternion branches follow from the actual order-three scaling
\((a,b,s)\mapsto(k^2a,b,ks)\), \(k^3=1\), which fixes the physical right node coordinate and preserves \(as\). Thus (26f) retains both characters \(r\) and \(r^2\); it is not a scalar assumption about the other branches.

For the actual \(q_b\in L_e\), whose state weights are at most four, the full positive-coordinate action uses only the point jet through order five. Integral coordinate covariance therefore puts the remaining positive-frame error in
\[
\boxed{8L_e\subset2S}
\tag{26g}
\]
on the specified normal/base projection. This is an even primal error, not a zero equality in the unreduced physical module. It proves that no independent nonconstant positive-germ return remains at this selected precision after the named maps have been composed.

The regular translation terms, the actual \(-r\Delta\nabla_bq_b\) parameter row with its scalar phase, the quartic frame contribution (17), the left marked-coevaluation terms (8), and the degree-one \(\widehat H_3\) endpoint remain. The completed germ does not by itself identify or annihilate their combined current/coefficient class. No statement beyond the recorded point, normal and base degrees, and no ordinary Hasse action on arbitrary module inputs, is inferred.

## The retained comparison

The new maps are (5)–(8), the exact highest-order endpoint transport (9)–(13), the forced quartic frame term (17), and the global-current correction (22)–(26). They preserve the original coefficient complexes and their physical target degrees. Primal corrections can be moved across the two-input cone by an actual degree-two row, but their regular target image remains.

The original scalar first normal source \(W_1=N_1\) and the newly computed scalar cubic contacts remain additional data; they are not assigned current primitives merely because their scalar formulas are integral. The raw first-order face (26a)–(26b) is composed with the physical normalization (26c)–(26e), and the independent positive-germ return is now controlled by (26f)–(26g). The complete comparison must still combine the actual marked coevaluation, coefficient pullback on the full moving-CM order, the translation and Ward-parameter rows, the global scalar factors, and the regular current/physical endpoints through normal orders four and six.

No full scalar genus-two evaluator, arithmetic vanishing, perfect pairing, or ordinary Hasse action on arbitrary modules is claimed.
