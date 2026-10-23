# Ternary collision kernel

Status: a rooted three-field elliptic kernel now gives an explicit integral degree-three collision relation, including both adjacent products, the nonadjacent OPE, and every main-point face. With conformal outer inputs, its nonadjacent face contains a specified unit-state term with coefficient \(12n\), alongside \(T\omega\) and \(2\omega\). Relative to the allowed scalar-current generator \(d\mathbf1\), its coefficient is \(12n/d\), which is a unit when \(n\) is locally invertible and both conformal labels are allowed unscaled. The critical even dyadic case has a different valuation. The canonical unit insertion does not simply contract the remaining binary relation: its nondegenerate faces cancel in pairs. No vanishing of the selected unit-current period is proved. Written 2026-10-23.

## Scope and rooted kernel

The [entry](../ENTRY.md) was reread in full. Retain the actual ideal \(I\), the main module \(M=Q_\nu\), the auxiliary module \(A_I^\circ\), and the original marks \(1,t\). All state labels below lie in \(I\). Write

\[
H_t(z)=Z(z/t)-Z(z),
\quad
K_t(z,w)=Z(z/w)-Z(z)+Z(w)-Z(t),
\]
\[
F_t(z,w)=K_t(z,w)H_t(w).
\tag{1}
\]

The [global binary homotopy](global-product-cone-homotopy.md) uses \(F_t\). Its degree-three continuation is the actual kernel

\[
\boxed{
G_t(x,y,z)=K_t(x,y)K_t(y,z)H_t(z).
}
\tag{2}
\]

It is elliptic in all three moving variables. Its moving collision poles are \(x=y\) and \(y=z\); the remaining poles are at the old mark in each variable and at \(z=t\). There is no \(x=z\) pole away from the other collision divisors. Nevertheless the \(x=z\) OPE face is not zero, because its regular kernel coefficients multiply nonnegative state products.

The integral node-chart representatives already used for each \(K_t\) and \(H_t\) apply to their product. Thus (2) is regular away from the actual collision and marked-point divisors in the simultaneous node chart. As in the binary calculation, on the normalization its branch faces are retained and paired through the full opposite-coordinate action and forward sewing. They are not individually discarded or critically projected before that pairing.

For homogeneous \(c\in I_h\), \(b\in I_k\), \(a\in I_\ell\), and \(u\in M_m\), denote by \(\mathcal U_{c,b,a}(u)\) the three-field chain with coefficient (2), weight factor \(x^{h-1}y^{k-1}z^{\ell-1}\), main coefficient \(u\), and auxiliary vacuum. Denote a two-field chain with arbitrary displayed scalar coefficient by

\[
\mathcal T_{b,a}(f;u\otimes v).
\tag{3}
\]

This notation includes the actual logarithmic weight factors and residue-coordinate transport. It does not replace the collision chains by ordinary Chevalley wedges.

## All degree-three faces

Keep the binary coefficient families

\[
C_{h,j}(y)=[v^j](1+v)^{h-1}K_t(y(1+v),y),
\]
\[
L_{h,r}(y)=[v^r](1+v)^{h-1}K_t(1+v,y),
\]
\[
B_{\ell,r}(y)=[v^r](1+v)^{\ell-1}
K_t(y,1+v)H_t(1+v).
\tag{4}
\]

Define the three main-point coefficients by

\[
M^1_r(y,z)=L_{h,r}(y)F_t(y,z),
\]
\[
M^2_r(x,z)=[v^r](1+v)^{k-1}
K_t(x,1+v)K_t(1+v,z)H_t(z),
\]
\[
M^3_r(x,y)=K_t(x,y)B_{\ell,r}(y).
\tag{5}
\]

The diagonal coefficients are

\[
D^{12}_j(y,z)=C_{h,j}(y)F_t(y,z),
\]
\[
D^{23}_j(x,z)=H_t(z)[v^j](1+v)^{k-1}
K_t(x,z(1+v))K_t(z(1+v),z),
\]
\[
D^{13}_j(y,z)=H_t(z)K_t(y,z)[v^j](1+v)^{h-1}
K_t(z(1+v),y).
\tag{6}
\]

Use the orientation extending the binary convention: a main action removing the \(i\)-th moving input has sign \((-1)^i\); a diagonal product is first given the usual ordered collision sign and then placed in the displayed remaining-label order. The complete differential is

