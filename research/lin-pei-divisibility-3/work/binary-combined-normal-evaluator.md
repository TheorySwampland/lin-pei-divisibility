# The combined binary normal coefficient source

Fifteenth-batch closeout, 2026-10-28; author derivation awaiting independent review. This note assembles the established ordered boundary-left state return into the original two-input coefficient/current cone. The primal frame terms are moved to the opposite leg by an explicit degree-two row, while the same regular target endpoint remains. Actual global-current rows fill the available translation terms with their auxiliary endpoints retained.

This is a bounded partial comparison. The actual nonconstant left marked-coordinate operator has not been supplied through drop two. Its exact place in the combined row is recorded below. The regular target-degree-one \(\widehat H_3\) return, its \(K_6\) transition, the moving-CM conductor, and the remaining current/opposite-leg terms are not killed. No arithmetic vanishing or scalar genus-two evaluator is claimed.

The [entry](../ENTRY.md) was reread in full. Inputs are the completed [physical opposite germ](binary-higher-normal-overlap.md), [opposite-frame maps](binary-opposite-frame-comparison.md), the [single ordered state substitution](binary-marked-current-substitution.md), the [original marked physical cap](binary-higher-physical-cap.md), and the [coupled overlap cochain](binary-coupled-overlap-cochain.md). The quota closeout adds no further jet computation, scalar evaluation, or groupoid verification.

## One ordered path and its scope

Keep
\[
q=q_b=\mathcal C_4(b)/2\in L=L_e,\qquad
x_b=4q_b\in S,\qquad \Delta=b^3-27,\qquad \theta^2=-3.
\]
The actual elliptic translation generator is
\[
D_b=T-bL_0-2\sum_{j\ge3}[z^j]w_b(z)L_{j-1},
\]
and its specified second Hasse row on \(q\) is
\[
P=D_bq,\qquad
H=\frac{D_b^2+bD_b}{2}q\in L.
\tag{1}
\]
This \(H\) is the coefficient of the actual elliptic group translation on the bounded state. It is not an assumed divided action on every coefficient module.

The chosen single path applies the lifted boundary-left marked operator, then the Ward parameter displacement, then the actual right elliptic translation, then the global scalar factor \(K_4\). The established factors are
\[
\begin{aligned}
A_{\partial,L}
&=1+\theta r^2sT-rs^2(L_{-2}+3T^{[2]}),\\
A_{\rm par}
&=1-r\Delta s^2\nabla_b,\\
A_{\rm tr}
&=1-\theta r^2sD_b-rs^2(bD_b+3D_b^{[2]}),\\
K_4/K_{4,0}
&=1+4\theta r^2bs+r(2+4n)b^2s^2\pmod8.
\end{aligned}
\tag{2}
\]
Here \(D_b^{[2]}q=H\). The Ward scalar \(h_b=12nb^2/\Delta\) is included in \(\nabla_b\). The left marked operator in (2) includes the actual leading plumbing comparison \(\epsilon=-s\) and the lifted boundary scaling; it is not the unscaled residual left operator.

The completed state substitution gives the following return on \(s^4q\), through normal order six:
\[
\boxed{\mathcal R_r^\partial
=\theta r^2s^5R_1+r s^6R_2,}
\tag{3}
\]
where
\[
R_1=(T-D_b+4b)q
\tag{4}
\]
and
\[
\boxed{
\begin{aligned}
R_2={}&-L_{-2}q-3T^{[2]}q-bP-3H
+3D_b(Tq)-\Delta\nabla_bq\\
&-12b(T-D_b)q+(2+4n)b^2q.
\end{aligned}}
\tag{5}
\]
The cross terms \(3D_b(Tq)\) and \(-12b(T-D_b)q\) are present. The accepted state-substitution note supplies their complete PBW and vacuum coefficients; those calculations are not repeated here.

Equations (3)–(5) are the return of the **boundary-left ordered path**. They are not advertised as the complete geometric source return. The right positive germ is resolved at the selected precision, but constancy of the left vacuum does not make the nonconstant left marked operator constant.

The right already-contracted path is a different map and is not added to (3). Likewise, the compressed marked-output operator is not iterated as a group action: adjunction reverses left composition. Group coherence must remain on the original two-leg/mark source.

## The actual coefficient-cone assembly

