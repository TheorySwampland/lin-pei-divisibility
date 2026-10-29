# A fixed-label cubic cap-return certificate

The complete original circle-to-sphere cycle has an exact finite normalization in which every lower creator is canceled against the matching endpoint of its original two-current return. The upper creators then sum to zero by the literal circle-cycle relation. This cancellation is before the symmetric cap or conformal projection, so it retains the full primary state as well as the conformal coefficient.

The remaining cycle is an explicit finite list of vacuum-right nonnegative-mode currents. A signed cubic homotopy compares its full cube with the cube of the original complete cycle, including every unequal-grade tensor and every original dual. Coefficient multiplication acts on this homotopy through its actual commutator with the differential; the fixed \(\alpha^3\), \(1/27\), physical vacuum, Hasse, node and Tor terms are not deleted.

The [entry](../ENTRY.md) was read in full. This is an author derivation awaiting review. The actual transported cycle and reflection defect are those in [complete-reflected-period-map.md](complete-reflected-period-map.md#the-actual-transported-witness-period). The endpoint homotopies used below are the full diagonal-pole residue identities of [holomorphic-cycle-period.md](holomorphic-cycle-period.md#moving-the-endpoint-state-to-the-vacuum), not an ordinary CE replacement of the chiral source.

## The complete fixed cycle

Keep the exact same-clearing-factor circle cycle
\[
z=\sum_\lambda c_\lambda[u_\lambda,v_\lambda]
=\frac{\Theta_1H_\alpha-H_\alpha}{2},
\qquad d_\circ z=0.
\tag{1}
\]
Every opposite state is expanded in its original finite homogeneous Hasse components. The coefficients and labels in (1) are fixed, and \(\alpha\) is not rescaled.

For a retained upper grade \(m\), original lower grade \(r=m-s\), and original dual frames \(e_i,\varphi_i\) of \(P_m\), write
\[
\begin{aligned}
G_{\lambda,m,s}
=\sum_i\bigl(&
\mathsf J(U_{\lambda,s};\varphi_i;V_{\lambda,-s}e_i)\\
&-\mathsf J(V_{\lambda,s};\varphi_i;U_{\lambda,-s}e_i)\bigr),\\
B_{\lambda,m,s}
&=(U_{\lambda,s}V_{\lambda,-s}
-V_{\lambda,s}U_{\lambda,-s})|_{P_m},\\
K_{\lambda,r,s}
&=(V_{\lambda,-s}U_{\lambda,s}
-U_{\lambda,-s}V_{\lambda,s})|_{P_r}.
\end{aligned}
\tag{2}
\]
These are the actual degree-shifting modes and both original return directions. Let
\[
h_d(A)=\sum_i\mathsf J((Af_i)_{-1};\psi_i;\mathbf1).
\]
The complete cycle is
\[
\boxed{
y_m=\mathcal Z_m(z)
=\sum_{\lambda,s=1}^{m}c_\lambda s
\bigl(G_{\lambda,m,s}+h_{m-s}(K_{\lambda,m-s,s})\bigr).
}
\tag{3}
\]
All lower grades, including zero, remain.

## Exact cancellation of the creator rows

The original creation homotopy on equal-degree endpoints is
\[
H_0(\varphi\otimes v)
=\mathsf J(v_{-1};\varphi;\mathbf1).
\tag{4}
\]
It uses the literal dual and has
\(dH_0(\varphi\otimes v)=\varphi\otimes v-\varphi(v)c_0\).
The complete endpoint identity in (2) gives
\[
\boxed{
H_0dG_{\lambda,m,s}
=h_m(B_{\lambda,m,s})-h_{m-s}(K_{\lambda,m-s,s}).
}
\tag{5}
\]
Thus the lower creator in each fixed summand of (3) cancels the lower creator in (5), with exactly its original coefficient and original dual. After summing the fixed circle cycle,
\[
\sum_{\lambda,s}c_\lambda s B_{\lambda,m,s}
=o(d_\circ z)|_{P_m}=0.
\tag{6}
\]
Linearity of the original creator construction, rather than trace cyclicity, makes the upper creator sum zero as a chain. Consequently
\[
\boxed{
y_m=\sum_{\lambda,s}c_\lambda s
\bigl(G_{\lambda,m,s}-H_0dG_{\lambda,m,s}\bigr).
}
\tag{7}
\]
The vacuum current \(H_0c_0\), when \(r=0\), occurs on both sides of the same cancellation. It has not been replaced by its dimension or by a normalized external scalar.

## A finite original residue primitive for each summand

Write a homogeneous raw one-current term as
\[
q=[a;t;\varphi;v]
=\mathsf J(a_t;\varphi;v),
\]
and write \(Q(a,j;\varphi)=[a;j;\varphi;\mathbf1]\) for \(j\ge0\). In total conformal degree zero, every such \(Q\) is an actual cycle: its primal and dual vacuum actions are both zero.

For \(t\ge0\), retain the actual two-current kernel
\[
\mathsf B_+(q)
=\frac{z_1^t}{z_2}\,a\otimes v\otimes\varphi\otimes\mathbf1,
\]
and its full remainder
\[
\boxed{
\mathsf V_+(q)
=\sum_{j=0}^{t-1}\binom tj
Q(a_jv,t-j-1;\varphi)
+Q(a,t;\varphi\circ v_{-1}).
}
\tag{8}
\]
The collision and all four original endpoint residues give
\[
d\mathsf B_+(q)=q-H_0dq-\mathsf V_+(q).
\tag{9}
\]
The sum in (8) is empty when \(t=0\).

For \(t<0\), put \(w=T^{[-t-1]}a\). The exact Hasse relation identifies \(q\) with \([w;-1;\varphi;v]\). Retain
\[
\mathsf B_-(q)
=\frac{w\otimes v\otimes\varphi\otimes\mathbf1}
{z_2(z_1-z_2)}
\]
and the actual remainder
\[
\boxed{
\begin{aligned}
\mathsf V_-(q)={}&
-\sum_{j\ge1}Q(v,j-1;\varphi\circ w_{-j-1})\\
&-\sum_{j\ge0}Q(w,j;\varphi\circ v_{-j-2}).
\end{aligned}}
\tag{10}
\]
Its complete residue differential is
\[
d\mathsf B_-(q)=q-H_0dq-\mathsf V_-(q)
\tag{11}
\]
in the full Hasse current quotient. In a resolved presentation, attach the actual Hasse relation generator with boundary \([a;t;\varphi;v]-[T^{[-t-1]}a;-1;\varphi;v]\). That gives (11) as an equality in the total source as well.

For an original \(G\)-term with upper grade \(m\), shift \(s\), and lower state \(v\in P_r\), \(r=m-s\), the negative-index state \(w\) has weight \(s\). The first sum in (10) has \(1\le j\le r\); the second has \(0\le j\le s-1\). These bounds come from the support of the actual dual. Thus the primitive and remainder are finite without an unbounded state completion.

The two formulas include the regular-current vacuum cases. When the lower grade is zero and the original current index is nonnegative, its surviving \(Q\)-cycle is retained in (8); vanishing of that mode on the vacuum does not make its one-chain zero.

## The complete degree-one certificate

Apply (8)–(11) to the two original terms of every \(G_{\lambda,m,s}\), with their signs. Let \(\mathsf B_{\lambda,m,s}\) be their signed two-current sum and \(\mathsf V_{\lambda,m,s}\) their signed vacuum-current remainder. Define
\[
\mathsf B_m=\sum_{\lambda,s}c_\lambda s\,\mathsf B_{\lambda,m,s},
\qquad
v_m=\sum_{\lambda,s}c_\lambda s\,\mathsf V_{\lambda,m,s}.
\tag{12}
\]
All entries are now specified in the original witness modes, dual compositions, rational kernels and divided translations. Combining with (7) proves
\[
\boxed{y_m-v_m=D\mathsf B_m,\qquad Dv_m=0.}
\tag{13}
\]
This is a fixed-label certificate for the entire cycle, including its non-cap current terms. No symmetric cap, conformal projection, or replacement by \(\operatorname{Tr}C\) has been used.

The physical reflection is a chain map into the original module-swapped source, so reflecting the whole equation gives
\[
\boxed{
(1+R_1)y_m-(1+R_1)v_m
=D(\mathsf B_m+R_2\mathsf B_m).
}
\tag{14}
\]
The reflected two-current kernels retain their actual point action, annihilator, opposite dual and vacuum. In particular the isolated colored \(\mathscr O_r\) column of a creator/annihilator comparison is not assigned a separate value after (14); it is part of the complete reflected boundary and its coefficient-action correction.

## An explicit signed cubic certificate

Keep the original full finite grade tags and set
\[
y=\sum_m\iota_my_m,
\qquad v=\sum_m\iota_mv_m,
\qquad B=\sum_m\iota_m\mathsf B_m.
\]
Then \(|y|=|v|=1\), \(|B|=2\), \(dy=dv=0\), and \(dB=y-v\). These are complete sums before any coefficient or equal-grade projection.

Use the original signed right cycle \(g\), norm \(N\), and total differential \(D=d+(-1)^q\delta\), with \(\delta^p=g-1\) in even degree and \(N\) in odd degree. Define
\[
\boxed{
\begin{aligned}
\mathsf T(B;y,v)={}&
(Byy-vBy+vvB)_{(2,4)}\\
&+(BBy-BvB)_{(3,5)}
+(BBB)_{(4,6)}.
\end{aligned}}
\tag{15}
\]
Every summand has total degree two. Direct use of the tensor differential gives
\[
\begin{aligned}
d(Byy-vBy+vvB)&=y^{\otimes3}-v^{\otimes3},\\
d(BBy-BvB)&=-(g-1)(Byy-vBy+vvB),\\
d(BBB)&=N(BBy-BvB),\\
(g-1)BBB&=0.
\end{aligned}
\tag{16}
\]
The different internal parities in the three rows are essential. Therefore
\[
\boxed{
D\mathsf T(B;y,v)
=\gamma_y-\gamma_v,
\qquad
\gamma_y=(y^{\otimes3})_{(2,3)},
\quad \gamma_v=(v^{\otimes3})_{(2,3)}.
}
\tag{17}
\]
This is a full cubic comparison, not an inference from linearity of a selected period. It keeps all mixed and unequal-grade triples. No inverse of three or of the original \(\alpha\) appears.

The same formula applies to the complete reflection defect: set
\(a=(1+R_1)y\), \(b=(1+R_1)v\), and \(B^+=B+R_2B\). Then
\[
\boxed{\gamma_a-\gamma_b=D\mathsf T(B^+;a,b).}
\tag{18}
\]
This is the cubic cap-relocation certificate for the entire fixed original combination, with its non-cap terms present.

## Explicit polarization of the remaining degree-one list

The remainder (12) is a finite fixed list of actual cycles. Write that list, without changing its labels, as
\[
v=\sum_{a\in A}\lambda_a Q_a,
\qquad
Q_a=Q(w_a,j_a;\psi_a),
\qquad j_a\ge0.
\tag{19}
\]
Its states, dual compositions and coefficients are exactly those in (8), (10), and (12), including their original grade tags. Choose one representative of every nonconstant cyclic orbit of label triples and put
\[
\Pi_v
=\sum_{[(a,b,c)]\ \mathrm{nonconstant}}
\lambda_a\lambda_b\lambda_c\,Q_a\otimes Q_b\otimes Q_c.
\tag{20}
\]
All three tensor legs have odd internal degree one, so the signed three-cycle has positive sign on these rotations. Since every \(Q_a\) is closed, the actual neighboring-column primitive gives
\[
\boxed{
\gamma_v-\sum_a\lambda_a^3\gamma_{Q_a}
=N\Pi_v
=D\bigl(-\Pi_v\bigr)_{(1,3)}.
}
\tag{21}
\]
Combining (17) and (21), define
\[
\mathsf C=B_{\mathrm{cub}}-\bigl(\Pi_v\bigr)_{(1,3)},
\qquad B_{\mathrm{cub}}=\mathsf T(B;y,v).
\]
Then the full finite period certificate is
\[
\boxed{
\gamma_y-\sum_a\lambda_a^3\gamma_{Q_a}=D\mathsf C.
}
\tag{22}
\]
This is a cubic-to-degree-one-list obstruction with its explicit integral homotopy. The coefficients remain cubed, including over a ramified DVR. It does not assume linearity of the physical selected period or delete a mixed orbit after coefficient multiplication.

## The complete coefficient-face certificate

Let \(M\) be the original degree-zero coefficient, ordered-point, physical-cap, frame and node operation, and let \(E\) be the original physical observation with its declared target shift. Write
\[
F=EM,\qquad
W_E=ED-d_TE.
\]
Applying the actual operation to (17), before discarding any boundary, gives
\[
\boxed{
F\gamma_y-F\gamma_v
=d_TF\mathsf T
+W_EM\mathsf T-E[D,M]\mathsf T,
\qquad \mathsf T=\mathsf T(B;y,v).
}
\tag{23}
\]
Likewise (22) gives the finite obstruction formula
\[
\boxed{
F\gamma_y
=\sum_a\lambda_a^3F\gamma_{Q_a}
+d_TF\mathsf C
+W_EM\mathsf C-E[D,M]\mathsf C.
}
\tag{24}
\]
In (24), \(M\) acts on each original labelled summand with its actual coefficient; a label-dependent operation is not pulled outside the finite list. The only linearity used is evaluation on a specified tensor chain, not linearity of the cubic operation \(y\mapsto\gamma_y\).

The coefficient faces in these identities have explicit finite inputs. For clarity, write
\[
A_0=Byy-vBy+vvB,\quad
A_1=BBy-BvB,\quad A_2=B^3.
\]
For multiplication by a single actual coefficient \(k\), the periodic-direction part of the commutator on (15) is
\[
\boxed{
\begin{aligned}
[D,M_k]_{\mathrm{per}}\mathsf T
={}&\bigl((gk-k)gA_0\bigr)_{(3,4)}\\
&-\left(\sum_{j=1}^2(g^jk-k)g^jA_1\right)_{(4,5)}\\
&+\bigl((gk-k)gA_2\bigr)_{(5,6)}.
\end{aligned}}
\tag{25}
\]
The minus in the middle row is the internal degree-five sign. If the sheet action fixes this scalar coefficient, these particular faces vanish; its separate ordered-point action still has the original coefficient-action bar. Replacing the actual geometric point action by the sheet action would change (25).

The internal current faces use the explicit kernels in (9) and (11). If a two-current cell has relative coordinate \(t=z_1-z_2\), original coefficient \(f(t,z_2)\), and states \(a,b\), its full multiplied collision is
\[
\boxed{
-\sum_{\nu\in\mathbb Z}
[t^\nu]\bigl(k(t,z_2)f(t,z_2)\bigr)
\,\mathsf J(a_\nu b;\text{the retained endpoint tuple}).
}
\tag{26}
\]
The finite pole bound and original OPE truncation make this effective sum finite. The difference from the original face multiplied by its specified face coefficient is the collision component of \([D,M_k]\). Formula (26) includes the principal part when the coefficient is singular; no nonexistent diagonal value is inserted.

For the negative-index kernel \(f=1/(z_2t)\) and a coefficient regular in \(t\), its nonconstant relative jets give precisely
\[
-\sum_{a\ge1}\frac{k_a(z_2)}{z_2}
\mathsf J(w_{a-1}v;\varphi;\mathbf1),
\qquad k_a=[t^a]k.
\tag{27}
\]
For a positive-index cell whose current index is \(\ell\ge0\), substitute \(f=(z_2+t)^\ell/z_2\) into (26). Every original zero/infinity endpoint is, in turn, the literal Laurent mode action or functional precomposition of this same multiplied kernel. At the other fixed poles use the original local state matrix before coefficient extraction, exactly as in [the finite endpoint formula](cap-relocation-period-map.md#the-fixed-coefficient-and-its-reflected-endpoint).

The resolved Hasse part is just as explicit. For each divided translation used in (10)–(11), the coefficient defect is the full finite product rule
\[
\boxed{
[T^{[a]}u;kf]-(-1)^a[u;k\partial^{[a]}f]
=(-1)^a\sum_{b=1}^{a}
[u;\partial^{[b]}k\,\partial^{[a-b]}f]
}
\tag{28}
\]
after retaining the original Hasse relation witnesses on both sides. The fixed multiplier remains \(k=(x-1)^2\Delta_3X\), with reflected pullback \(x^{-2}k\), its sixth-order source functional, and both separate \(1/27\) caps. The original point bar, Čech overlap, opposite-node frame and nonflat coefficient/Tor faces are applied to these same explicit cells. They are not suppressed by the creator cancellation (5).

All endpoint state columns arising in (26)–(28) are evaluated by the original complete coefficient map, retaining the trace grade \(n-\nu\), the original lower-grade trace state, the full primary remainder, and the actual closing-word order. The [selected reflected-return synthesis](selected-reflected-return-evaluation.md) uses (23) on the full reflection relation. Its entire right-hand side changes by \(2FD\mathsf T\), with the same Ward and coefficient faces; individual \(\mathscr O_r\) or primary columns are not separately declared zero.

## Bounded conclusion

Equations (5)–(14) give a literal cancellation of all creator subrows in the complete fixed \(G+h\) sum, including the original lower vacuum. Equations (15)–(18) lift that cancellation to the full signed cubic period with an explicit finite chain. Equations (22)–(28) specify the remaining vacuum-current period list and every coefficient-face input required by the original selected observation.

No complete physical vanishing of \(\gamma_y\) is proved. The remaining observation is the actual finite vacuum-current list (19) with the displayed original coefficient/Hasse/node faces, rather than an isolated cap value or an assumed linear period. The original \(\alpha^3\), literal \(\Xi_\alpha\), physical duals and vacuum normalization remain unchanged.