\[
\boxed{
\begin{aligned}
d_3\mathcal U_{c,b,a}(u)
={}&-\mathcal T_{c,b}(F_t;u\otimes a)\\
&-\sum_r\mathcal T_{b,a}(M^1_r;c_ru\otimes\mathbf1)\\
&+\sum_r\mathcal T_{c,a}(M^2_r;b_ru\otimes\mathbf1)\\
&-\sum_r\mathcal T_{c,b}(M^3_r;a_ru\otimes\mathbf1)\\
&-\sum_j\mathcal T_{c_jb,a}(D^{12}_j;u\otimes\mathbf1)\\
&+\sum_j\mathcal T_{c,b_ja}(D^{23}_j;u\otimes\mathbf1)\\
&-\sum_j\mathcal T_{b,c_ja}(D^{13}_j;u\otimes\mathbf1).
\end{aligned}
}
\tag{7}
\]

The main ranges start at \(-1,-2,-2\) and end at \(h+m-1,k+m-1,\ell+m-1\), respectively. The diagonal ranges are

\[
-1\le j\le h+k-1,\qquad
-1\le j\le k+\ell-1,\qquad
0\le j\le h+\ell-1.
\tag{8}
\]

Every sum is finite on the indicated input. Only the last moving variable has an auxiliary-vacuum face: at \(z=t\), the residue replaces \(a\) by its actual creation state and gives \(K_t(x,y)K_t(y,t)=F_t(x,y)\). The other two auxiliary faces vanish by creation and regularity.

The lowest main coefficients exhibit the retained double poles:

\[
M^2_{-2}=-H_t(z),\qquad M^2_{-1}=-kH_t(z),
\]
\[
M^3_{-2}=-K_t(x,y),\qquad M^3_{-1}=-\ell K_t(x,y).
\tag{9}
\]

For example,
\(K_t(x,1+v)=v^{-1}+1-Z(t)+O(v)\) and
\(K_t(1+v,z)=-v^{-1}-Z(t)+O(v)\), whose product starts with \(-v^{-2}-v^{-1}\). This gives the first line of (9) after multiplying the state-weight frame. No main action in (7) is removed on the basis of a chosen scalar grading.

The relation \(d_2d_3=0\) is the ordinary nested-residue Jacobi identity with these actual coefficients and the paired node faces. Thus (7) is a genuine integral degree-three relation in the finite global collision enlargement. It does not assert an identification of that enlargement with the full native derived chiral pushforward.

## The derivative terms in the adjacent comparison

The second adjacent face is not merely another copy of the first binary kernel. Put

\[
A_r(x,z)=[v^r]K_t(x,z(1+v)),\qquad r\ge0.
\]

Then

\[
\boxed{
D^{23}_j(x,z)
=H_t(z)K_t(x,z)C_{k,j}(z)
+H_t(z)\sum_{r=1}^{j+1}A_r(x,z)C_{k,j-r}(z).
}
\tag{10}
\]

The extra finite Hasse terms are part of the actual product reassociation. Dropping them would turn (7) into a false comparison between two unchanged Cauchy sections. They are also the terms through which the nonadjacent collision interacts with the two adjacent faces.

## The conformal central face

Take the outer inputs to be \(c=\lambda\omega\) and \(a=\mu\omega\), with both belonging to \(I\). The unscaled conformal products are

\[
\omega_0\omega=T\omega,\qquad
\omega_1\omega=2\omega,\qquad
\omega_2\omega=0,\qquad
\omega_3\omega=12n\mathbf1.
\tag{11}
\]

The nonadjacent face in (7) is therefore exactly

\[
\boxed{
-\lambda\mu\left(
\mathcal T_{b,T\omega}(N_0;u\otimes\mathbf1)
+2\mathcal T_{b,\omega}(N_1;u\otimes\mathbf1)
+12n\mathcal T_{b,\mathbf1}(N_3;u\otimes\mathbf1)
\right),
}
\tag{12}
\]

where

\[
N_j(y,z)=H_t(z)K_t(y,z)
[v^j](1+v)K_t(z(1+v),y).
\tag{13}
\]

The last notation in (12) means the single allowed label \(12n\lambda\mu\mathbf1\), rather than an assertion that \(\mathbf1\) itself is an allowed current label. This distinction is essential for the selected scalar-current lattice.

All three coefficients are explicit. Let \(P(z)=-z\partial_zZ(z)\) and let \(R_t\) be the integral even series from [the Tate cyclic kernel identity](tate-cyclic-kernel.md). Then

\[
\boxed{
N_0=H_t(z)\left(
R_t+P(t)-P(y/z)-P(y)-P(z)
\right),
}
\]
\[
\boxed{
N_1=N_0+H_t(z)K_t(y,z)\bigl(P(z)-P(z/y)\bigr).
}
\tag{14}
\]

For the central coefficient, define the integral Hasse operator

\[
\mathscr H_3=z^3\partial_z^{[3]}+z^2\partial_z^{[2]}.
\]

Then

\[
\boxed{
N_3=H_t(z)K_t(y,z)
\mathscr H_3\bigl(Z(z/y)-Z(z)\bigr).
}
\tag{15}
\]

