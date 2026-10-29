# The right fractional-vacuum current lift

Fifteenth-batch author derivation, 2026-10-28; awaiting independent review. This note constructs a named right-normalization current cycle on the original fractional vacuum and computes its actual coefficient connecting image. The current has both the normalization node and the fourth mark as endpoints. Its square and Ward transport retain the full divided descendant packet, rather than an isolated \(\eta_A\).

The entry was read fully. The complete left scalar pushout and the full four-mark cube packet are owned by the parent construction. No unweighted grade-four cap is inserted at normal order two, and no right-node state is treated as a placement of the old left-node divided input.

## Original fractional coefficient

At the right normalization component, retain the original primal multipoint module \(M_R\) and its single-\(L_e\) hull \(L_R\). Put

\[
E_R=L_R/M_R,\qquad
F_R=(3^{-1}M_R)/M_R,\qquad
Q_R=(3^{-1}M_R)/L_R.
\]

The fractional vacuum is the supplied coefficient

\[
q_0=[v_R/3]\in F_R,
\qquad \bar q_0\in Q_R.
\]

Every original Virasoro mode has image in the conformal insertion ideal. Consequently it acts as zero on \(Q_R\), while its action on \(q_0\) in \(F_R\) retains the original divided state. The full original current envelope and a free resolution are used throughout.

## An actual two-endpoint right current

For the integral action lift, work first over the actual smooth right family over \(R[[t]]\), with the indicated units inverted. Its finite characteristic-three restriction is taken only afterwards. Use the original right component

\[
E_t:\quad v^2=X(1+tX-X^2),
\qquad q^2-tq-1=0,\quad q\equiv1,\quad r=t-q,\quad qr=-1.
\]

Its retained node is \(O=(0,0)\), and its fourth mark is \(P_+=(q,0)\). Let

\[
D_X=2v\partial_X+F'(X)\partial_v,
\qquad F(X)=X+tX^2-X^3,
\qquad
W=\frac{X-r}{v}D_X.
\]

