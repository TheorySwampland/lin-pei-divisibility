# Four-field marker transfer

Research date: 2026-10-27. The [entry](../ENTRY.md) was reread in full for batch 39 from the synchronized commit a49dd72, and the current status inspected. The second-distribution period extends from the specified three-field diagram to its full scalar ordered collision closure. Its exact order there remains two. A genuine four-field non-scalar section then gives a sharper result: its ordinary-to-dual marker-transfer face has a nonzero, invertible modulo-two detector value already at constant sewing order.

Thus the former three-field functional cannot be extended by setting all non-scalar components to zero. This failure uses the actual free dual stress label and a regular-coefficient singular OPE face, with all marked and unary-source terms retained. It is not a primitive of the root cycle \(\Omega\), and it does not show that every possible extension of the functional fails. A larger detector must give nonzero values to the specified non-scalar or coefficient-colored faces.

## The retained comparison

Use the actual two-mark coefficient ring

\[
S_t=R[t,t^{-1},(t-1)^{-1}][[Q]],
\qquad d\in2R,
\qquad e=d\mathbf1,\quad v=\epsilon\mathbf1.
\tag{1}
\]

The marked coordinates remain distinct. All formulas are integral in this ring and its accepted configuration-function modules. No new nongeometric pole or inverse sewing parameter is used.

The independent unary algebra and its ordinary source remain

\[
\mathscr D_r
=\bigotimes_{i=1}^r
S_t[\mathsf d_i,\mathsf h_i]/
(\mathsf d_i^2-\mathsf d_i-2\mathsf h_i),
\qquad
\mathscr P_r=S_t[\mathsf d_1,\ldots,\mathsf d_r].
\tag{2}
\]

