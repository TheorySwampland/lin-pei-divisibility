# Divided triangular source relation

Author derivation, 2026-10-25, continuing from clean `f44c147`. The [entry](../ENTRY.md) was read in full. The third divided Möbius operation gives an exact coupled relation for the complete three-output stress system. It acts on the first compensator as well as on the negative generator. An explicit syzygy with all inputs in the actual dual lattice \(U\) has all three outputs equal to zero, although its residual compensator input is not ordinarily invariant in the actual quotient. Thus actuality of the complete outputs does not justify applying the single-input obstruction map to that residual input.

The inputs are the [full character criterion](full-nodal-character-lift.md), the [actual divided Möbius operator](divided-mobius-source.md), and the [simultaneous stress presentation](simultaneous-virasoro-relation.md). This note does not construct a nonzero-source actual triple or prove source cancellation for every triple.

## The complete triangular presentation

Work on the standing conformal-line branch above three, with \(3\nmid n\), \(c=24n\), and

\[
\overline{\mathcal K}=S\mathbf1\oplus\mathcal K
=\pi(A+C),\qquad
\mathcal M=\mathcal W/\overline{\mathcal K}.
\tag{1}
\]

All rational state inputs have finite conformal support. Retain

\[
H=T+L_0,\quad J_0=L_1,\quad P_2=\mathsf P_2,
\quad A_0=\mathsf A,\quad B_0=\mathsf B
\]

in the notation of the simultaneous presentation. For independent rational inputs \(a_i,b_i,t_i\), \(0\le i\le2\), put

\[
\begin{aligned}
v={}&A_0a_0+B_0b_0+Ht_0,\\
w={}&A_0a_1+B_0b_1+Ht_1+J_0a_0,\\
k={}&\bigl(A_0a_2+B_0b_2+Ht_2
+J_0(a_1+a_0)+P_2(2a_0+b_0)\bigr)_+.
\end{aligned}
\tag{2}
\]

The accepted polynomial identities imply

\[
Pv=0,\qquad Pw+Dv=0,\qquad Pk+Dw+Gv=0.
\tag{3}
\]

Conversely, every finite positive rational solution of (3) has a presentation (2). The rational nodal quotient says that \(\ker\overline P=F\mathbf1+A_0\mathcal W+B_0\mathcal W+H\mathcal W\); choose preimages successively, removing the vacuum and using the coefficient identities for \(D\) and \(G\). This converse is over \(F\), with no assertion that the chosen preimages are actual.

The source is

\[
\boxed{\mathcal E(v)=-\operatorname{pr}_0P_2(2a_0+b_0).}
\tag{4}
\]

In particular, if \(v\in\mathcal K\), the removed vacuum component of the raw third output belongs to \(S\mathbf1\), by the accepted bound \(\mathcal E(\mathcal K)\subseteq S\). Thus actuality of all three positive outputs is equivalent to actuality of all three full outputs in \(\overline{\mathcal K}\). This retains the vacuum line rather than silently quotienting a possibly fractional scalar.

## The normalized coordinate

Let \(\mathscr C=U(u+u^2/2)\), an actual automorphism of the full row (1), and put

\[
E=L_1,\qquad d_r=\frac{E^r}{r!},\qquad
A=\mathscr CA_0\mathscr C^{-1},\quad
B=\mathscr CB_0\mathscr C^{-1},
\]
\[
J=\mathscr CJ_0\mathscr C^{-1},\qquad
H'=\mathscr CH\mathscr C^{-1},\qquad
\mathscr CP_2\mathscr C^{-1}=4E.
\tag{5}
\]

Every \(d_r\) acts on \(\mathcal M\). In this section rename the conjugated input classes as \(a_i,b_i,t_i\), set \(x_i=(a_i,b_i,t_i)\), and write