This is a genuine vertical vector field on the original normalization family. The numerator cancels its apparent pole at the unmarked branch \(X=r\), and the field is regular at the unmarked point at infinity. Its only poles are the two retained endpoints. Modulo three, \(F'(X)=1-tX\). The current is defined on this normalization directly; no nilpotent normal parameter has been inverted to obtain it.

Let \(J\) be its original outgoing stress current in the plus-residue convention. The bar differential is \(d([J]m)=-Jm\). Thus \([J]\bar q_0\) is an actual current cycle in \(C_1(Q_R)\), with the specified lift \([J]q_0\) in \(C_1(F_R)\). The next calculation retains its full boundary and scalar contacts.

## The original local action lift

Write

\[
D_q=F'(q)=-2-tq=-q(q-r),\qquad H_q=t-3q.
\]

At either branch mark the coordinate is the original \(v\). Put

\[
W(v)=a_i v^{-1}+b_i v+c_i v^3+O(v^5),\qquad i=O,+.
\]

The exact coefficients of the chosen integral current are

\[
\boxed{
a_O=-r,\qquad b_O=1-2rt,\qquad
c_O=t+2rt^2+3r,
}
\tag{1}
\]

and

\[
\begin{aligned}
a_+&=-D_q^2/q,\\
f_1&=D_q+2(q-r)H_q,\\
f_2&=2t-9q+3r,\\
b_+&=f_1/D_q,\\
c_+&=-f_1H_q/D_q^3+f_2/D_q^2.
\end{aligned}
\tag{2}
\]

These follow from the actual expansions

\[
X=v^2-tv^4+O(v^6)\quad\text{at }O,
\qquad
X=q+v^2/D_q-H_qv^4/D_q^3+O(v^6)
\quad\text{at }P_+.
\]

All denominators in (1)–(2) are units. Thus these formulas specify an original mode/action lift before residue-field or current reduction. Modulo three, with \(d=1-tq\) and \(\Delta=1+t^2\), they become

\[
\begin{aligned}
a_O&=-r,& b_O&=1+rt,&c_O&=-t(2+rt),\\
a_+&=-d^2/q,&b_+&=\Delta/d,&c_+&=-t(\Delta+d)/d^3.
\end{aligned}
\tag{3}
\]

The original full action on the two selected divided stresses uses

\[
L_{-2}(\omega/3)=A/3,\qquad
L_0(\omega/3)=2\omega/3,\qquad
L_2(\omega/3)=4n\mathbf1.
\]

Let \(m_O=\eta_{\omega,O}\), \(m_+=\eta_{\omega,+}\), and let \(m_{O+}=[\omega_O\omega_+/3]\), divided only once. In the original relative module,

\[
\boxed{
\begin{aligned}
Jm_O&=a_O\eta_{A,O}+a_+m_{O+}+2b_Om_O,\\
Jm_+&=a_+\eta_{A,+}+a_Om_{O+}+2b_+m_+.
\end{aligned}}
\tag{4}
\]

The intrinsic \(L_R\) lifts have the additional original vacuum contacts \(4nc_Ov_R\) and \(4nc_+v_R\), respectively. They are primal terms in the full coefficient resolution; they are not assigned zero before the relative projection. Every higher positive mode annihilates the indicated stress input, and the odd terms are absent in these branch coordinates.

## A named quotient cycle and its connecting image

The actual quotient cycle and its specified lift are

\[
c_1=[J]\bar q_0\in C_1(Q_R),
\qquad
\widetilde c_1=[J]q_0\in C_1(F_R).
\]

Its differential lies in the original \(E_R\)-source and is exactly

\[
\boxed{
d\widetilde c_1=e_1
=r\,m_O+u\,m_+,
\qquad u=D_q^2/q.
}
\tag{5}
\]

Thus the coefficient connecting map sends \([c_1]\) to \([e_1]\), with the displayed positive signs. Since \(qr=-1\),

\[
\boxed{e_1=r(m_O-D_q^2m_+).}
\tag{6}
\]

This is a concrete two-endpoint stress packet. It agrees with the weight-two part of the actual node-to-fourth-mark coordinate transport. The fourth-mark term cannot be dropped to obtain a node-only class.

Use a free resolution over the original current envelope for this connecting map. The lift in (5) is an actual degree-one generator with its actual insertion coefficient. The same named low-degree formulas occur in the absolute bar after the required coefficient-bar corrections; no flatness or PBW comparison is inserted.

## The full squared packet

The quotient word \(-[J^2]\bar q_0\) is also a cycle. Its specified lift \(-[J^2]q_0\) has differential

\[
\boxed{
\begin{aligned}
e_2=J^2q_0={}&a_O^2\eta_{A,O}+a_+^2\eta_{A,+}
+2a_Oa_+m_{O+}\\
&+2a_Ob_Om_O+2a_+b_+m_+.
\end{aligned}}
\tag{7}
\]

The complete original lift to \(L_R\) additionally contains

\[
\boxed{4n(a_Oc_O+a_+c_+)v_R.}
\tag{8}
\]

Equations (1)–(2), (7), and (8) are a fully specified original descendant/cross/stress/vacuum packet. No individual \(A\) coefficient has been selected in place of the whole packet.

Its higher bar compatibility is explicit:

\[
d([J|J]q_0)=-[J^2]q_0+[J]\eta_{Jv_R}.
\tag{9}
\]

In \(Q_R\), the second term is zero, so the quotient cycle \(-[J^2]\bar q_0\) is already a boundary. Lifting that boundary retains \([J]\eta_{Jv_R}\). Accordingly the full packet in (7) has the actual \(E_R\)-current primitive

\[
\boxed{d(-[J]\eta_{Jv_R})=e_2.}
\tag{10}
\]

This proves zero original relative trace for the complete packet. It proves neither that \(\eta_{A,O}\) nor that \(\eta_{A,+}\) has zero trace. The cross insertion and both lower stress terms in (7), and the primal vacuum (8) before projection, are essential.

## The actual normal coefficient and its slot

The supplied geometric restriction of the inherited Ward-minus overlap current is

\[
j|_R=\kappa J,\qquad
\kappa=z^2(1+\alpha)
\]

on the finite characteristic-three base. This follows from \(V|_R=s^2W\) and the original sign conversion; it is not obtained by dividing a family current by \(s^2\).

Consequently the named right quotient cycle \([\kappa J]\bar q_0\) has an actual lift with boundary

\[
\boxed{d([\kappa J]q_0)=\kappa e_1.}
\tag{11}
\]

In the absolute bar, its comparison with a leftmost scalar factor is

\[
\boxed{
[\kappa J]q_0
=\kappa[J]q_0+[\kappa]Jq_0
-d([\kappa|J]q_0).
}
\tag{12}
\]

The middle term is a genuine coefficient-bar chain with an \(E_R\) insertion. It remains when the quotient cycle is lifted. In the quotient it disappears because \(J\bar q_0=0\).

The square of this actual normal current has coefficient \(\kappa^2=0\) in the state module. Thus two copies of the normal current do not produce a right \(A\) packet at order \(z^2\). Multiplying the separate boundary-current packet (7) by one normal factor is a valid boundary calculation, but is not a supplied map from the actual four-mark cube. No unweighted \(\Omega_4\) channel is used here.

## Ward transport of the lifted cycle

The actual family lift on the right has \(H_R X=(1+\alpha^2)X\), and the named vertical field has \(WX=r-X\). The supplied identity \(r'=(1+\alpha^2)r\) gives

\[
[H_R,W]=0.
\tag{13}
\]

Retain its full original current/frame scalar contact in the Ward operator. Let \(D\) be that actual right Ward action and put

\[
r_H=D_Fq_0.
\tag{14}
\]

This is the original fractional-vacuum derivative, including all marked creation and primal scalar terms. Its Virasoro part lies in \(E_R\); any integral Hodge-phase lift is retained before taking that relative projection. On \(Q_R\) the relative part is zero. With the actual current-label comparison (13), the differentiated lift is

\[
\boxed{
D([\kappa J]q_0)
=[\kappa'J]q_0+[\kappa J]r_H
\quad\text{with the original frame-contact chain retained}.
}
\tag{15}
\]

Here \(\kappa'=z^2\). Its full differential is

\[
\boxed{
D(\kappa e_1)=\kappa'e_1-\kappa J r_H,
}
\tag{16}
\]

with the same original frame-contact contribution if expressed in a different fixed state frame. The second term is the actual current endpoint of the degree-one \(E_R\)-chain in (15). It is where the marked descendant and its lower/vacuum terms occur. It cannot be discarded in order to identify the connecting image with a single normal \(\eta_A\).

Equations (15)–(16) are formulas for the actual family lift, not for an independently chosen external right elliptic derivative. Substituting an external formula \(D\eta_\omega=-\eta_A\) without transporting both node frames and the other right mark would change \(r_H\). The parent construction retains that complete canonical packet; this note does not recompute it.

## Original scalar and Tor observation

The right primal evaluator extends to the fractional coefficient by its original value

\[
\epsilon_F([m/3])=[\epsilon_R(m)/3].
\]

It is an actual outgoing-current evaluator on \(F_R\), and restricts to the original relative evaluator on \(E_R\). Thus the complete connecting image (5) has zero relative scalar, as does the complete packet (7). This follows from the explicit lifted current rows, not from deleting their separate marked terms. The scalar target remains the original resolution \(\mathsf J_3=[R\hookrightarrow3^{-1}R]\).

Let \(\jmath_{\rm Tor}:C(E_R)[1]\to\operatorname{Cone}(C(M_R)\to C(L_R))/3\) be the accepted original coefficient edge. The packet (5) retains the concrete Tor representative

\[
\jmath_{\rm Tor}(e_1)
=(0,\,r\omega_O+u\omega_+\bmod3M_R),
\tag{17}
\]

and the original Bockstein sends it back to \(e_1\) with positive sign. The primitive (10) also gives the actual degree-two relation

\[
d\bigl(-\jmath_{\rm Tor}(-[J]\eta_{Jv_R})\bigr)
=\jmath_{\rm Tor}(e_2).
\tag{18}
\]

No coefficient Tor is removed by ordinary reduction. The vacuum contact (8) and the scalar-bar term (12) remain in their original coefficient degrees before any relative projection or numerator map.

## Interface with the named Cartan domain cycle

The complementary [fractional-vacuum bar map](fractional-vacuum-bar-map.md) identifies the actual four-mark horizontal domain with a unit multiple of a named linear current cycle \([p]\bar q_0\), retaining its scalar-bar correction and the full cube lift \([j]\eta_{j^2v}\). The four-mark fractional vacuum is not identified here with the right fractional vacuum used in (5).

If the parent's original left pushout and current map carry that named cycle to (11), equations (5), (12), and (17) give its concrete connecting image and original Tor lift. If its marked derivative reaches (15), equation (16) retains the required current endpoint. Neither identification follows merely from the existence of the coefficient sequence.

The achieved result is the actual right current, its integral mode/action lift (1)–(4), the explicit fractional-vacuum connecting cycle (5), and the full squared/current primitive packet (7)–(10). These supply a trace-zero complete connecting return with all endpoints retained. No map from the full original cube/domain chain to this right cycle, and no equality of its connecting image with the isolated canonical normal \(\eta_A\) packet, is proved here.
