# Old pole vacuum return

Research date: 2026-10-25. The [entry](../ENTRY.md) and [next step](status.md#next-step) were read for batch 33 from \(\mathtt{ad4ed3f}\). Every old stress current, with arbitrary allowed old pole order, preserves the positive-weight coefficient module modulo \(Q^2\). Thus its vacuum return cannot help fill the nodal nonvacuum cycle through an invertible scalar action. The restriction is sharp: the actual higher pole kernel \(PV\) has a vacuum return on \(\omega\) with coefficient \(-\lambda\kappa Q^2\) times a unit. On \(K_0\omega\), the exact return ideal has the additional factor two.

The result is uniform over the actual old function algebra. It is not an inference from a bounded search. The final section gives the corresponding finite current-bar relation, with its nonvacuum and raw translation terms retained. The complete actions of the two lower pole currents are recorded separately in [the coefficient calculation](full-tate-coefficient-action.md).

## The integral old function algebra

Use the standing marked coefficient base \(S\), put \(\kappa=12n\), and retain the actual allowed state \(\lambda\omega\in I_2\). Let

\[
a_f=J_{\lambda\omega}(f),\qquad
P=-DZ,\qquad V=\binom D2Z-P,\qquad D=z\partial_z.
\tag{1}
\]

All kernels here have only the old main pole and are regular at the auxiliary mark. On an actual coefficient \(u\otimes\mathbf1\), the auxiliary action is zero.

The old affine Tate function algebra has its usual monic Weierstrass presentation. Equivalently, with the notation of [the full Tate reduction](full-tate-stress-lift-reduction.md#two-integral-functions-on-the-old-tate-curve),

\[
V^2+PV=P^3-6S_1P^2-BP+C.
\tag{2}
\]

Consequently its functions have the integral normal form

\[
\boxed{
f=\sum_{r\ge0}u_r(Q)P^r
+\sum_{r\ge0}v_r(Q)VP^r,
}
\tag{3}
\]

with coefficientwise finite pole support. At each fixed sewing coefficient only finitely many terms are used. This is the actual old affine function algebra, obtained from the Tate equation by a monic quadratic relation. No basis theorem for the current enveloping algebra is being asserted.

At \(Q=0\), put \(s=z-1\) and \(x=s^{-1}\). The old kernel algebra is

\[
S+P\,S[x],\qquad P=x(x+1),\quad V=xP.
\tag{4}
\]

The condition in (4) is precisely equality of the polynomial values at the two node branches \(x=0,-1\). In particular it permits no isolated simple-pole function with unequal branch values.

## The first sewing jet has no positive mode beyond \(L_1\)

The actual theta expansion gives

\[
\begin{aligned}
P&=P_0+QP_1+Q^2P_2+O(Q^3),\\
V&=V_0+QV_1+Q^2V_2+O(Q^3),
\end{aligned}
\]
\[
P_0=\frac z{s^2},\quad V_0=\frac z{s^3},\quad
P_1=z+z^{-1},\quad V_1=-z,
\]
\[
P_2=z+z^{-1}+2z^2+2z^{-2},\qquad
V_2=-z-3z^2+z^{-2}.
\tag{5}
\]

All of these identities are integral. For the basis terms in (3),

\[
z[P^r]_{Q^0}=\frac{z^{r+1}}{s^{2r}},
\qquad
z[VP^r]_{Q^0}=\frac{z^{r+2}}{s^{2r+3}}.
\tag{6}
\]

Their largest Laurent powers in \(s\) are at most one. For \(r\ge1\),

\[
z[P^r]_{Q^1}
=r\,\frac{z^{r+1}+z^{r-1}}{s^{2r-2}},
\tag{7}
\]

and, for \(r\ge0\),

\[
z[VP^r]_{Q^1}
=-\frac{z^{r+2}}{s^{2r}}
+r\,\frac{z^{r+2}+z^r}{s^{2r+1}}.
\tag{8}
\]

The second term in (8) is absent for \(r=0\). The largest Laurent powers in (7) and (8) are at most two. Multiplying by a base coefficient in (3) adds only a combination of the zeroth-order expressions (6) at this sewing order. Therefore

\[
\boxed{
[Q^0](zf)\text{ has only powers }s^j,\ j\le1,\qquad
[Q^1](zf)\text{ has only powers }s^j,\ j\le2
}
\tag{9}
\]

for every actual old function \(f\).

If \(zf=\sum_j b_j(f)s^j\), its main stress action is

\[
a_fu=\lambda\sum_j b_j(f)L_{j-1}u.
\tag{10}
\]

Thus nodal old stress actions use only \(L_j\) with \(j\le0\), and their first sewing jets use only \(L_j\) with \(j\le1\).

For comparison, the nodal basis \(f_j=Px^j\) gives the exact operators

\[
\boxed{
a_{f_j}
=\lambda\bigl(
L_{-j-3}+2L_{-j-2}+L_{-j-1}
\bigr),\qquad j\ge0,
}
\tag{11}
\]

while \(a_1=\lambda(L_{-1}+L_0)\). These formulas include every mode, rather than just the leading pole.

## A uniform vacuum-return obstruction

Let \(A_{>0}\) be the positive-weight part of the actual main coefficient lattice. The modes \(L_j\) with \(j\le0\) preserve it. The only possible vacuum contribution of \(L_1\) would come from weight one, but

\[
L_1A_1=0.
\tag{12}
\]

Indeed, the supplied invariant pairing gives
\(B(L_1u,\mathbf1)=B(u,L_{-1}\mathbf1)=0\), and the vacuum pairing is normalized to one.

Equations (9)–(12) prove the uniform statement

\[
\boxed{
a_f(A_{>0}[[Q]])
\subseteq
A_{>0}[[Q]]+Q^2S[[Q]]\,\mathbf1
\qquad(f\in\mathcal F_{\rm old}).
}
\tag{13}
\]

This applies to arbitrary actual positive-weight coefficient states, not only the Virasoro translation string. In particular the positive-weight module modulo \(Q^2\) is stable under every old stress current. Iterating such currents preserves that stability; a finite sequence cannot produce a vacuum return with a unit constant or first sewing coefficient.

For the two selected coefficient states, (10) gives more precise scalar factors:

\[
\operatorname{vac}(a_f\omega)
=\lambda\kappa\,b_3(f),
\tag{14}
\]
\[
\boxed{
\operatorname{vac}(a_f K_0\omega)
=2\lambda\kappa\bigl(b_3(f)+2b_4(f)\bigr),
\qquad K_0\omega=T\omega+2\omega.
}
\tag{15}
\]

The second identity uses \(L_2\omega=\kappa\mathbf1\), \(L_3T\omega=4\kappa\mathbf1\), and the other possible scalar outputs being zero. By (9), both \(b_3(f)\) and \(b_4(f)\) belong to \(Q^2S[[Q]]\).

This is an obstruction to eliminating the retained coefficient cycle by an invertible old stress vacuum return. It is not a proof that the cycle survives all pole-current diagonal relations: those relations also change the integrated kernel and can relate different positive coefficient states.

## A sharp higher pole current

Take the actual old function

\[
\boxed{f=PV.}
\tag{16}
\]

It has pole order five at the old mark. Multiplying the finite expressions in (5) gives

\[
\begin{aligned}
[Q^0](zPV)&=s^{-5}+3s^{-4}+3s^{-3}+s^{-2},\\
[Q^1](zPV)&=2s^{-3}+3s^{-2}-2-s,\\
[Q^2](zPV)&=6s^{-3}+9s^{-2}-14-15s-6s^2-s^3.
\end{aligned}
\tag{17}
\]

In particular, for \(b_j=b_j(PV)\),

\[
b_3=-Q^2+O(Q^3),\qquad b_4=O(Q^3).
\tag{18}
\]

The coefficients are integral at every order by (3) and the theta expansion. Consequently the series

\[
\boxed{
\rho_\omega=-b_3/Q^2,\qquad
\rho_K=-(b_3+2b_4)/Q^2
}
\tag{19}
\]

are well-defined elements of \(1+QS[[Q]]\). The division in (19) means deleting two already vanishing sewing coefficients; it does not invert \(Q\). Both series are units.

Equations (14)–(19) prove the exact return-ideal statements

\[
\boxed{
\bigl\langle\operatorname{vac}(a_f\omega):
f\in\mathcal F_{\rm old}\bigr\rangle
=\lambda\kappa Q^2S[[Q]],
}
\tag{20}
\]
\[
\boxed{
\bigl\langle\operatorname{vac}(a_fK_0\omega):
f\in\mathcal F_{\rm old}\bigr\rangle
=2\lambda\kappa Q^2S[[Q]].
}
\tag{21}
\]

The containments follow from (9), (14), and (15); the single kernel \(PV\) attains the claimed generators up to units. The same statements specialize to any finite sewing truncation, including the truncations where \(Q^2\) is zero.

For instance the normalized old kernel
\(f_\omega=\rho_\omega^{-1}PV\)
has vacuum return exactly \(-\lambda\kappa Q^2\) on \(\omega\). This normalization is by a geometric power-series unit. It divides neither the allowed-label factor \(\lambda\), the central factor \(\kappa\), nor the sewing parameter.

## The finite bar relation with every other state retained

The current \(a_{PV}\) on \(\omega\) has only finitely many nonzero mode outputs. Define its actual positive coefficient state by

\[
\boxed{
W_\omega=\sum_{j=-5}^{2}b_j(PV)L_{j-1}\omega.
}
\tag{22}
\]

Every state in (22) lies in \(A\); its largest possible conformal weight is eight. The exact action is

\[
\boxed{
a_{PV}\omega
=\lambda W_\omega
-\lambda\kappa Q^2\rho_\omega\,\mathbf1.
}
\tag{23}
\]

Similarly one may define \(W_K\) by keeping all positive-weight mode outputs on \(K_0\omega\), through weight nine. Then

\[
a_{PV}K_0\omega
=\lambda W_K-2\lambda\kappa Q^2\rho_K\,\mathbf1.
\tag{24}
\]

No scalar output is being substituted for the full state in either formula.

Take an actual integrated old dual label \(c\in C_2\), let \(k_g=J_{\epsilon c}(g)\), keep \(e=E_d\), and write \(\widehat u=u\otimes\mathbf1\). The dual current annihilates every such main \(A\)-coefficient and is regular on the auxiliary vacuum. The exact six-term bar calculation therefore gives

\[
\boxed{
\begin{aligned}
\lambda\kappa Q^2\rho_\omega
A_2(\mathfrak v;e,k_g)
={}&\lambda A_2(\widehat W_\omega;e,k_g)
+A_2(\widehat\omega;e,\mathscr G(a_{PV},k_g))\\
&-\beta\operatorname{Alt}_3(\widehat\omega;e,a_{PV},k_g).
\end{aligned}}
\tag{25}
\]

For a conformal integrated label \(c=(m/\kappa)\omega\), the bracket term is the explicit geometric adjoint

\[
\mathscr G(a_{PV},k_g)
=\lambda J_{\epsilon c}\bigl((D(PV))g-PV\,Dg\bigr)
+\frac{\lambda}{6}
J_{\epsilon m\mathbf1}\bigl((D^3-D)(PV)\,g\bigr).
\tag{26}
\]

The Hasse derivative in (26) is integral. The raw OPE representative additionally retains

\[
\lambda A_2(\widehat\omega;e,\mathcal N_c(PVg))
\tag{27}
\]

on the right side of (25). Its actual unary primitive and its normalization defect are the ones already specified in [the global unary construction](global-unary-stress-filler.md) and [the old source calculation](old-unary-source-period.md). Equation (27) is not erased by its zero marked action.

Using (24) in the same calculation gives the corresponding relation with \(2\lambda\kappa Q^2\rho_K\), coefficient \(W_K\), and root state \(K_0\omega\). All formulas are linear on the actual free \(C\)-labels, preserve the auxiliary vacuum, and hence remain inside the old-\(C\) sector where the second action-cone map is zero.

Equations (20)–(25) identify both the universal restriction and the first sharp available return. They do not allow division by the displayed return ideal. At the node and through first sewing order that return is absent altogether, so an unscaled filler of the retained nonvacuum cycle must use an additional diagonal relation or other actual multiplication data. The original \(C\to U\) source, scalar unary kernel, root Tor, and prescribed native cyclic kernel component remain additional data; none is removed by this coefficient calculation.
