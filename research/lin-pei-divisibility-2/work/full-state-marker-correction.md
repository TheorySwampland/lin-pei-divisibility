# Full-state marker correction

Research date: 2026-10-27. The [entry](../ENTRY.md) was reread in full and the current status inspected. The new four-field marker-transfer relation has a concrete non-scalar correction at the nodal value \(Q=0\). On the specified pointed ordered attachment, with two retained scalar spectators and the distinguished moving field last, an actual two-mark state correlation extends the scalar detector. The class \(\Omega|_{Q=0}\) still has exact order two there.

The marker condition is essential. On the very same four-field section, moving the marker to the earlier dual input gives a second, explicitly nonzero boundary value for this corrected functional. Thus the construction solves the displayed marker-last face condition, but does not give a detector for all independent marker positions or a cyclic detector. The exact unary homotopy below also reduces the positive-weight fused remainder to its actual Witt coefficient, without discarding its collision or source faces.

## Source and pointed carrier

Keep

\[
R_t=R[t,t^{-1},(t-1)^{-1}],\qquad
d\in2R,\qquad e=d\mathbf1,\qquad v=\epsilon\mathbf1,
\]

\[
J=I\oplus\epsilon U,\qquad
W_{\mathrm{main}}=A\oplus\epsilon M,\qquad
W_{\mathrm{aux}}=A_I^\circ\oplus\epsilon U,
\qquad M=U/C.
\tag{1}
\]

The coefficient relation \(C\hookrightarrow U\), free integrated labels, and free auxiliary labels are the original ones. Work first on the nodal specialization of the actual global residue diagram. Admissible coefficients are the nodal values of the supplied configuration functions, with their marked poles, diagonal poles, and paired node representatives.

Here is the precise new attachment. Its three-field generators include every actual ordered section

\[
(e,e,c;\ F(x,y,z);\ m\otimes a),
\qquad c\in J,\quad
m\in W_{\mathrm{main}},\quad a\in W_{\mathrm{aux}},
\tag{2}
\]

with exactly one dual color. The third field is distinguished. Its added four-field parents are every actual section

\[
(e,e,b,c;\ F(x,y,w,z);\ m\otimes a),
\qquad b,c\in J,
\tag{3}
\]

again with exactly one dual color, and with the **fourth field distinguished**. The two spectator positions in (2) and (3) are the first two ordered positions. All actual marked, collision, and paired node faces are included, including faces that leave this displayed label pattern. No field-permutation quotient or cyclic rotation is imposed.

Attach the second-distribution comparison only in this distinguished moving-field direction:

\[
P=R_t[\mathsf d]\longrightarrow
D_2=R_t[\mathsf d,\mathsf h]/(\mathsf d^2-\mathsf d-2\mathsf h),
\qquad
\mathsf d\mapsto N,\quad\mathsf h\mapsto H_2.
\tag{4}
\]

The subscript on \(H_2\) in (4) denotes the second-distribution operator, not a field position. Later \(H_i\) indicates its action on field \(i\). This is a genuine subattachment of the independent-field construction: the single copy in (4) is the distinguished field's factor. An ordinary residue face retains that factor when the distinguished field survives. If it removes the distinguished field, both algebras map by augmentation to \(R_t\); retain the resulting identity-comparison component, on which the functional below is zero. No source chain is deleted to implement the pointing.

Use the ordinary-unary comparison cone

\[
\operatorname{Cone}\bigl(B(P)\longrightarrow B(D_2)\bigr),
\qquad
\partial_{\mathrm u}(y,o)=(b_2y+fo,-b_1o),
\]

\[
\partial=b_{\mathrm{col}}+(-1)^r\partial_{\mathrm u}.
\tag{5}
\]

The target coefficient module in each bar is the actual section module of (2), (3), or one of their faces. Include the original free main coefficient resolution \(C\to U\), using zero cochain values on its positive resolution degree. The integrated and auxiliary modules remain free \(U\); no quotient presentation is substituted for them.

This is an **ordinary-unary comparison cone**. It is not an additional cone on the original root old-source inclusion. Vanishing of the new functional on such a root old-source inclusion is a separate condition and is not claimed.

## The positive-weight remainder has an explicit unary homotopy

For any actual section \(a\) whose distinguished field is \(i\), retain

\[
\mathsf u_i(a)=(a[\mathsf h_i],-H_i a).
\]

There is an actual two-bar cone chain

