# Elliptic stress discriminant relation

Research date: 2026-10-25. The [entry](../ENTRY.md) and current [next step](status.md#next-step) were read for batch 35 from `0cfd4ca`. A finite integral combination of actual old stress collisions cancels its complete stress component. Its full scalar differential has an explicit global primitive and the remaining constant is \(-4\Delta^2\), where the Tate discriminant \(\Delta\) is \(Q\) times a unit. The raw translation face also has an explicit old primitive.

This is a dyadic statement: the displayed primitive uses only the odd denominators three and five. The factor four is retained. The result does not assert that a \(Q^2\)-multiple of the original root or logarithmic tail is zero. Inserting the collision into a nonconstant multi-field kernel differentiates that kernel and leaves its corresponding return.

## Actual function and label

Use the integral old Tate functions and state frames of the [full Tate stress calculation](full-tate-stress-lift-reduction.md). Put

\[
X=P-2S_1,\qquad Y=V+S_1,\qquad
a=a_4,\qquad b=a_6,\qquad D=z\partial_z.
\]

They satisfy the integral identities

\[
\boxed{
Y^2+XY=X^3+aX+b,\qquad
DX=-X-2Y,\qquad DY=Y-3X^2-a.
}
\tag{1}
\]

Thus every polynomial used below is an actual old elliptic function, with only the allowed old marked pole and the supplied node extension. Define

\[
\boxed{\Delta=a^2-b-64a^3+72ab-432b^2.}
\tag{2}
\]

Since \(a=-5Q+O(Q^2)\) and \(b=-Q+O(Q^2)\), equation (2) gives \(\Delta=Q+O(Q^2)\). No inverse of \(\Delta\) or \(Q\) occurs below.

Let \(\lambda\omega\in I\) be an actual ordinary stress label and put

\[
a_f=J_{\lambda\omega}(f),\qquad
\kappa=12n,\qquad
\mathcal L f=\binom{D+1}{3}f=\frac{(D^3-D)f}{6}.
\tag{3}
\]

The operator in (3) is the actual Hasse central coefficient of the stress product. The fraction describes that operator in characteristic zero; it does not divide an unspecified current by six. On the polynomial functions used here its values are integral in the ring (1).

The complete geometric stress representative and its raw ordered OPE representative are

\[
\begin{aligned}
\mathscr G(f,g)
&=\lambda^2J_\omega((Df)g-fDg)
+J_{\lambda^2\kappa\mathbf1}((\mathcal L f)g),\\
\mathscr O(f,g)
&=\mathscr G(f,g)+\lambda^2\mathcal N_\omega(fg),
\end{aligned}
\tag{4}
\]

where

\[
\mathcal N_\omega(h)
=J_{T\omega}(h)+J_\omega((D+2)h)
=\nabla\mathsf u_\omega(h).
\tag{5}
\]

In this note \(\mathsf u_v(h)=v z^{\mathrm{wt}(v)}h\) is the ordinary \(I\)-valued zero-form. It uses the same global Spencer construction as the earlier dual-valued primitive, with the actual ordinary label and no added dual color.

The symbols in (4) carry their actual labels. In particular \(\lambda^2\omega\in I\), and the actual product \((\lambda\omega)_3(\lambda\omega)=\lambda^2\kappa\mathbf1\) lies in \(I\). Neither label is replaced by a divided scalar or discarded after it acts trivially on a quotient coefficient.

## A finite stress syzygy

For actual old functions \(f,g,h\), define the following literal linear combination of two-field terms:

\[
\mathsf T(f,g,h)
=f\boxtimes gh+g\boxtimes hf+h\boxtimes fg-1\boxtimes fgh.
\tag{6}
\]

Here \(r\boxtimes s\) means the actual ordered external two-field term with coefficient \(r(z_1)s(z_2)\) and labels \(a_r,a_s\). Its collision orientation has fused representative \(+\mathscr O(r,s)\). This notation does not impose antisymmetry on raw OPE sections or silently identify them with ordinary current-bar words. Other faces of a chain bearing this pair remain separate.

Writing \(\mathscr W(f,g)=(Df)g-fDg\), the Leibniz rule gives

\[
\boxed{
\mathscr W(f,gh)+\mathscr W(g,hf)
+\mathscr W(h,fg)-\mathscr W(1,fgh)=0.
}
\tag{7}
\]

This is an identity of actual functions, before any conformal projection. Thus (6) cancels the full stress component, not just its residue or vacuum action.

Set

\[
\mathsf T_m=\mathsf T(X,X,X^mY)
=2X\boxtimes X^{m+1}Y+X^mY\boxtimes X^2-1\boxtimes X^{m+2}Y,
\quad m=0,1,2.
\tag{8}
\]

Its scalar coefficient is

\[
H_m=2(\mathcal LX)X^{m+1}Y+\mathcal L(X^mY)X^2,
\tag{9}
\]

and its complete raw unary term is
\(2\lambda^2\mathcal N_\omega(X^{m+2}Y)\).
For later verification, the three scalar functions in the normal form (1) are

\[
\begin{aligned}
H_0={}&-14aX^3-12bX^2-18X^5-X^4+6X^3Y,\\
H_1={}&-a^2X^2-36aX^4-aX^3+2aX^2Y
-28bX^3-bX^2-43X^6-5X^5+14X^4Y+X^3Y,\\
H_2={}&-10a^2X^3-8abX^2-90aX^5-5aX^4+10aX^3Y\\
&-68bX^4-4bX^3+4bX^2Y-92X^7-14X^6+32X^5Y+4X^4Y.
\end{aligned}
\tag{10}
\]

Define the integral parameter polynomials

\[
\begin{aligned}
u_1&=(48a-1)(72a-864b-1),\\
u_2&=29568a^3-4710a^2+46224ab+131a
-142560b^2-798b-1.
\end{aligned}
\tag{11}
\]

Both have unit constant coefficient, but their inverses are unnecessary. The desired actual combination is

\[
\boxed{
\widehat{\mathsf T}
=13u_1\mathsf T_2-4u_2\mathsf T_1+\frac{89a}{3}\mathsf T_0.
}
\tag{12}
\]

All its coefficients are integral at two. Put

\[
\boxed{
F=13u_1X^4Y-4u_2X^3Y+\frac{89a}{3}X^2Y,\qquad
\widehat H=13u_1H_2-4u_2H_1+\frac{89a}{3}H_0.
}
\tag{13}
\]

The complete stress part of (12) is zero by (7), and its raw unary term is exactly \(2\lambda^2\mathcal N_\omega(F)\).

## The integral scalar primitive

There is the following explicit identity in the actual old function algebra:

\[
\boxed{\widehat H=DG'-4\Delta^2,\qquad
G'\in\mathbb Z[1/15][a,b,X,Y]/(Y^2+XY-X^3-aX-b).}
\tag{14}
\]

Here is a finite coefficient specification of the primitive, including its integrality certificate. Write

\[
15G'=\sum_{i=1}^{6}A_iX^i+\sum_{i=0}^{5}B_iX^iY.
\tag{15}
\]

Define

\[
\begin{aligned}
R={}&4096a^4+27648a^3b-128a^3-13680a^2b+a^2\\
&+162432ab^2+400ab-559872b^3-2592b^2-3b,\\
S={}&12288a^5-384a^4-23552a^3b+3a^3
+193536a^2b^2+688a^2b\\
&-720ab^2-5ab-24192b^3-32b^2.
\end{aligned}
\tag{16}
\]

The coefficients in (15) are

\[
\begin{aligned}
A_6={}&170u_1,& B_5={}&1380u_1,\\
A_5={}&-3(327936a^3-51924a^2+508896ab+1442a
-1581120b^2-8772b-11),\\
B_4={}&-30(231168a^3-54732a^2+576288ab+1646a
-1114560b^2-10716b-13),\\
A_4={}&-5(77024a^3-929664a^2b-2671a^2+19296ab+2160b^2-b),\\
A_3={}&5(97536a^4-14468a^3+21600a^2b+396a^2
+927936ab^2+1692ab\\
&\hspace{18mm}-3a-28512b^2-34b),\\
B_3={}&5(94208a^3-2184192a^2b+7772a^2-93024ab-162a
+423360b^2+2396b+3),\\
B_2={}&-10(20736a^4-4372a^3+73440a^2b+128a^2
-419904ab^2-1764ab\\
&\hspace{18mm}-a+6048b^2+8b),\\
A_2={}&5R,&B_1={}&10R,\\
A_1={}&-10S,&B_0={}&-20S.
\end{aligned}
\tag{17}
\]

Every coefficient in (17) is integral. Equations (1), (10), and (15)–(17) verify (14) by direct polynomial substitution; no power-series truncation or finite kernel search enters this verification. The author also checked that exact polynomial identity symbolically.

The small correction in (12) has a precise role. Before adding it, the rational primitive \(G\) of \(13u_1H_2-4u_2H_1+4\Delta^2\) has only one dyadically nonintegral monomial coefficient after normal-form collection: \(-89aX^4/12\). The exact identity

\[
\boxed{H_0=D\left(\frac{X^4}{4}+2X^3Y\right)}
\tag{18}
\]

shows that \((89a/3)\mathsf T_0\) cancels this denominator. The resulting \(G'\), rather than the rational primitive in (18) by itself, is the integral zero-form used in (14).

For the algebraic origin of the discriminant, put \(y=DX\), so that
\(y^2=p(X)=4X^3+X^2+4aX+4b\).
The product rule gives, as an intermediate rational de Rham identity,

\[
[H_m]=-\frac m6[X^{m-1}p(X)^2].
\tag{19}
\]

Reduction by
\(D(q(X)y)=p q'+p'q/2\)
gives \([H_j]=\alpha_j[X]+\gamma_j[1]\), with
\(\alpha_1=u_1/27720\), \(\alpha_2=u_2/90090\), and

\[
\alpha_2\gamma_1-\alpha_1\gamma_2=\frac{\Delta^2}{90090}.
\tag{20}
\]

Thus \(13u_1H_2-4u_2H_1\) cancels the full second scalar period and leaves \(-4\Delta^2\). Equations (15)–(18) supply the integral lift of that rational calculation. In particular the Laurent constant alone was not substituted for the full scalar current.

## The complete raw unary identity

The old zero-form carrying both primitives is

\[
\boxed{
\mathscr U
=2\lambda^2\mathsf u_\omega(F)
+\mathsf u_{\lambda^2\kappa\mathbf1}(G').
}
\tag{21}
\]

Consequently the oriented sum of the actual raw collision representatives in (12) is

\[
\boxed{
\mathscr O(\widehat{\mathsf T})
=\nabla\mathscr U
-4\Delta^2J_{\lambda^2\kappa\mathbf1}(1).
}
\tag{22}
\]

For the original scalar basis \(E_d=J_{d\mathbf1}(1)\), write
\(\lambda^2\kappa\mathbf1=\rho\,d\mathbf1\) in its actual free scalar label lattice. Then

\[
\boxed{
\mathscr O(\widehat{\mathsf T})
=\nabla\mathscr U+\Theta E_d,
\qquad \Theta=-4\rho\Delta^2,\qquad \rho=\lambda^2\kappa/d.
}
\tag{23}
\]

Extracting \(\rho\) in (23) means expressing an existing scalar label in its specified basis. It does not adjoin \(d^{-1}\mathbf1\), invert a conductor, or assert that \(\rho\) is a unit outside the stated conformal branch.

All the zero-forms in (21) are global old sections. Their kernels are polynomials in the actual \(X,Y\), and their labels belong to \(I\). The [global unary construction](global-unary-stress-filler.md) therefore extends the primitive itself through the supplied node and retains the forward-sewn pair of node faces. No quasiperiodic antiderivative such as \(Z\), and no separate deletion of a node branch, is used.

Equation (22) specifies the collision and unary faces. It does not remove the marked coefficient actions or identify a geometric collision chain with an ordinary enveloping-algebra bar. On the main coefficient \(\epsilon\bar{\mathbf1}\), the ordinary old creation lies in \(\epsilon I\subseteq\epsilon C\) and vanishes only after passing to that quotient. The same creation is retained in the original free coefficient resolution. The auxiliary coefficient and every integrated label are unchanged.

Finally, for a further nonconstant configuration kernel \(K\),
\[
\nabla(K\mathscr U)=K\nabla\mathscr U+(dK)\mathscr U.
\tag{24}
\]
Hence replacing the raw unary term of the collision by its actual primitive leaves the explicit kernel-derivative term in (24). The pure current relation (23) alone is not a filler for the resulting three-field chain, and it installs no parameter connection. Those returning faces, the original root Tor, and the native old/cyclic attachment remain part of the subsequent comparison.

## The unresolved unit refinement

Extending (8)–(9) to \(m=3\), put

\[
u_3=-74496a^3+539136a^2b+6270a^2-57456ab-144a
+142560b^2+798b+1.
\tag{25}
\]

The same exact rational reduction gives

\[
13u_1H_3-u_3H_1=D G_{\mathrm{rat}}+\Delta^2.
\tag{26}
\]

For the primitive with zero constant coefficient, its collected coefficients have common denominator \(420\); thus (26) alone is not an integral unary relation at two. Among its fractional terms are
\(-X^3Y/4\) and \(-(a^2-3b)XY/6\).
Neither a Laurent-period match nor multiplication by a positive power of \(Q\) makes that specified primitive integral over the full sewing completion.

There are actual additional stress combinations with rationally exact scalar output. For example,

\[
\mathsf T(X,Y,XY)
\]

has scalar primitive

\[
\frac{X^2}{12}
\left(
49X^4+3X^3-42X^2Y+57aX^2-3XY
+3aX+56bX-6aY+3a^2+3b
\right).
\tag{27}
\]

Such exact combinations can repair some of the fractional coefficients in (26). The present calculation does not supply a complete integral repair. In particular the exact combinations \(4\mathsf T_3+4a\mathsf T_1+\mathsf T_2\) and \(\mathsf T(XY,XY,Y)-3\mathsf T_3\) have dyadically integral \(XY\)-coefficients in their primitives and do not supply the remaining half-integral \(a^2XY\) coefficient.

The [scalar unary criterion](scalar-unary-cartier-criterion.md) gives exact global tests modulo two and four. Its involution obstruction for the raw integral span of \(2\mathsf T(X^i,X^j,Y)+ij\mathsf T_{i+j-2}\) is only a restriction on that specified span. It does not cover its saturation or the additional combination (27). No general impossibility theorem for the full stress-collision sector, and no smaller universal conductor than the proved relation (23), is asserted here.
