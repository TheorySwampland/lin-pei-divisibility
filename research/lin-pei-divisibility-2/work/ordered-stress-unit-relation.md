# Ordered stress unit relation

Research date: 2026-10-25. The [entry](../ENTRY.md) and current [next step](status.md#next-step) were read for batch 36 from `47c991a`. The unit-coefficient refinement of the [elliptic stress relation](elliptic-stress-discriminant-relation.md) has an explicit integral solution on the free ordered two-field cover. Three literal integral corrections remove the fractional scalar primitive, giving the full scalar current \(\Delta^2\), with its other elliptic period zero.

This ordered-cover result does not yet descend to the accepted signed field-permutation source. One correction is zero in that source but its raw face has a nonzero scalar unary class of exact order two. The note specifies both the integral unit identity and this precise descent defect. It does not replace the source by an exterior or rational current model.

## The actual ordered cell

Work over the dyadic base and use the actual old function ring
\[
A=S[X,Y]/(Y^2+XY-X^3-aX-b),
\]
with coefficientwise completion when required. The supplied derivation and discriminant are
\[
DX=-X-2Y,\qquad DY=Y-3X^2-a,\qquad
\Delta=a^2-b-64a^3+72ab-432b^2=Q+O(Q^2).
\tag{1}
\]
All functions below belong to the old elliptic algebra and have only its allowed marked pole. Put
\[
\mathcal L=\binom{D+1}{3}=\frac{D^3-D}{6},
\qquad
\mathscr W(f,g)=(Df)g-fDg.
\tag{2}
\]
The operator \(\mathcal L\) is the actual integral Hasse coefficient.

The notation \(f\boxtimes g\) means the literal ordered section with kernel \(f(z_1)g(z_2)\), carrying the two actual labels \(J_{\lambda\omega}(f)\), \(J_{\lambda\omega}(g)\), where \(\lambda\omega\in I\). It lies in the monic integral ordered lattice \(A\otimes_S A\). No antisymmetric quotient is imposed at this stage.

Retain
\[
\mathsf T(f,g,h)=f\boxtimes gh+g\boxtimes hf+h\boxtimes fg-1\boxtimes fgh,
\qquad
\mathsf T_m=\mathsf T(X,X,X^mY).
\tag{3}
\]
Its complete stress output is zero, and its scalar output is
\[
H_m=2(\mathcal LX)X^{m+1}Y+\mathcal L(X^mY)X^2.
\tag{4}
\]
Define
\[
\begin{aligned}
u_1&=(48a-1)(72a-864b-1),\\
u_3&=-74496a^3+539136a^2b+6270a^2-57456ab-144a
+142560b^2+798b+1.
\end{aligned}
\tag{5}
\]
The preceding rational full-period calculation gives
\[
H_c:=13u_1H_3-u_3H_1=DG_c+\Delta^2.
\tag{6}
\]
Here \(G_c\) denotes the polynomial primitive with zero scalar constant coefficient; its denominator is \(420\). The final primitive below is specified independently by a complete integral coefficient table.

Set
\[
\boxed{
\begin{aligned}
f&=XY+aX^2,\\
r&=X^7+X^5Y+aX^4+aX^3Y+bX^3
+(a^2+b)XY+(a^3+ab)X.
\end{aligned}}
\tag{7}
\]
The new ordered combination is
\[
\boxed{
\begin{aligned}
\Psi={}&13u_1\mathsf T_3-u_3\mathsf T_1
-f\boxtimes f-b(X^2\boxtimes X^2)\\
&-(1\boxtimes r+r\boxtimes1).
\end{aligned}}
\tag{8}
\]
Every coefficient and each separate kernel in (8) is integral. In particular neither the diagonal nor the symmetric correction is obtained by dividing a chain by two.

The diagonal terms and the symmetric pair have zero \(\mathscr W\)-output separately. Consequently the entire stress output of \(\Psi\) is zero. Its full scalar function is
\[
\boxed{
H_\Psi=H_c-(\mathcal Lf)f-b\,\mathcal L(X^2)X^2-\mathcal Lr.
}
\tag{9}
\]

## The integral primitive

There is the exact polynomial identity
\[
\boxed{
H_\Psi=DG+\Delta^2,\qquad
G\in\mathbb Z[1/105][a,b,X,Y]/(Y^2+XY-X^3-aX-b).
}
\tag{10}
\]
The complete coefficient formula for \(105G\) is given below. Thus (10) uses no dyadic denominator, no sewing inversion, and no replacement of a scalar differential by its Laurent constant.

The construction is systematic. For any actual functions \(v,w\), define the rational primitive expressions
\[
\begin{aligned}
K_{\mathrm{diag}}(v)
&=\frac{2vD^2v-(Dv)^2-v^2}{12},\\
K_{\mathrm{sym}}(v,w)
&=\frac{vD^2w+wD^2v-(Dv)(Dw)-vw}{6}.
\end{aligned}
\tag{11}
\]
The product rule gives exact identities
\[
\boxed{
DK_{\mathrm{diag}}(v)=(\mathcal Lv)v,\qquad
DK_{\mathrm{sym}}(v,w)=(\mathcal Lv)w+v\mathcal Lw.
}
\tag{12}
\]
These formulas compute primitive defects of actual integral ordered cells; their denominators do not define divided cells.

First put
\[
G_1=G_c-K_{\mathrm{diag}}(f)-bK_{\mathrm{diag}}(X^2).
\tag{13}
\]
The quarter denominators cancel. To display the remaining integrality calculation completely, the only coefficients of \(G_1\) with even denominator in monic normal form are the following:
\[
\begin{array}{c|c@{\qquad}c|c@{\qquad}c|c}
\text{monomial}&\text{coefficient}&
\text{monomial}&\text{coefficient}&
\text{monomial}&\text{coefficient}\\ \hline
X^7&3263/210&X^5Y&649/30&aX^4&-103/30\\
aX^3Y&1069/30&bX^3&-31/10&a^2XY&-1/6\\
bXY&1/2&a^3X&1/2&abX&-5/6
\end{array}
\tag{14}
\]
Each twice-coefficient reduces to one modulo two. Therefore
\[
\boxed{G_1-r/2\in A,\qquad \bar D\bar r=0.}
\tag{15}
\]
The second equality follows directly from (1). The operator identity \(\bar D^2=\bar D\) also holds on this integral Tate algebra. Since
\[
K_{\mathrm{sym}}(1,r)=\frac{D^2r-r}{6},
\]
equation (15) implies
\[
K_{\mathrm{sym}}(1,r)-r/2=\frac{D^2r-4r}{6}\in A.
\tag{16}
\]
The final integral primitive is precisely
\[
\boxed{
G=G_c-K_{\mathrm{diag}}(f)-bK_{\mathrm{diag}}(X^2)
-K_{\mathrm{sym}}(1,r).
}
\tag{17}
\]
Equations (12) and (6) prove (10). Formula (14) and the final coefficient table verify integrality without an unproved saturation or a bounded search among higher kernels. The constant term fixed by (17) is retained; no later scalar normalization is silently applied.

## The full raw face

Let \(\kappa=12n\), and retain the raw ordered OPE formula
\[
\mathscr O(v,w)
=\lambda^2J_\omega(\mathscr W(v,w))
+J_{\lambda^2\kappa\mathbf1}((\mathcal Lv)w)
+\lambda^2\mathcal N_\omega(vw).
\tag{18}
\]
Here \(\mathcal N_\omega(h)=\nabla\mathsf u_\omega(h)\), and \(\mathsf u_v(h)=v z^{\mathrm{wt}(v)}h\) is the actual ordinary zero-form. All labels in the following primitive belong to \(I\).

The exact raw stress-unary kernel of (8) is
\[
\boxed{
\Phi=2(13u_1X^5Y-u_3X^3Y)-f^2-bX^4-2r.
}
\tag{19}
\]
Thus the complete old primitive and raw face are
\[
\boxed{
\mathscr U=\lambda^2\mathsf u_\omega(\Phi)
+\mathsf u_{\lambda^2\kappa\mathbf1}(G),\qquad
\mathscr O(\Psi)=\nabla\mathscr U+\Delta^2J_{\lambda^2\kappa\mathbf1}(1).
}
\tag{20}
\]
If \(E_d=J_{d\mathbf1}(1)\) is the original scalar basis, write the actual label \(\lambda^2\kappa\mathbf1=\rho\,d\mathbf1\). Then the scalar term in (20) is \(+\rho\Delta^2E_d\), with \(\rho=\lambda^2\kappa/d\). This is a unit coefficient in the stated branch when \(\rho\) is a unit; no scalar basis is changed.

Every kernel and the primitive itself is a polynomial in the supplied old functions, so the actual node extension and paired forward sewing apply before taking any nodal specialization. Old marked creation on \(\epsilon\bar{\mathbf1}\) vanishes only in the quotient by \(\epsilon C\). Its original free coefficient return, the auxiliary coefficient, and all integrated labels remain. A further configuration kernel contributes its derivative:
\[
\nabla(K\mathscr U)=K\nabla\mathscr U+(dK)\mathscr U.
\tag{21}
\]
The parameter derivative of (20) likewise differentiates all coefficients. Equation (20) alone supplies neither of these extra attachments.

## The signed permutation defect

The accepted source uses signed field permutation without averaging. In that source
\[
1\boxtimes r+r\boxtimes1=0,\qquad
2(f\boxtimes f)=0.
\tag{22}
\]
These relations must be compared with actual unary faces before the free ordered identity (20) can be used there.

For the symmetric correction its raw face is exactly
\[
\boxed{
\mathscr O(1,r)+\mathscr O(r,1)
=\nabla(2\lambda^2\mathsf u_\omega(r))
+J_{\lambda^2\kappa\mathbf1}(\mathcal Lr).
}
\tag{23}
\]
The scalar term in (23) is not an integral old scalar unary image. To see this on the full global algebra, let \(c=a^2+b\) modulo two. Direct reduction of (1) gives
\[
\boxed{
\overline{\mathcal Lr}
=X^8+X^7+aX^6+aX^5+X^5Y
+c(X^3+XY)+ac(X^2+X)+c^2.
}
\tag{24}
\]
It is nonzero, since the coefficient of \(X^8\) in monic normal form is one, and
\[
\bar D\,\overline{\mathcal Lr}=0.
\]
The [global scalar unary criterion](scalar-unary-cartier-criterion.md) states that \(\bar h\) is in \(\operatorname{im}\bar D\) precisely when \(\bar D\bar h=\bar h\). Hence (24) cannot be a unary image even modulo two.

Its exact order is nevertheless two:
\[
\boxed{
2\mathcal Lr=D\left(\frac{(D^2-1)r}{3}\right),
\qquad \frac{(D^2-1)r}{3}\in A.
}
\tag{25}
\]
The nonzero class of \(\mathcal Lr\) therefore has exact order two in \(A/DA\), and in the scalar unary cokernel modulo four. With \(\rho\) a unit, this remains a nonzero order-two defect in the original scalar basis; it cannot be removed by retaining only its zero Laurent period.

Both unary stages can be written with their actual labels. Put
\[
\mathscr V=4\lambda^2\mathsf u_\omega(r)
+\mathsf u_{\lambda^2\kappa\mathbf1}\left(\frac{(D^2-1)r}{3}\right).
\tag{26}
\]
Then twice the raw face in (23) is \(\nabla\mathscr V\). Thus twice the symmetric ordered cell minus its unary cell has zero collision–unary boundary, with these fixed representatives. Free marked faces must still be retained when this component is attached to the original free coefficient resolution. No formal repair cell is adjoined and declared native.

The selected diagonal has a related defect. For \(f\) in (7),
\[
\overline{\mathcal Lf}
=X^4+X^3+XY+aX^2+aX+a^2+b,
\tag{27}
\]
whose square has leading monomial \(X^8\). The exact modulo-four scalar criterion applied to \(2(\mathcal Lf)f\) has obstruction
\[
(\overline{\mathcal Lf})^2\ne0.
\tag{28}
\]
Concretely, put \(h=(1-\bar D)((\overline{\mathcal Lf})\bar f)\). In the exact modulo-four criterion \(\bar N=\bar{\mathcal L}\), and substitution of (1) and (27) gives \(h-\bar N h=(\overline{\mathcal Lf})^2\). Hence the doubled diagonal scalar face is not unary exact modulo four. On the other hand
\[
4(\mathcal Lf)f=D\bigl(4K_{\mathrm{diag}}(f)\bigr),
\qquad 4K_{\mathrm{diag}}(f)\in A,
\tag{29}
\]
so its doubled face has a nonzero class of exact order two.

Equations (23)–(29) identify the missing compatibility in this presentation. They do not assert that the full geometric source is inconsistent: additional actual field-permutation/unary data could change the comparison. They do show that the displayed free ordered residue map and its unit identity cannot simply be passed to the signed source. The original source relation, its old component, its root Tor and its native cyclic class remain unchanged by this calculation.

In a strictly alternating Lie quotient that receives the raw OPE as its bracket, the symmetric and diagonal corrections have zero image. Equation (20) then gives a unit-\(\Delta^2\) bracket relation in that quotient. Such a quotient necessarily imposes additional relations killing the displayed old scalar unary torsion; it cannot be identified with the raw geometric source merely by quoting that relation. The [ordered conductor theorem](ordered-stress-conductor-ideal.md) computes the scalar constant ideal as exactly \((Q^2)\) on the free ordered cover, with the same distinction about descent.

## Coefficient certificate

The following specifies the primitive in (10), with no reference to an unspecified rational antiderivative:
\[
\boxed{105G=\sum_{i=0}^{8}A_iX^i+\sum_{i=0}^{6}B_iX^iY.}
\tag{30}
\]
All listed coefficients are integer polynomials in \(a,b\).

\[
\begin{aligned}
A_0&=- 35 \left(a^{4} - a^{2} b - 3 b^{2}\right) ,\\
A_1&=7 \left(30720 a^{5} - 960 a^{4} - 58880 a^{3} b + 15 a^{3} + 663552 a^{2} b^{2} + 1720 a^{2} b - 2156544 a b^{3} - 8040 a b^{2} - 5 a b - 15552 b^{3} - 88 b^{2}\right) ,\\
A_2&=- 7 \left(5120 a^{4} + 124416 a^{3} b - 145 a^{3} - 1078272 a^{2} b^{2} - 20220 a^{2} b + 5 a^{2} + 225504 a b^{2} + 706 a b - 699840 b^{3} - 3240 b^{2}\right) ,\\
A_3&=- 7 \left(279168 a^{4} - 1886976 a^{3} b - 23535 a^{3} + 201096 a^{2} b + 673 a^{2} - 457488 a b^{2} - 2555 a b - 1944 b^{2} + 79 b\right) ,\\
A_4&=7 \left(3616 a^{3} - 1038528 a^{2} b - 125 a^{2} + 11860992 a b^{2} + 35274 a b - 89 a - 244404 b^{2} - 346 b\right) ,\\
A_5&=21 \left(7104 a^{3} + 898560 a^{2} b - 10391 a^{2} + 108504 a b + 278 a - 395280 b^{2} - 2343 b - 4\right) ,\\
A_6&=- 7 \left(864 a^{2} - 10368 a b + 425 a + 216 b + 44\right) ,\\
A_7&=12 \left(469872 a^{2} - 5638464 a b - 16315 a + 117468 b + 47\right) ,\\
A_8&=-3675.\\
\end{aligned}
\]

\[
\begin{aligned}
B_0&=56 \left(7680 a^{5} - 240 a^{4} - 14720 a^{3} b + 165888 a^{2} b^{2} + 430 a^{2} b - 539136 a b^{3} - 2010 a b^{2} - 5 a b - 3888 b^{3} - 7 b^{2}\right) ,\\
B_1&=- 14 \left(5120 a^{4} + 124416 a^{3} b - 160 a^{3} - 1078272 a^{2} b^{2} - 20220 a^{2} b + 5 a^{2} + 225504 a b^{2} + 556 a b - 699840 b^{3} - 3240 b^{2}\right) ,\\
B_2&=7 \left(186624 a^{4} - 1617408 a^{3} b - 15610 a^{3} + 172368 a^{2} b + 164 a^{2} - 510624 a b^{2} - 2850 a b + 5 a + 3888 b^{2} - 68 b\right) ,\\
B_3&=7 \left(286592 a^{3} - 1403136 a^{2} b - 23755 a^{2} - 8626176 a b^{2} + 192408 a b + 497 a - 349488 b^{2} - 2987 b\right) ,\\
B_4&=21 \left(2315136 a^{3} - 20846592 a^{2} b - 152222 a^{2} + 1335888 a b + 2866 a - 2786400 b^{2} - 15558 b - 7\right) ,\\
B_5&=21 \left(373824 a^{2} - 4485888 a b - 12980 a + 93456 b + 79\right) ,\\
B_6&=546 \left(99648 a^{2} - 1195776 a b - 3460 a + 24912 b + 23\right).\\
\end{aligned}
\]

Substitution of (1), (4), (7), (9), and (30) verifies \(H_\Psi-DG-\Delta^2=0\) as a polynomial identity. The author checked that exact identity and the displayed normal-form denominator cancellation symbolically, rather than at finitely many sewing orders. The formula is a complete integral ordered-cover result. Its signed-source descent remains subject to the explicit order-two defects above.