Use the original complexes
\[
C=[S\longrightarrow L],\qquad
C^{(2)}=[L\xrightarrow{12}L],
\]
with the original two-input map
\[
\begin{aligned}
\widetilde\mu_0(a\otimes b)&=12Y(a,z)b,\\
\widetilde\mu_1(u\otimes b,a\otimes v)
&=Y(u,z)b+Y(a,z)v,\qquad
\widetilde\mu_2=0.
\end{aligned}
\tag{6}
\]
Both degrees of the target remain after reduction.

For \(v\in L\) and \(p\in S\), define actual degree-one columns
\[
j_L(v)=\mathbf1_{S,L}\otimes v_{L,R},\qquad
j_R(p)=\mathbf1_{L,L}\otimes p_{S,R}.
\]
The actual degree-two row \(k(p)=\mathbf1_{S,L}\otimes p_{S,R}\) satisfies
\[
\boxed{dk(p)=j_R(p)-j_L(p).}
\tag{7}
\]
Both degree-one columns map to the same regular target:
\[
\boxed{\widetilde\mu_1j_L(v)=v,\qquad
\widetilde\mu_1j_R(p)=p.}
\tag{8}
\]
Thus an opposite-leg transfer changes the source representative without deleting its target endpoint.

The full scalar-frame part already contained in (3) has the exact split
\[
\mathcal P_r
=\theta r^2bs^5x_b+nrb^2s^6x_b\in S,
\qquad
\mathcal E_r=rb^2s^6\mathcal C_4(b)\in L.
\tag{9}
\]
This uses
\[
(2+4n)b^2q=b^2\mathcal C_4+nb^2x_b.
\]
The retained modulo-eight error is in \(8L\subset2S\); it is an even primal error, not a zero unreduced state.

A single actual coefficient filling of the established row is therefore
\[
\boxed{
\mathcal H_r^{\rm coeff}
=j_L(\mathcal R_r^\partial-\mathcal P_r)
+j_R(\mathcal P_r).
}
\tag{10}
\]
Its differential is the original left-vacuum insertion of \(\mathcal R_r^\partial\). Compared with \(j_L(\mathcal R_r^\partial)\), its difference is exactly \(dk(\mathcal P_r)\). Nevertheless
\[
\boxed{\widetilde\mu_1\mathcal H_r^{\rm coeff}
=\mathcal R_r^\partial}
\tag{11}
\]
as a regular target-degree-one field coefficient. Equation (10) is a combined cone row, not a physical vanishing statement.

## The current part and the retained target degree