\[
\boxed{
\mathsf s_i(a)
=\bigl(
a[\mathsf d_i|\mathsf h_i]-a[\mathsf h_i|\mathsf d_i],
\ (H_i a)[\mathsf d_i]
\bigr).
}
\tag{6}
\]

Its differential is

\[
\boxed{\partial_{\mathrm u}\mathsf s_i(a)=\mathsf u_i(N_i a).}
\tag{7}
\]

Indeed, the target bar differential of the difference in (6) is
\((N_i a)[\mathsf h_i]-(H_i a)[\mathsf d_i]\), since the two algebra products commute. The ordinary component cancels the second term, and its negative boundary is \(-N_iH_i a=-H_iN_i a\). Thus (7) includes the full ordinary source.

Apply this to the notation of [the four-field transfer](four-field-marker-transfer.md). On the conformal-line branch put

\[
\kappa=12n,\qquad u_\omega=\kappa^{-1}\omega\in U_2,
\qquad
H(z)=Z(z/t)-Z(z),\qquad D=z\partial_z,
\]

\[
\mathscr L=\binom{D+1}{3}.
\tag{8}
\]

The actual four-field section has labels
\((e,e,\epsilon u_\omega,\omega)\), vacuum coefficients, and kernel
\(H(y)H(w)Y(z)\). Its fourth-field marked cycle is
\(\mathcal U_4=\mathsf u_4(\mathcal A)\). Define the three-field sections

\[
\begin{aligned}
\mathcal S&=(e,e,v;\ H(y)Y(z)\mathscr L H(z)),\\
\mathcal P_0&=(e,e,\epsilon Tu_\omega;\ H(y)Y(z)H(z)),\\
\mathcal P_1&=(e,e,\epsilon u_\omega;\ H(y)Y(z)(D+1)H(z)),\\
\mathcal B&=(e,e,\epsilon u_\omega;\ H(y)H(z)Y(z)),\\
\mathcal W&=(e,e,\epsilon u_\omega;\
H(y)((DH)Y-H(DY))(z)).
\end{aligned}
\tag{9}
\]

Every section in (9) has the indicated free integrated dual label. Since \(u_\omega\) has weight two,

\[
\boxed{\mathcal P_0+2\mathcal P_1=N_3\mathcal B+\mathcal W.}
\tag{10}
\]

This is a literal state-and-kernel identity. The derivative of the full product \(HY\) occurs in \(N_3\mathcal B\).

Write the complete collision boundary from the preceding record as

\[
\partial\mathcal U_4
=-\mathsf u_3(\mathcal S)
-\mathsf u_3(\mathcal P_0)-2\mathsf u_3(\mathcal P_1)
+\mathcal M+\mathcal N,
\tag{11}
\]

where \(\mathcal M\) is the signed sum of its actual remaining marked faces and \(\mathcal N\) its paired node faces. In particular \(\mathcal M\) contains the main quotient dual-stress creation and the free auxiliary dual-stress creation; it is not replaced by their difference in an operator quotient.

Equations (5), (7), and (10) give the explicit reduced chain identity

\[
\boxed{
\partial\bigl(\mathcal U_4-\mathsf s_3(\mathcal B)\bigr)
=-\mathsf u_3(\mathcal S)-\mathsf u_3(\mathcal W)
+\mathcal M+\mathcal N
-b_{\mathrm{col}}\mathsf s_3(\mathcal B).
}
\tag{12}
\]

The final term in (12) is retained. It is the actual collision image of the specified bars (6), including their ordinary source. Thus ordinary unary reduction replaces the positive-weight fused pair by the Witt coefficient \((DH)Y-H(DY)\), but does not fill that coefficient or the coefficient-colored terms.

The same formula works before \(Q=0\). The nodal restriction enters the following detector construction, not (6)–(12).

## An actual two-mark correlation

