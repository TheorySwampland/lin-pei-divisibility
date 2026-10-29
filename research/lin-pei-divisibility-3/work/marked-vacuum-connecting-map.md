# The marked fractional-vacuum connecting map

Fifteenth-batch author derivation, 2026-10-28; awaiting independent review. This bounded record constructs an explicit right two-point current cycle and its original fractional-vacuum lift, and computes the restriction of the actual genus-two overlap current to that current. The full left physical pushout of the divided Cartan chain has not been identified with this lift. The record is closed at Owner's quota threshold, with that comparison unresolved. No scalar smoothing evaluator is assumed.

The [entry](../ENTRY.md) was reread in full. Inputs are the [original marked stress cell and its two trace normalizations](marked-smoothing-current-map.md), the [full normal bar packet](normal-bar-return.md), the actual [Cartan homotopy](smoothing-cartan-homotopy.md), and the [canonical marked horizontal packet](normal-horizontal-current-comparison.md#the-canonical-horizontal-column-with-every-mark-retained). They are not re-audited. The complementary explicit right-current calculation is [fractional-vacuum-current-lift.md](fractional-vacuum-current-lift.md).

## The actual right current

Work over
\[
\mathcal A=k[\alpha,z]/(\alpha^3,z^3),\qquad
\varepsilon=z^2,\qquad\operatorname{char}k=3.
\]
Use the original right normalization
\[
v^2=X(1+\alpha X-X^2),\qquad
q=1-\alpha-\alpha^2,\quad
r=-1-\alpha+\alpha^2,\quad
d=1-\alpha+\alpha^2,
\quad qr=-1.
\tag{1}
\]
Its node is \(O=(0,0)\), and the fourth mark is \(P_+=(q,0)\). Define the actual meromorphic vector field
\[
\boxed{
W=\frac{X-r}{v}D_X,
\qquad
D_X=2v\partial_X+(1-\alpha X)\partial_v.
}
\tag{2}
\]
The zero at \(X=r\) removes the third branch-point pole. Thus (2) is a genuine outgoing stress current on the two-point curve. It is defined independently of the nilpotent sewing parameter; it is not obtained by dividing a genus-two current by \(z^2\).

In the plus-residue convention, write this current as \(J_W\). Its vacuum creation row is
\[
\rho(J_W)v_R=-r\omega_O-\frac{d^2}{q}\omega_+.
\tag{3}
\]
All positive regular coefficients remain available when it acts on a nonvacuum coefficient. In particular, those coefficients must be included in a Ward derivative or a square of (3).

## A concrete fractional-vacuum cycle

For the original two-point primal and bounded-dual coefficient modules retain
\[
0\longrightarrow E_R=L_R/M_R
\longrightarrow F_R=(3^{-1}M_R)/M_R
\longrightarrow Q_R=(3^{-1}M_R)/L_R
\longrightarrow0.
\tag{4}
\]
Put \(q_R=[v_R/3]\in F_R\), and let \(\bar q_R\) denote its image in \(Q_R\). The stress current acts trivially on this quotient coefficient: every conformal output divided by three is in the actual bounded module. Hence
\[
[J_W]\bar q_R
\tag{5}
\]
is an actual degree-one cycle in the original \(Q_R\)-current source. With the accepted bar sign \(d([x]m)=-xm\), its literal \(F_R\) lift has endpoint
\[
\boxed{
d([J_W]q_R)
=r\eta_{\omega,O}+\frac{d^2}{q}\eta_{\omega,+}.
}
\tag{6}
\]
This is a two-endpoint stress packet. The right node has not been replaced by the fourth mark. Equation (6) is a concrete coefficient connecting chain, rather than an abstract use of the long exact sequence.

The companion gives the full squared and differentiated lifts, retaining their \(A\), cross, lower-stress, vacuum and frame terms, together with the original Tor representative. The complete connecting packet has zero original relative trace: its fractional lift is an actual outgoing current row. This is a trace statement for the entire two-point packet, not for an isolated \(\eta_A\) component. The still-needed four-mark placement must identify the whole packet, including those endpoints, before this zero can be used.

## Restriction of the genuine overlap current

The actual genus-two vertical field is
\[
V=\frac{s^2x-r}{y}D_F,
\qquad s^2=\varepsilon(1-\alpha^2),\qquad X=s^2x.
\]
Its right-chart restriction is exactly
\[
V|_R=s^2W
\tag{7}
\]
through the retained normal order. This follows on both coordinates: \(V(X)=s^2(r-X)\), and \(V(v)=s^2(X-r)(1-\alpha X)/v\).

The inherited Ward-minus overlap current is \(j=-\lambda J_V\), with \(\lambda=d/r(\alpha+\varepsilon)\). Therefore its right restriction is the actual coefficient-current identity
\[
\boxed{
j|_R=\kappa J_W,
\qquad\kappa=\varepsilon(1+\alpha).
}
\tag{8}
\]
No normal parameter is inverted. In particular, its two node/mark coefficients are \(\varepsilon(1-\alpha)\) and \(-\varepsilon(1-\alpha^2)\), matching the original opposite-node calculation.

The actual right restriction of the family Ward lift has
\[
H_R(\alpha)=1,\qquad H_R(X)=(1+\alpha^2)X.
\tag{9}
\]
Since \(W(X)=r-X\) and \(r'=(1+\alpha^2)r\) on this finite base, the vector-field commutator satisfies
\[
[H_R,W]=0.
\tag{10}
\]
Indeed its action on \(X\) is zero, and the curve equation determines its action on \(v\) on the punctured chart. The actual Virasoro/current lift must still retain its coordinate and scalar contacts; (10) is not a declaration that the marked state connection is zero.

## The pending marked Cartan comparison

The original divided Cartan representative is
\[
\frac{r_1}{3}
=-[j]q_0+(\alpha+\varepsilon)[j']q_0
+2(\alpha+\varepsilon)[j]\eta_{Dv}
+(\alpha+\varepsilon)[j]\eta_{jv}.
\tag{11}
\]
Here \(q_0=[v/3]\), and the last two terms belong to the intrinsic divided-state coefficient source. The coefficient-slot homotopies of the absolute bar remain part of this formula. Its image in the fractional-vacuum quotient keeps the first two terms; its original lift keeps all four.

Equations (8)–(10) determine an explicit right-current candidate for that quotient image and its lift. They do not yet identify it with the complete original left physical pushout of (11). That identification must carry the left node action, the coefficient derivative, both frame terms, the original CM multiplier, and every coefficient-slot correction. The actual left divided-return input \(Te\) is still at the left normalization node; the known right-node transport does not place it there.

There is a concrete normal quotient chain already available. Put \(t=\alpha+\varepsilon\) and \(\kappa'=\partial_\alpha\kappa=\varepsilon\). For the current labels supplied by (8)–(10), consider
\[
c_Q=-[\kappa J_W]\bar q_R+t[\kappa'J_W]\bar q_R.
\tag{12}
\]
It is an actual cycle because the stress outputs are zero in \(Q_R\). The absolute-bar coefficient identity gives
\[
\boxed{
c_Q=-\varepsilon[J_W]\bar q_R+dB_Q,
\qquad
B_Q=[\kappa|J_W]\bar q_R-t[\kappa'|J_W]\bar q_R.
}
\tag{13}
\]
Indeed \(-\kappa+t\kappa'=-\varepsilon\). This equality retains the coefficient-slot homotopy, rather than multiplying scalar factors across bar slots silently.

Its literal lift to \(F_R\) retains an additional intrinsic coefficient term:
\[
\boxed{
c_F=-\varepsilon[J_W]q_R
\bigl(-[\kappa]+t[\kappa']\bigr)J_Wq_R+dB_F.
}
\tag{14}
\]
Here \(B_F\) is the same displayed degree-two word with \(q_R\) in place of \(\bar q_R\), and \(J_Wq_R\in E_R\). The scalar-bar term in (14) is part of the original lift. The simpler representative in (13) has the explicit coefficient connecting endpoint
\[
\boxed{
d\bigl(-\varepsilon[J_W]q_R\bigr)
=-\varepsilon\left(r\eta_{\omega,O}
+\frac{d^2}{q}\eta_{\omega,+}\right).
}
\tag{15}
\]
Thus the linear right-current image first connects to a two-endpoint stress packet. It does not by itself connect to the isolated normal \(\eta_A\). The two intrinsic terms in (11), the current/frame lift of its Ward derivative, and the full left physical cap still have to be compared with (14).

The coordinated boundary placement also now distinguishes the two elliptic components: translation on the **left** fixed elliptic curve exchanges its old node with the existing left mark \(P_0\), and sends the corresponding marked \(-Te\) to the old left-node \(Te\). This is a genuine boundary marked-current channel. Its extension through the normal family still requires the original coend/current comparison and the mandatory opposite order-one row; it is not a smoothing equivalence.

The [completed divided-current substitution](marked-divided-current-substitution.md#a-legitimate-lowering-of-the-node-label) supplies a second actual source interface: a current primitive lowers the old \(Te\) node label to \(e\), retaining the complete opposite current return. Its [original two-leg coefficient map](marked-divided-current-substitution.md#the-actual-two-leg-coefficient-map) uses \(\Omega_2\) and \(L_2/12\) with the factor \(s^2\) retained. At the original critical specialization the opposite covector is exactly \(De\); for a general mark its complementary components remain. This does not erase the differently weighted \(A/3\) endpoint or identify the full Cartan lift (11) with (14).

The original scalar target remains \([R\hookrightarrow3^{-1}R]\), whose integral chain map kills pure bar-degree-one words and retains the coefficient-degree numerator. Neither ordinary augmentation nor an unweighted grade-four propagator supplies the missing full comparison. The actual CM covector retains its factor \(-\beta f_L/2\); it has not been replaced by the mode-selected \(L_2/3\) map. The universal divisibility goal remains unresolved.