The actual full-curve current is
\[
V=x^{-1}\bigl((2y+h)\partial_x+(3x^2-h'y)\partial_y\bigr).
\]
On the specified source \(a=0\), its right action begins as \(sD_b\). Consequently the occurrences of \(P\) and \(D_b(Tq)\) in (3)–(5) have the named global-current representatives
\[
\boxed{
\mathcal G_r
=-\theta r^2s^4\Gamma_V(q)
+r s^5\bigl(11b\,\Gamma_V(q)+3\Gamma_V(Tq)\bigr).
}
\tag{12}
\]
Here \(\Gamma_V(v)\) is the literal outgoing-current chain with right input \(v\), left vacuum, and the retained auxiliary sections. Its differential contains the corresponding right return
\[
\mathcal C_r
=-\theta r^2s^5P
+r s^6\bigl(11bP+3D_b(Tq)\bigr)
\tag{13}
\]
and its actual auxiliary/opposite outputs, denoted \(\mathcal A_r\):
\[
d\mathcal G_r
=\mathbf1_L\otimes\mathcal C_r+\mathcal A_r
\quad\pmod{s^7}.
\tag{14}
\]
The auxiliary simple-pole stresses are \(+\omega_+-\omega_-\). They are retained. Applying the current before the physical left mark also retains that mark's current commutator; it is not removed by a later vacuum projection.

Combining the coefficient and current parts gives one explicit partial total cochain:
\[
\boxed{
\mathcal H_r^\partial
=\mathcal G_r+
j_L(\mathcal R_r^\partial-\mathcal C_r-\mathcal P_r)
+j_R(\mathcal P_r).
}
\tag{15}
\]
Its differential is
\[
\boxed{
d\mathcal H_r^\partial
=\mathbf1_L\otimes\mathcal R_r^\partial+\mathcal A_r.
}
\tag{16}
\]
The current-degree-one and coefficient-degree-one parts have different target positions. Under the original two-input map, (15) retains
\[
\widetilde\mu_{\rm cur}(\mathcal G_r)
\quad\text{and}\quad
\boxed{\mathcal R_r^\partial-\mathcal C_r}
\tag{17}
\]
respectively. The second is the regular target-coefficient-degree-one endpoint; the first is a target current chain. They are not identified without a further explicit target homotopy.

The genuine Hasse row \(H\) has not been filled by the unauthorized input \((P+bq)/2\). It remains in (17). This is precisely where the available global-current fillings stop.

## The exact missing left-mark placement

Write the actual left marked operator as
\[
A_L=A_{\partial,L}+sJ_1+s^2J_2+O(s^3).
\]
The additional row in the same ordering is exactly
\[
\boxed{
\mathcal L_r
=s^5J_1q+
s^6\bigl(J_2q+\theta r^2(4b-D_b)J_1q\bigr).
}
\tag{18}
\]
This is the remaining nonconstant-left-mark placement gap. The completed physical normalization and the fact that the actual left vacuum is constant modulo eight do not identify \(J_1,J_2\) on the grade-four marked functional.

Once that original marked map is supplied, its coefficient lift must be added to (15), together with the corresponding current and scalar endpoints. No unspecified \(J_1,J_2\) is assigned zero. The actual \(W_1/N_1\), cubic scalar row, and their moving-\(a\) and Hodge terms retain their original source labels; they are not multiplied into (3) a second time.

## The regular sixth endpoint and pair comparison

The previously achieved parameter-face filling retains the regular target-degree-one state
\[
r s^6\Delta^3\widehat H_3.
\tag{19}
\]
The actual \(K_6=T_0^6M_0^{-12n}\) is its target-frame transition in a group/cochain comparison, not another term to add to the generator return (3). Its primal correction is transferred by (7), and both target legs still have the same regular image.

The actual second-step multiplier is the inverse of the first: at \(a=0\),
\[
k=-3^{2n+1},\qquad
k\,g_r^*k=K_6(\iota)=1.
\]
A naive integral Teichmüller lift of the residual parameter cocycle alone has the square row
\[
j_L\bigl(r(1+k)s^6\Delta^3\widehat H_3\bigr).
\tag{20}
\]
Its coefficient is \(2r\) modulo four. The datum \(4\widehat H_3\in S\) does not permit deleting the resulting class of \(2\widehat H_3\) in \(L/S\). It is not asserted universally nonzero; other original faces or a central filling may contribute. Equation (20) is retained as a coupled-source term, not declared the defect of an already completed full action.

There is a second exact warning against compressing the two-leg source too early. If \(A_g\) is the weighted left adjoint and \(B_g\) the right coordinate action, the compressed output \(W_g=K_gB_gA_g\) has composition defect
\[
W_g\,g^*W_h-W_{gh}
=K_{gh}B_g[A_g,(g^*B_h)(g^*A_h)].
\tag{21}
\]
At the retained residual order, its leading mixed row on \(s^4q\) is
\[
r^2t^2\,b\,s^6Tq,
\tag{22}
\]
using \([T,D_b]\equiv bT\pmod2\). This is a two-leg mark/current coherence term. A right translation current can act on it, but its auxiliary and opposite endpoints remain. Equations (20)–(22) belong to the original cochain comparison; the compressed marked output is not substituted for a quaternion representation.

## Closeout scope

The achieved combined partial is (15)–(17), with all original source degrees and the explicit primal opposite-leg transfer retained. Its unresolved extension consists of the actual nonconstant left marked row (18), the auxiliary/opposite current terms, the original moving-CM and lower normal source comparisons, and the target/cochain contacts (19)–(22).

The scalar detector may kill an unmarked degree-zero canonical \(s^6H\) observation. It does not kill the regular degree-one endpoint in (17) or (19). No comparison changes the full CM order, replaces its physical dual, divides by \(n\), or merges the odd-\(n\) and \(n\equiv2\pmod4\) coefficient precisions.

Work stopped at the explicit quota closeout. No new jet solve, scalar evaluation, group relation check, or further source expansion is pending in this branch.