The [two-mark fusion map](collision-expansion-map.md#fusion-on-the-coefficient-module) uses the actual coefficient action

\[
P_t(m\otimes a)=Y(t^{L_0}a,t-1)m.
\tag{13}
\]

The factor \(t^{L_0}\) converts the prescribed auxiliary coordinate \(z/t-1\) to the additive coordinate at \(t\). Use the same action in the cotangent module \(W_{\mathrm{main}}\).

For a finite homogeneous moving state \(c\), define the rational matrix coefficient

\[
\boxed{
\Theta(c;m,a;z)
=\operatorname{pr}_{\epsilon M_0}
Y(t^{L_0}a,t-1)\,
Y(z^{L_0}c,z-1)m,
\qquad M_0=R/dR.
}
\tag{14}
\]

The expression means the genuine rational continuation of this ordered vertex product. Its coefficient of dual vacuum is determined by the actual state products and locality; its poles are at the displayed marked and collision points. For fixed finite inputs, the usual finite locality exponent gives an integral rational matrix coefficient after inverting only those geometric divisors. Formula (14) is not a pairing on an unspecified quotient of operators.

The expression is defined on the main quotient itself: \(W_{\mathrm{main}}\) is an actual module and \(\epsilon C\) is its zero ideal. It therefore also defines a cochain on the free main resolution by first taking \(U\to M\). Integrated and auxiliary inputs in \(C\) are still actual chains; their numerical value in (14) is zero because their action on this module is zero. This does not remove their free lift relations.

Since \(d\in2R\), there is a well-defined coefficient reduction

\[
R/dR\longrightarrow R/2R.
\tag{15}
\]

Use it on (14). For \(c=v\) and both coefficients vacuum,

\[
\Theta(v;\mathbf1,\mathbf1;z)=1\pmod d.
\tag{16}
\]

For the two actual stress coefficient placements,

\[
\boxed{
\Theta(\omega;\epsilon\bar u_\omega,\mathbf1;z)
=\frac{z^2}{(z-1)^4},
\qquad
\Theta(\omega;\mathbf1,\epsilon u_\omega;z)
=\frac{t^2z^2}{(z-t)^4}.
}
\tag{17}
\]

These formulas follow directly from
\((\epsilon u_\omega)_3\omega=\epsilon\mathbf1\) and translation covariance. The second formula uses the free auxiliary lift and its actual factor \(t^2\). It is valid even when the ordinary stress scalar coefficient \(\kappa/d\) is even.

For a positive-weight dual moving field and both coefficients vacuum, (14) is zero. In particular it is zero on the moving fields in \(\mathcal P_0,\mathcal P_1,\mathcal W\).

## The corrected pointed cochain

For a section (2), put

\[
\boxed{
\Lambda(e,e,c;F;m\otimes a)
=\operatorname{CT}_x
\operatorname{Res}_{y=1}
\operatorname{Res}_{z=1}
F(x,y,z)\Theta(c;m,a;z)\,
\frac{dz}{z}\frac{dy}{y}
\pmod2.
}
\tag{18}
\]

Give zero values to three-field components outside the label pattern (2). On the distinguished unary algebra let

\[
\chi(\mathsf h)=1,\qquad \chi(\mathsf d)=0,
\]

and extend \(\chi\) as its modulo-two augmentation derivation. Define

\[
\boxed{
\widehat\Phi_\bullet(a[\xi])=\Lambda(a)\chi(\xi)
}
\tag{19}
\]

on target unary degree one and field degree three. All its other values, including the shifted ordinary source and positive main-resolution degree, are zero.

This is a cocycle on the pointed nodal attachment specified in (2)–(5).

For the vertical assertion, the actual current covariance gives, for a homogeneous \(c\) of weight \(h\),

\[
\Theta(Tc;m,a;z)=D\Theta(c;m,a;z)-h\Theta(c;m,a;z).
\tag{20}
\]

Consequently the integrand associated to \(N(Fc)\) is \(D(F\Theta)\). The integral second-distribution identity similarly identifies the integrand for \(H_2(Fc)\) with \(\delta_2(F\Theta)\). Both have zero logarithmic residue. The spectator derivatives have zero residue or constant term as well. Hence \(\Lambda\) is augmentation-linear for the actual unary action. The bar product and ordinary inclusion terms are then killed by the augmentation derivation \(\chi\), exactly as in the scalar calculation. Main-resolution boundaries are killed because (14) factors through \(M\).

For the horizontal assertion, take a parent (3) with its marker on \(c\). Removing or fusing one of the two scalar spectators contributes an actual factor \(d\), so its value is zero modulo two. For the remaining faces, apply the ordinary first-variable Ward residue identity to

\[
\operatorname{pr}_{\epsilon M_0}
Y(t^{L_0}a,t-1)
Y(w^{L_0}b,w-1)
Y(z^{L_0}c,z-1)m.
\tag{21}
\]

The residues in \(w\) at the main mark, auxiliary mark, and \(w=z\) are precisely the actual marked coefficient actions and the complete fused-state face. Each retains the distinguished field \(c\). Their sum, with the paired node contribution, is zero by rational residue calculus and the actual Jacobi identity. Taking the remaining residues and constant term gives closure of (19). Faces that remove \(c\) go to the identity-comparison component and have zero value; no such face is needed in this first-variable Ward identity.

The nodal statement includes the node pair. At \(Q=0\), its sewing channel is the vacuum. For a positive-weight unmarked \(b\), the matrix coefficient in its logarithmic frame vanishes at each node: regularity gives this at zero, and opposite-coordinate covariance gives it at infinity, with no vacuum component from a positive-weight state. For a scalar \(b\), the two branch residues cancel by the nodal matching condition on the coefficient. Thus the paired node value used in (21) is the actual vacuum-channel value. This is not a declaration that the node chains vanish.

The last-field condition in this proof is substantive. At the collision \(b,c\), the actual algebra map augments \(b\) and retains \(c\), exactly matching the distinguished factor in (4). It does not prove closure for a marker placed on \(b\).

## The four-field correction and the nodal order of Omega

The scalar restriction of (19) is the original functional:

\[
\widehat\Phi_\bullet\big|_{(e,e,v;\mathbf1\otimes\mathbf1)}
=\Phi\big|_{Q=0}.
\tag{22}
\]

The new coefficient-colored value can be checked completely on \(\mathcal A\). Write

\[
\zeta_0(t)
=\frac{t^2(3t^2+6t+1)}{(t-1)^6}.
\tag{23}
\]

The scalar face contributes \(\zeta_0\) modulo two, with the preceding orientation. The main dual-stress coefficient contributes zero, since

\[
\operatorname{Res}_{z=1}
Y(z,0)\frac{z^2}{(z-1)^4}\frac{dz}{z}
=\operatorname{Res}_{z=1}
-\frac{z^3}{(z-1)^7}\,dz=0.
\]

The free auxiliary dual-stress coefficient supplies the other copy of \(\zeta_0\), since

\[
\boxed{
\operatorname{Res}_{z=1}
Y(z,0)\frac{t^2z^2}{(z-t)^4}\frac{dz}{z}
=-\zeta_0(t).
}
\tag{24}
\]

The positive-weight moving returns have zero value. Thus

\[
\widehat\Phi_\bullet(\partial\mathcal U_4)=0\pmod2.
\tag{25}
\]

Equations (23)–(25) describe the actual non-scalar correction to the earlier unit failure; they do not erase that failure by a normalization change.

The root chains remain

\[
b_{\mathrm{col}}\mathscr R=d\mathcal Q-iT_{\mathrm{old}},
\qquad
\Omega=\mathsf u_3(\mathscr R)+\frac d2\mathsf k_2(\mathcal Q).
\tag{26}
\]

They belong to the pointed attachment with their free dual field distinguished. Their known literal relation remains

\[
\partial\mathsf k_3(\mathscr R)=2\Omega.
\tag{27}
\]

By (22), \(\widehat\Phi_\bullet(\Omega|_{Q=0})=1\). Therefore

\[
\boxed{
\operatorname{Ann}_{R_t}[\Omega|_{Q=0}]=2R_t
\quad\text{in the specified pointed nodal attachment}.
}
\tag{28}
\]

Thus this actual conformal marker-transfer channel does not fill the nodal \(\Omega\) after its coefficient-colored faces are retained. The proof does not identify \(\mathcal S\) with the original kernel \(K(x,y)L(y,z)\); it evaluates both by one explicitly constructed cochain.

The nodal cochain can also be viewed as a functional with values in \(R_t[[Q]]/(2,Q)\), after specializing the actual chains. It supplies no detector of positive powers \(Q^m\Omega\) in the enlarged non-scalar attachment.

## An earlier-marker parent gives a unit countertest

Now keep the same actual four-field section \(\mathcal A\), but put its marker on the earlier dual input:

\[
\boxed{\mathcal U_3=\mathsf u_3(\mathcal A).}
\tag{29}
\]

This chain belongs to the independent-field attachment, but is not one of the pointed parents (3)–(4). The \(34\)-collision augments its marker and therefore gives zero. Removal of field three also gives zero. The main marked face of the fourth field, however, retains the marker and leaves the moving labels \((e,e,\epsilon u_\omega)\).

At \(Q=0\), the actual main creation of the ordinary fourth current is

\[
\begin{aligned}
(1+s)Y(1+s,0)
&=-s^{-3}-3s^{-2}-3s^{-1}-1,\\
k_\omega
&=-(T^{[2]}+3T+3)\omega.
\end{aligned}
\tag{30}
\]

Thus this retained face has ordinary main coefficient \(k_\omega\), auxiliary vacuum, and moving kernel \(H(y)H(w)\). Its matrix coefficient is

\[
\boxed{
\Theta(\epsilon u_\omega;k_\omega,\mathbf1;w)
=-w^2\left(
\frac{10}{(w-1)^6}
+\frac{12}{(w-1)^5}
+\frac{3}{(w-1)^4}
\right).
}
\tag{31}
\]

For example, vacuum projection gives
\((u_\omega)_3\omega=\mathbf1\),
\(\operatorname{pr}_0Y(u_\omega,s)T\omega=4s^{-5}\), and
\(\operatorname{pr}_0Y(u_\omega,s)T^{[2]}\omega=10s^{-6}\).
These are actual divided-translation identities.

The remaining residue is exact:

\[
\boxed{
\operatorname{Res}_{w=1}
H(w,0)\Theta(\epsilon u_\omega;k_\omega,\mathbf1;w)
\frac{dw}{w}
=\zeta_0(t).
}
\tag{32}
\]

To check (32), the main-pole part of \(H\) has zero residue. For the auxiliary-pole part, extract the coefficients of \(s^5,s^4,s^3\) from
\((1+s)^2/(1-t+s)\), with weights \(-10,-12,-3\). The result is precisely (23).

The spectator residue in \(y\) is \(-1\). The auxiliary fourth-current face is zero on the vacuum because \(Y\) is regular there. Its nodal vacuum-channel faces are zero, and the scalar spectator faces have factor \(d\). Consequently applying the same correlation formula to this additional parent yields, up to the fixed orientation sign,

\[
\boxed{
\widehat\Phi_\bullet(\partial\mathcal U_3)
=-\overline{\zeta_0(t)}
=-\frac{t^2}{(t-1)^4}\ne0.
}
\tag{33}
\]

The sign is immaterial to its modulo-two unit value. The source in \(\mathcal U_3\) is still the full \(-H_3\mathcal A\); no omission of that component causes (33). The failure is that the diagonal removes the earlier marker while the ordinary marked creation retains it.

Therefore the formula (19) cannot simply be used on every independent marker position. Summing its values over moving marker positions likewise does not remove this test: on the actual input (29), only its retained marker contributes. A coefficient-root or further ordinary-source correction must provide the missing value before a cyclic comparison can be claimed.

## Retained source and remaining condition

The ordinary-unary source term has been retained in every cycle \(\mathsf u_i\) and in the explicit homotopy (6). In particular, (12) is not a strict-current quotient calculation, and no multiplier is declared horizontal without its \(D\) and \(H\) return.

The original root old-source inclusion is unchanged. Its literal correction relation remains

\[
\partial c=du-z,\qquad z\text{ retained}.
\tag{34}
\]

The original root coefficient cone still contains \((c_0,-w_0)\) with \(c_0=dw_0\in C\). The unary comparison still contains
\(\partial_{\mathrm u}\mathsf k=-2\mathsf u\) and its modulo-four Tor representative \(2\mathsf k\). The cochain construction does not contract either source resolution. Its numerical values on literal \(C\)-changes can be zero while those free chains and their relations remain.

Since (19) can take nonzero values on coefficient-colored ordinary currents, it is not asserted to vanish on every chain in an enlarged old collision source. Thus (28) concerns the ordinary-unary comparison cone specified in (5), not detection of the original source-relative root period or of the selected Lin–Pei phase.

The remaining comparisons are explicit. Full forward sewing must replace the vacuum-channel correlation (14) by its actual sewn counterpart with the prescribed color normalization. Replacing either scalar spectator by a non-scalar fusion is outside (2)–(3) and requires new integral values. Allowing the earlier marker, or crossing the coefficient root, must cancel the unit in (33) while retaining the relevant root and ordinary-source terms. No Connes operator or full cyclic extension is supplied by the pointed theorem.

The new author derivation consists of the chain homotopy (6)–(12), the actual nodal pointed cochain (14)–(19), the exact order statement (28), and the explicit orientation countertest (29)–(33). These are forward constructions and new residue calculations; unchanged source or collision certificates were not re-audited.