\[
N=(A,B,H'),\qquad q=2a_0+b_0.
\]

The three actuality equations become exactly

\[
\boxed{
Nx_0=0,\qquad
Nx_1+Ja_0=0,\qquad
Nx_2+J(a_1+a_0)+4Eq=0
}\quad\text{in }\mathcal M.
\tag{6}
\]

Already the last equation shows why \(q\) cannot be treated separately. If

\[
R=Nx_2+J(a_1+a_0),
\]

then the exact divided consequence is

\[
\boxed{3d_3q=-\frac14d_2R.}
\tag{7}
\]

This follows from \(d_2E=3d_3\). Unless \(R=0\) in \(\mathcal M\), equation (6) does not give \(Eq=0\); the class \(d_3q\) is then not covered by the map \(\beta_3:\ker E\to\mathcal M[3]\). Equation (7) keeps the independent higher-column contribution and does not assume a uniform torsion exponent.

## The third divided convolution

For \(X=A,B,J,H'\), define its actual divided conjugates by

\[
e^{tE}Xe^{-tE}=\sum_{r\ge0}t^rX_r,
\qquad N_r=(A_r,B_r,H'_r).
\tag{8}
\]

Every coefficient preserves \(\overline{\mathcal K}\): it is a finite coefficient of a composition of supplied integral coordinate operations and the original lattice-preserving operator. The exact product formula is

\[
d_3X=X d_3+X_1d_2+X_2d_1+X_3.
\tag{9}
\]

Apply it to each complete output in (6). With \(x^{[s]}=d_sx\), the result is

\[
\boxed{
\begin{aligned}
0={}&\sum_{r=0}^3N_r x_0^{[3-r]},\\
0={}&\sum_{r=0}^3N_r x_1^{[3-r]}
+\sum_{r=0}^3J_r a_0^{[3-r]},\\
0={}&\sum_{r=0}^3N_r x_2^{[3-r]}
+\sum_{r=0}^3J_r(a_1+a_0)^{[3-r]}
+4E q^{[3]}.
\end{aligned}}
\tag{10}
\]

All equations are in the actual quotient \(\mathcal M\). In particular the \(J_1d_2\), \(J_2d_1\), and \(J_3\) terms belong to the transformed compensator; they cannot be omitted when the negative-generator terms are retained.

The two relevant fields are explicit. Write \(s=\sqrt{1+2y}\), and use \(L_f=\sum_m f_mL_m\) when \(f(y)=\sum_m f_my^{m+1}\). Then

\[
J=L_{s(s-1)^2},\qquad H'=T+2L_0,
\]
\[
\boxed{H'_1=2L_0+2L_1,\qquad H'_2=L_1,\qquad H'_3=0.}
\tag{11}
\]

The first three positive divided fields of \(J\) are

\[
\begin{aligned}
j_1&=\frac{(s-1)^5(s+1)}{4s},\\
j_2&=-\frac{(s-1)^6(s+1)^2(s^2+4s+1)}{32s^3},\\
j_3&=\frac{(s-1)^7(s+1)^7}{128s^5}
=\frac{y^7}{(1+2y)^{5/2}}.
\end{aligned}
\tag{12}
\]

Thus \(J_3\) begins with \(L_6\) with unit coefficient. For a direct derivation put

\[
A_t=1+(t+1)y,\qquad Q_t=(1+ty)(1+(t+2)y)=A_t^2-y^2.
\]

The Möbius field transform gives \(h_t=Q_t\) and

\[
j_t=2A_t\sqrt{Q_t}-2Q_t.
\tag{13}
\]

Coefficient extraction gives (11)–(12). There is no omitted Schwarzian scalar: the original fields \(u^2\) and \(1+u\) are regular, so their residues against \(\operatorname{Sch}(u+u^2/2)=-3/[2(1+u)^2]\) vanish; the subsequent conjugation is Möbius. All series have coefficients in \(\mathbb Z[1/2]\) and act locally finitely.

## The residual divided relation

Let \(F=B-A/2\). The first equation of (10) is equivalently

\[
\begin{aligned}
0={}&B d_3q-2F d_3a_0+H'd_3t_0\\
&+B_1d_2q+B_2d_1q+B_3q\\
&-2F_1d_2a_0-2F_2d_1a_0-2F_3a_0\\
&+H'_1d_2t_0+H'_2d_1t_0.
\end{aligned}
\tag{14}
\]

The previously computed nonzero Frobenius field is precisely the reduction of \(F_3\), with leading Laurent term \(2y^{-1}\). It therefore occurs together with the other terms of (14), and with both later equations in (10).

If the additional hypotheses \(Eq=Ea_0=Et_0=0\) happen to hold, then their first two divided derivatives vanish and (14) specializes to

\[
B\beta_3(q)-2F\beta_3(a_0)+H'\beta_3(t_0)
+B_3q-2F_3a_0=0.
\tag{15}
\]

Even this specialization is coupled. Separate actuality of a negative-generator image is an additional hypothesis; the first equation of (6) only makes its complete sum zero.

## The residual input is representation dependent

Work temporarily in the original coordinate. The nodal function identity \(\delta^2x=6x^2+x\) and the vanishing global central cocycle give

\[
\boxed{6B_0=[H,[H,A_0]]-A_0.}
\tag{16}
\]

There is a full three-output version of this syzygy. Write

\[
K_1=J_0,\qquad K_2=J_0+2P_2.
\]

The exact first two sewing coefficients of the same global function identity give

\[
[H,[H,K_1]]-K_1=2H,
\qquad
[H,[H,K_2]]-K_2=6P_2+18H.
\tag{16a}
\]

For an arbitrary finite rational state \(z\), change the preimages in (2) by

\[
\begin{aligned}
\Delta a_0&=-\frac{H^2-1}{6}z,
&\Delta b_0&=z,
&\Delta t_0&=-\frac{HA_0-2A_0H}{6}z,\\
\Delta t_1&=-\frac{HK_1-2K_1H-2}{6}z,
&&\Delta t_2=-\frac{HK_2-2K_2H-18}{6}z,
\end{aligned}
\tag{16b}
\]

and set every other change to zero. Expansion of the commutators in (16) and (16a) proves

\[
\boxed{\Delta v=\Delta w=\Delta k_{\rm raw}=0.}
\tag{16c}
\]

Thus this is a change of rational presentation of the same actual triple; the complete outputs do not change at all. Its effect on the residual input is

\[
\boxed{q_0\longmapsto q_0+\frac{4-H^2}{3}z.}
\tag{16d}
\]

The source is unchanged exactly over \(F\). Indeed (16a) and the corresponding identity for \(K_1\) imply

\[
[H,[H,P_2]]=4P_2+8H.
\]

Applying \(\operatorname{pr}_0\), and using \(\operatorname{pr}_0H=0\), gives

\[
\boxed{\operatorname{pr}_0P_2(4-H^2)=0.}
\tag{16e}
\]

The divided source therefore factors through this specified residual-input ambiguity. Ordinary invariance of the chosen input does not, as the following finite example shows. No actual choice of a preferred presentation is asserted.

## A zero-output presentation with a noninvariant input

Apply (16b) to the zero presentation with \(z=\omega\). The resulting inputs may be written as

\[
a_0=-\frac{H^2-1}{6}\omega,
\qquad b_0=\omega,
\qquad t_0=-\frac{HA_0-2A_0H}{6}\omega,
\]
\[
a_1=a_2=b_1=b_2=0,
\qquad t_1=\frac53\omega,
\qquad t_2=15\omega.
\tag{17}
\]

The general formula for \(t_2\) also contains \((8\kappa/3)\mathbf1\), which may be removed because \(H\mathbf1=0\). These are finite rational inputs. Equation (16) gives \(v=0\) in (2). The needed exact operator values are

\[
H^2\omega=T^2\omega+5T\omega+4\omega,
\qquad J_0a_0=-\frac53H\omega,
\qquad P_2a_0=-\frac{20}{3}H\omega.
\tag{18}
\]

In fact every input in (17) belongs to the actual dual lattice \(U\). Recall \(I=A\cap3U\), \(\omega\in I\), and stability of \(I\) under ordinary Virasoro operators. Thus

\[
3a_0=-\frac{H^2-1}{2}\omega\in I,
\qquad
3t_0=-\frac{HA_0-2A_0H}{2}\omega\in I,
\qquad
3t_1=5\omega\in I.
\tag{18a}
\]

Since \(\frac13I\subseteq U\), these three inputs lie in \(U\); also \(b_0=\omega\) and \(t_2=15\omega\) belong to \(A\subseteq U\), and all remaining inputs are zero. This is an actual-input syzygy, with no assertion that its individual inputs belong to the relation lattice \(\overline{\mathcal K}\).

By (18), the second and third outputs are also exactly zero:

\[
w=-\frac53H\omega+H\left(\frac53\omega\right)=0,
\qquad
k=\left(-15H\omega+H(15\omega)\right)_+=0.
\tag{19}
\]

For a finite check of the last equality, the needed modes are

\[
P_2\omega=0,\qquad
P_2T\omega=16\omega+4\kappa\mathbf1,
\qquad
P_2T^2\omega=40T\omega-20\kappa\mathbf1.
\tag{20}
\]

The vacuum terms cancel in (18); no scalar is dropped.

Nevertheless the residual input has

\[
q_0=2a_0+b_0=-\frac{T^2\omega+5T\omega}{3},
\qquad
\boxed{P_2q_0=-\frac{40}{3}H\omega\notin\overline{\mathcal K}.}
\tag{21}
\]

Here \(q_0\in U\) by (18a). Its output has grade-two coefficient \(-80\omega/3\), whereas \(\overline{\mathcal K}[2]=S\omega\). Since \(\mathscr C\) is an actual automorphism, (21) says that the normalized class \(q=[\mathscr Cq_0]\) obeys \(Eq\ne0\). Thus the single-input map \(\beta_3(q)\) is not defined even for this actual-input presentation of the zero actual triple.

The example has zero source. The zero presentation has residual input zero, while (17) presents the same literal zero outputs with a residual input outside \(\ker E\). Consequently ordinary invariance, and therefore the applicability of \(\beta_3\) to the chosen residual input, is not an invariant of the actual output triple. This proves a limitation of the proposed reduction, rather than a failure of the desired source theorem: all three outputs being actual does not separately remove the mixed tail in (7). The valid third-divided information is the complete system (10), with (14) and its compensator terms retained. A source-cancellation argument still needs an actual relation controlling that coupled system or a different invariant of the actual triple.