On a Laurent monomial \(z^m\), the multiplier of \(\mathscr H_3\) is
\(\binom m3+\binom m2=\binom{m+1}{3}\), an integer for every \(m\in\mathbb Z\). Over the fraction field one may rewrite \(\mathscr H_3=(D^3-D)/6\), but that notation is not permission to divide an arbitrary current by six. In particular the integral central face in (12) cannot be reduced from \(12n\) to \(2n\) by discarding the divisibility inherent in \(D^3-D\).

## The allowed scalar-current normalization

Write \(I_0=dR\mathbf1\), and take \(\nu=n/12\) in the nontrivial arithmetic case. The central current in (12) has coefficient

\[
\boxed{\frac{12n\lambda\mu}{d}}
\tag{16}
\]

relative to the allowed scalar-current generator \(d\mathbf1\). It is not \(12n\lambda\mu\) times an allowed current labelled by \(\mathbf1\).

If \(n,\lambda,\mu\) are local units, (16) is a unit at each relevant prime. Thus the conformal central face could control the retained \(d\mathbf1\)-period if the other explicit faces of (7) are treated by a compatible cochain or homotopy. The observation that \(12n\) is divisible by \(d\) does not by itself make this central face invisible.

The even dyadic case differs. In an arbitrary DVR above two, with \(v(n)=v(2)\), the nontrivial target has \(v(d)=v(2)\), whereas

\[
v\left(\frac{12n\lambda\mu}{d}\right)
=2v(n)+v(\lambda)+v(\mu)\ge2v(d).
\tag{17}
\]

More generally the equality in (17) holds whenever \(v(n)<v(12)\), with the obvious interpretation at the chosen prime. Hence this central multiplier kills a coefficient already annihilated by \(d\) in the critical even dyadic case. It cannot remove that case's selected scalar-current endpoint by cancellation. Nonunit conformal-label factors \(\lambda,\mu\) must likewise be retained.

Equation (16) identifies the useful arithmetic channel, but does not solve it: the unit-state face has the nontrivial kernel (15), and the adjacent, main-point, and descendant faces in (7) and (12) remain present.

## What a unit insertion actually does

The canonical rooted construction does not supply a primitive merely by adding an allowed scalar unit label. Let \(q\mathbf1\in I_0\).

* If the last input is \(a=q\mathbf1\), its auxiliary face is \(-q\mathcal T_{c,b}(F_t;u\otimes\mathbf1)\). The \(23\) collision has only mode \(-1\) and gives \(+q\mathcal T_{c,b}(F_t;u\otimes\mathbf1)\). They cancel. Its main-point face is zero because the scalar field has only mode \(-1\), while \(M^3_{-1}=-\ell K_t=0\) for \(\ell=0\).
* If the middle input is \(b=q\mathbf1\), the two adjacent collisions give \(-q\mathcal T_{c,a}(F_t)\) and \(+q\mathcal T_{c,a}(F_t)\). They cancel. The middle main-point face is zero because \(M^2_{-1}=-kH_t=0\).
* If the first input is \(c=q\mathbf1\), its main-point face gives \(+q\mathcal T_{b,a}(F_t)\), since \(L_{0,-1}=-1\). The \(12\) collision gives its negative. The nonadjacent face is zero by the unit creation identity.

In each case the remaining terms still contain the unit-labelled moving field. These are exact face cancellations in (7), not an assertion that all unit-labelled global currents are degenerate. They show why attaching the canonical Cauchy-root unit to a kernel identity does not automatically make its nondegenerate binary face a boundary.

## Relation to the six cyclic kernels

The six-term identity in [the preceding kernel calculation](tate-cyclic-kernel.md) is

\[
\Lambda_++\Lambda_-
=1-2(P(x)+P(y)+P(z))+12S_1.
\tag{18}
\]

As a three-moving-field coefficient, every term of (18) has poles only at moving diagonals and the old mark; it has no auxiliary pole. With an auxiliary vacuum, that chain lies in the old part. It is therefore not yet a cyclic norm of the retained auxiliary scalar-current endpoint. Introducing an auxiliary Cauchy root changes the problem to a chain such as (2), with precisely the extra faces in (7). The unit tests above make the simplest possible attachment explicit.

The new relation (7) is the actual higher state-product completion needed before a period can be extracted from (18). Its outer-conformal specialization (12) identifies the central unit channel and its exact scalar-current normalization (16). A selected cyclic cochain must annihilate the entire displayed degree-three boundary, including the old main-point corrections and the two descendant terms in (12), before the central face gives a period relation. No such compatible cochain or additional null-homotopy is supplied here, and neither the Shapiro defect nor the global native cyclic comparison is removed.