Keep the actual actions \(\mathsf d_i=N_i\), \(\mathsf h_i=H_i\) and the universal cone cycles from [the collision attachment](second-distribution-collision-attachment.md#the-source-comparison-has-universal-actual-cycles):

\[
\mathsf u_i(a)=(a[\mathsf h_i],-H_i a),
\qquad
\mathsf k_i(a)
=(a[\mathsf d_i|\mathsf d_i],((1-N_i)a)[\mathsf d_i]).
\]

Their literal identities are

\[
\partial_{\mathrm u}\mathsf u_i(a)=0,
\qquad
\partial_{\mathrm u}\mathsf k_i(a)=-2\mathsf u_i(a).
\tag{3}
\]

A collision augments the first input's distribution factor and retains the second input's factor. Thus a marker follows the retained geometric field, including when its state changes from ordinary to dual-colored.

On the scalar three-field component with free labels \((e,e,v)\) and vacuum coefficients, extend the coefficient functional by the same formula

\[
\ell(F)
=\operatorname{CT}_x
\operatorname{Res}_{y=1}
\operatorname{Res}_{z=1}
F(x,y,z)\,\frac{dz}{z}\frac{dy}{y}.
\tag{4}
\]

Let \(\chi_3\) be the modulo-two augmentation derivation with

\[
\chi_3(\mathsf h_3)=1,\qquad
\chi_3(\mathsf d_i)=0,\qquad
\chi_3(\mathsf h_i)=0\quad(i\ne3).
\]

Define

\[
\Phi(a[\xi])=\ell(a)\chi_3(\xi)\pmod2
\tag{5}
\]

on this target unary-degree-one component, and zero on every other component, including the shifted ordinary source. The scalar labels in (4) are free basis vectors. In particular, (4) does not divide an actual coefficient product by \(d\).

The known root chains still satisfy

\[
b_{\mathrm{col}}\mathscr R=d\mathcal Q-iT_{\mathrm{old}},
\]

\[
\Omega=\mathsf u_3(\mathscr R)+\frac d2\mathsf k_2(\mathcal Q),
\qquad
\partial\Omega=0,
\qquad
\partial\mathsf k_3(\mathscr R)=2\Omega,
\qquad
\Phi(\Omega)=1.
\tag{6}
\]

The old term in the first line is retained. Its marked unary image is zero because that face removes the marked field, exactly as in the preceding attachment.

## Extension through the scalar collision closure

Consider the ordered scalar diagram with arbitrary allowed scalar configuration kernels, any number of integrated fields, the original scalar coefficient modules, and exactly one physical dual color. Its moving scalar labels are \(e\) and \(v\), with the actual products

\[
e^2=de,\qquad ev=ve=dv,\qquad v^2=0.
\tag{7}
\]

Keep the full free scalar coefficient resolution and the independent unary bars. In this diagram (5) is a cocycle.

The vertical argument is unchanged: the residues and constant term in (4) kill scalar \(D_i\) and \(\delta_{2,i}\), and \(\chi_3\) kills products of augmentation elements and the ordinary subalgebra. The only new incoming horizontal degree is four fields. Any scalar face landing in the detected component \((e,e,v)\) with vacuum coefficients has one of the following forms:

* A fusion of two ordinary scalar fields contributes \(e^2=de\).
* A fusion involving the integrated dual scalar contributes \(ev=dv\), even if its marker began on the ordinary input.
* A marked or node action removing an ordinary scalar field contributes its actual scalar action \(d\).

Every such term is zero under (5) modulo two. Removing the dual field changes the coefficient color and does not land in the support of (5); if that field carried the unary marker, its augmentation also makes the marked cone chain zero. These statements use the actual residue coefficient multiplying each state product, so they do not require a special kernel or a vanishing regular OPE coefficient.

The scalar relation \(C_0=dR\mathbf1\hookrightarrow U_0=R\mathbf1\) likewise contributes a factor \(d\) whenever its resolution differential lands in the detected free dual slot. Thus the coefficient resolution creates no additional modulo-two boundary value.

Consequently, in this full **scalar ordered closure**,

\[
\boxed{\operatorname{Ann}_{S_t}[\Omega]=2S_t.}
\tag{8}
\]

Indeed, (6) supplies the upper bound and the cocycle (5) the lower bound. Positive sewing multiples retain the value \(Q^m\pmod2\). This extends the earlier finite-field conclusion, without declaring that the functional descends through additional field-permutation or cyclic relations.

The next construction lies outside this scalar closure.

## An actual free dual stress pair

Work on the standing conformal-line branch

\[
V_2=K\omega,\qquad A_2=R\omega,
\qquad B(\omega,\omega)=\kappa=12n,
\qquad \nu=n/12.
\tag{9}
\]

Then the actual free dual lattice is

\[
U_2=R\,u,\qquad u=\kappa^{-1}\omega.
\tag{10}
\]

This is its free basis, not a division of a chain or a main quotient label. Also \(\omega\in I=A\cap\nu^{-1}U\), because

\[
B(\nu\omega,A_2)=\nu\kappa R=n^2R\subseteq R,
\]

and different conformal grades are orthogonal. Thus both moving labels \(\epsilon u\in\epsilon U\) and \(\omega\in I\) are allowed.

The actual cotangent OPE gives

\[
\boxed{
(\epsilon u)_3\omega=\epsilon\mathbf1,\quad
(\epsilon u)_2\omega=0,\quad
(\epsilon u)_1\omega=2\epsilon u,\quad
(\epsilon u)_0\omega=\epsilon Tu.
}
\tag{11}
\]

For example, \(\omega_3u=\mathbf1\) follows from the original normalization in (9); skew symmetry gives the same scalar product in the displayed order. It also gives the last two formulas. No coefficient \(\kappa/d\) occurs in (11). The free dual basis supplies a unit scalar return even when an ordinary stress-pair return has an even coefficient in the basis \(e\).

Use the full Tate functions

\[
H(z)=Z(z/t)-Z(z),
\qquad
Y(z,Q)
\]

where \(Y\) is the existing old integral Weierstrass function from the [ordered stress construction](ordered-stress-unit-relation.md#the-actual-ordered-cell). Its nodal value is

\[
Y(z,0)=-\frac{z^2}{(z-1)^3}.
\tag{12}
\]

The Cauchy function has

\[
\operatorname{Res}_{z=1}H(z)\,\frac{dz}{z}=-1,
\qquad
\operatorname{Res}_{z=t}H(z)\,\frac{dz}{z}=1.
\tag{13}
\]

Define the genuine four-field section

\[
\boxed{
\mathcal A:
\quad (e,e,\epsilon u,\omega)
\quad\text{in coordinates }(x,y,w,z),
\quad F_{\mathcal A}=H(y)H(w)Y(z),
\quad\mathbf1\otimes\mathbf1\text{ coefficients}.
}
\tag{14}
\]

Each factor is an actual global function with its previously supplied node representative and full forward sewing. Their product has only the allowed marked poles. There is no moving diagonal pole in (14); the singular state products in (11) nevertheless contribute genuine collision faces.

Place the unary marker on the **ordinary fourth field**:

\[
\boxed{
\mathcal U=\mathsf u_4(\mathcal A)
=(\mathcal A[\mathsf h_4],-H_4\mathcal A).
}
\tag{15}
\]

The source component in (15) is part of the chain. More explicitly, suppressing the untouched factors and labels, it is minus

\[
H_4(Y(z)\omega)
=(\delta_2Y+2DY+Y)\omega
 +(DY+2Y)T\omega+Y\,T^{[2]}\omega.
\tag{16}
\]

Thus (15) does not assume that either the kernel or the stress state is unary-horizontal.

## The marker-transfer face and every other support

For the collision \(w=z\), put \(w=z(1+s)\). The weight of its first state is two, so the exact coefficient family is

\[
C_j(z)
=[s^j](1+s)H(z(1+s)).
\tag{17}
\]

In particular

\[
C_0=H,\qquad C_1=(D+1)H,\qquad
C_3=(\delta_3+\delta_2)H=\mathscr L H,
\]

\[
\mathscr L=\binom{D+1}{3}.
\tag{18}
\]

The last operator is the established integral Hasse operation; the rational notation \((D^3-D)/6\) is only an identity for that integral operator.

The \(34\)-face augments the distribution factor on \(\epsilon u\) and retains the factor on the ordinary \(\omega\). Its scalar term therefore has the dual output \(v\) carrying the retained marker. Define the actual three-field sections

\[
\begin{aligned}
\mathcal S&=(e,e,v;\ H(y)Y(z)\mathscr L H(z)),\\
\mathcal P_0&=(e,e,\epsilon Tu;\ H(y)Y(z)H(z)),\\
\mathcal P_1&=(e,e,\epsilon u;\ H(y)Y(z)(D+1)H(z)).
\end{aligned}
\tag{19}
\]

With the inherited orientation in which the \(34\)-face has sign minus, its full marked contribution is

\[
\boxed{
b_{34}\mathcal U
=-\mathsf u_3(\mathcal S)
 -\mathsf u_3(\mathcal P_0)
 -2\mathsf u_3(\mathcal P_1).
}
\tag{20}
\]

Equation (20) retains the positive-weight fused states as well as the scalar return. The cone source on each summand is the actual \(-H_3\)-image from (3). The equality of those source components is precisely the residue compatibility of the independent unary action.

The remaining faces have the following complete support test. Their ordinary residue signs and coordinate transports are retained; none is deleted from \(\partial\mathcal U\).

| Face | Actual output or vanishing reason | Value under \(\Phi\) |
| --- | --- | --- |
| Any of \(12,13,14,23,24\) | Its earlier input is the scalar \(e\); its only nonzero scalar mode is \(-1\), while (14) is regular on that moving diagonal. | \(0\), since the face itself is zero. |
| First field at a marked point | The constant logarithmic coefficient is regular at both marks; scalar creation needs a pole. | \(0\). |
| Second field at the main or auxiliary mark | The simple residues of \(H(y)\) multiply the actual scalar state \(d\mathbf1\); the other moving states still include \(\epsilon u,\omega\). | \(0\). |
| Third field at the main mark | The creation term places the actual \(\epsilon\bar u\) in the main quotient coefficient, leaving moving states \(e,e,\omega\). | \(0\). |
| Third field at the auxiliary mark | The corresponding creation term places the actual free \(\epsilon u\), with its coordinate transport, in the auxiliary coefficient. | \(0\). |
| Fourth field at either mark | This removes the marked ordinary field. The whole cone chain, including (16), maps to zero by augmentation. | \(0\). |
| Paired node faces | The supplied opposite-coordinate actions and sewn coefficients remain. Removal of field four augments its marker; removal of another field leaves a positive-weight moving input or a dual coefficient. | \(0\). |
| The positive-weight terms in (20) | Their last moving state is \(\epsilon Tu\) or \(\epsilon u\), with the original free label. | \(0\). |

For the node assertion, the two stress inputs are quasiprimary. The prescribed inversion and scaling preserve their positive weight; they do not turn an individual remaining stress input into the vacuum. The actual paired node terms have not been set to zero merely by taking the nodal specialization.

Use the total convention

\[
\partial=b_{\mathrm{col}}+(-1)^r\partial_{\mathrm u}.
\]

Since \(r=4\) in (15), its unary differential is zero by (3). Equations (20) and the table therefore describe the entire boundary relevant to (5), with all remaining actual faces carried along:

\[
\boxed{
\Phi(\partial\mathcal U)
=-\Phi(\mathsf u_3(\mathcal S)).
}
\tag{21}
\]

In particular the marker was not on a dual input in (15). It becomes a dual-vacuum marker in the nonzero scalar term of (20). This is the actual ordinary-to-dual marker transfer absent from a projection by permanent physical color.

## The incoming residue is a unit modulo two

Define the full integral series

\[
\zeta(t,Q)
=\operatorname{Res}_{z=1}
Y(z,Q)\,\mathscr L H(z,Q)\,\frac{dz}{z}
\in S_t.
\tag{22}
\]

The function is integral because every function and Hasse coefficient in this actual residue is integral. Applying (4) to the separated kernel in (19), and using (13), gives

\[
\ell(F_{\mathcal S})=-\zeta(t,Q).
\]

Hence (21) is the literal boundary value

\[
\boxed{\Phi(\partial\mathcal U)=\overline{\zeta(t,Q)}.}
\tag{23}
\]

Its constant sewing coefficient has a short exact calculation. At \(Q=0\),

\[
H(z,0)=\frac z{z-t}-\frac z{z-1},
\qquad
\mathscr L\left(\frac z{z-a}\right)
=-\frac{a^2z^2}{(z-a)^4}.
\]

Consequently

\[
Y(z,0)\mathscr L H(z,0)\,\frac{dz}{z}
=\left(
-\frac{z^3}{(z-1)^7}
+\frac{t^2z^3}{(z-t)^4(z-1)^3}
\right)dz.
\tag{24}
\]

The first summand has zero residue at \(z=1\). The second gives the coefficient of \(s^2\) in
\(t^2(1+s)^3/(1-t+s)^4\). Thus

\[
\boxed{
\zeta(t,0)
=\frac{t^2(3t^2+6t+1)}{(t-1)^6},
\qquad
\overline{\zeta(t,0)}
=\frac{t^2}{(t-1)^4}.
}
\tag{25}
\]

The last expression is a unit in the original modulo-two two-mark ring. Therefore

\[
\boxed{
\overline{\zeta(t,Q)}
\in(S_t/2S_t)^\times.
}
\tag{26}
\]

No integral inverse of the numerator in (25) is used. Formula (26) only uses the inverse of its displayed modulo-two constant coefficient and formal forward sewing.

The author checked (25) symbolically and also derived it by the coefficient extraction in (24). This is a new finite residue calculation, not a rerun of the earlier stress or collision certificates.

The old ordered conductor \((Q^2)\) concerns a Laurent constant term of products of old one-mark stress functions. Here (22) is a marked residue involving the two-mark Cauchy function and the free dual stress basis. Formula (25) is outside that conductor hypothesis and leaves its theorem unchanged.

## Consequence for a larger detector

Equations (23)–(26) show that the zero extension (5) is not closed on the actual four-field attachment containing (14). Its failure persists after \(Q=0\); keeping only the constant sewing coefficient does not repair it.

For a precise extension condition, write the actual identity (20) together with all the table's remaining faces as

\[
\partial\mathcal U
=-\mathsf u_3(\mathcal S)+\mathcal E,
\tag{27}
\]

where \(\mathcal E\) is exactly their signed sum, including
\(-\mathsf u_3(\mathcal P_0)-2\mathsf u_3(\mathcal P_1)\), the main and free auxiliary coefficient terms, the paired node terms, and their ordinary unary-source components. This is a notation for specified residue faces, not an independently adjoined filler.

If \(\widehat\Phi\) extends the scalar functional and is closed on this diagram, it must satisfy

\[
\boxed{
\widehat\Phi(\mathcal E)
=\widehat\Phi(\mathsf u_3(\mathcal S))
=-\overline{\zeta(t,Q)}.
}
\tag{28}
\]

Thus its non-scalar or coefficient-colored values must supply a unit. The calculation does not prove that these values are impossible. It also does not identify the scalar chain \(\mathcal S\) with the root kernel \(K(x,y)L(y,z)\), or turn (27) into a primitive of \(\Omega\). Such an identification would require its own actual chain homotopy and all its source terms.

Any cyclic comparison containing this four-field residue diagram has to meet (28) already for its ordinary boundary. The node antipode \(\mathsf h\mapsto\mathsf h+\mathsf d\) does not change the displayed augmentation-derivation value, since \(\chi(\mathsf d)=0\). A leading cyclic cochain that is still the unchanged zero extension fails this ordinary condition; a Connes correction alone supplies no missing values in (28). No full native Connes operator is declared here.

## The original source remains

The labels in (10), (14), and every face above are kept in their original free integrated and auxiliary modules. Only the main marked face uses the prescribed quotient. The construction commutes with \(C\hookrightarrow U\), and does not replace that map by a faithful operator quotient.

In particular, retain the original root source relation

\[
\partial c=du-z,
\qquad z\text{ retained},
\tag{29}
\]

and its actual coefficient-resolution Tor representative \((c_0,-w_0)\), where \(c_0=dw_0\in C\). The letter \(u\) in (10) denotes a free dual stress basis and is unrelated to the source generator in (29).

The constant unary comparison relation \(\partial_{\mathrm u}\mathsf k=-2\mathsf u\), together with its modulo-four Tor cycle \(2\mathsf k\), is also retained. No quotient of either source resolution has been taken. Whether a larger attachment changes the homology classes represented by these chains requires further actual relations.

The new conclusions are therefore the scalar-closure extension (8), the full four-field marker-transfer face (20), and its invertible boundary value (23)–(26). They replace the earlier unspecified four-field risk by one explicit free-label OPE channel and the necessary non-scalar cochain value (28). The global nonvanishing of \(\Omega\), its possible full native primitive, and the original selected arithmetic period remain unresolved.
