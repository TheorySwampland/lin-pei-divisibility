# Native root source attachment

Research date: 2026-10-27. The [entry](../ENTRY.md) was reread in full for batch 40 from the synchronized commit 5d22ba2, and the current status inspected. Actual Cauchy-current paths give a finite chain model for transporting the main and auxiliary coefficient positions. Its source maps retain the full \(C\to U\) relation, and its root-Tor homotopy is explicit.

For the earlier-marker channel, the created ordinary state \(k_\omega=-(T^{[2]}+3T+3)\omega\) belongs to \(I\). Its coefficient-root transport therefore has an allowed native Cauchy path. Attaching that path beside the retained free dual stress field produces a specific nonzero fused current. The full boundary, including that fused current, has the required integral residue cancellation. The coefficient contraction alone is not a map through all collision faces.

The claims concern the finite diagram of the displayed paths and parents. They do not assert closure under arbitrary kernels with active/spectator diagonals, a full native cyclic operator, or a primitive of \(\Omega\). The original old-source relation remains \(\partial c=du-z\).

## Actual path and coefficient carrier

Work first at \(Q=0\) over

\[
R_t=R[t,t^{-1},(t-1)^{-1}],
\qquad
H(z)=\frac z{z-t}-\frac z{z-1}.
\tag{1}
\]

This is the nodal value of the existing global Cauchy function. Retain the original state domains

\[
J=I\oplus\epsilon U,\qquad
W_{\mathrm{main}}=A\oplus\epsilon M,\qquad
W_{\mathrm{aux}}=A_I^\circ\oplus\epsilon U,
\]

\[
M=U/C,\qquad Q_M=(C\xrightarrow{\iota}U).
\tag{2}
\]

For a homogeneous free dual label \(v\in U\), let \(\mathsf D_v\) be the signed actual current \(J_{\epsilon v}(H)\) on the vacuum coefficient, oriented so that

\[
\boxed{
\partial\mathsf D_v
=\operatorname{aux}(v)-\operatorname{main}(\bar v).
}
\tag{3}
\]

The signs in (3) are the residues \(-1,+1\) of \(H\,dz/z\), with the chosen chain orientation. The main and auxiliary symbols use the original local-coordinate frames. In a common sphere-coordinate correlation the auxiliary entry is transported by its actual \(t^{L_0}\) factor; it is not an unchanged-coordinate pairing.

Equation (3) is the established actual Cauchy-current action, also used in the [colored current action cone](colored-current-action-cone.md). At the nodal vacuum channel its node terms are zero by the creation identity in the two opposite coordinates. It is linear on the entire free \(U\), including \(C\). In particular,

\[
\partial\mathsf D_c=\operatorname{aux}(c)
\qquad(c\in C)
\]

after the main quotient, but \(\mathsf D_c\) remains an actual integrated free-\(C\) chain.

Resolve the main coefficient before using (3). The resulting two-term path complex is

\[
\boxed{
\mathcal P_1=C\oplus U_{\mathrm{path}},
\qquad
\mathcal P_0=U_{\mathrm{main}}\oplus U_{\mathrm{aux}},
\qquad
\partial(c,v)=(\iota c-v,v).
}
\tag{4}
\]

The \(C\)-summand is the original main coefficient-resolution term. The \(U_{\mathrm{path}}\)-summand is represented by the actual currents \(\mathsf D_v\). The main \(U\)-term in (4) is a free resolution term, not a replacement of the physical main module \(M\) by a free module.

Thus (4) is obtained from specified native currents and an existing coefficient resolution. No cell has been adjoined merely to impose its desired differential.

## Two actual source maps and their path homotopy

Define

\[
\begin{aligned}
p_0(m,a)&=m+a,&
p_1(c,v)&=c,\\
i_{\mathrm m,0}(u)&=(u,0),&
i_{\mathrm m,1}(c)&=(c,0).
\end{aligned}
\tag{5}
\]

These are chain maps between \(\mathcal P\) and \(Q_M\), with
\(pi_{\mathrm m}=1\). The integral homotopy

\[
h(m,a)=(0,a)\in C\oplus U_{\mathrm{path}},
\qquad h|_{\mathcal P_1}=0
\]

satisfies

\[
\boxed{\partial h+h\partial=1-i_{\mathrm m}p.}
\tag{6}
\]

Indeed, on degree zero both sides are \((-a,a)\), and on degree one both are \((0,v)\).

The auxiliary source map is different in degree one:

\[
\boxed{
i_{\mathrm a,0}(u)=(0,u),
\qquad
i_{\mathrm a,1}(c)=(c,\iota c).
}
\tag{7}
\]

Its second entry is the actual path \(\mathsf D_{\iota c}\). Since
\(\partial(c,\iota c)=(0,\iota c)\), (7) is a chain map. Let
\(H:Q_M\to\mathcal P[1]\) be

\[
H(u)=(0,u)=\mathsf D_u,\qquad H(c)=0.
\]

Then

\[
\boxed{
i_{\mathrm a}-i_{\mathrm m}
=\partial H+H\partial.
}
\tag{8}
\]

The source part of this equality is

\[
i_{\mathrm a,1}(c)-i_{\mathrm m,1}(c)
=(0,\iota c)=H(\iota c).
\tag{9}
\]

Omitting \(\mathsf D_c\) would make the auxiliary map fail already on the original coefficient-resolution differential. Equations (7)–(9) give the required actual correction.

These are coefficient-position chain maps on the vacuum path diagram. Moving another non-scalar field past the path introduces its genuine OPE face. That first extension is constructed below, rather than suppressed by calling (6) a full collision contraction.

## The position comparison and the original root Tor

Keep the original free auxiliary term \(U_{\mathrm{aux}}\) and its map
\(j_{\mathrm a}(u)=(0,u)\) into \(\mathcal P\). Its comparison cone has

\[
\boxed{
\operatorname{Cone}(j_{\mathrm a}:U\to\mathcal P)
\simeq C[1].
}
\tag{10}
\]

A literal degree-one cycle corresponding to \(c\in C\) is

\[
\boxed{
\Xi_{\mathrm a}(c)
=\bigl((c,\iota c),-\iota c\bigr).
}
\tag{11}
\]

The first component is in \(\mathcal P_1\), and the last is in the shifted free auxiliary \(U\). Its boundary is zero by (7). Conversely, every cycle in this degree has this form: the equations
\(\iota c-v=0,\ v+w=0\) force \(v=\iota c,\ w=-\iota c\).
The degree-zero differential is surjective. This proves (10) without a saturation or a coefficient-flatness assumption.

For the original scalar root relation, let \(dv=c\in C\), and use
\[
\operatorname{Cone}(d:Q_M\to Q_M),\qquad
\partial(\alpha,\beta)=(\partial\alpha+d\beta,-\partial\beta).
\]

The original Tor representative \((c,-v)\) has the two transported representatives

\[
\boxed{
\begin{aligned}
\Theta_{\mathrm m}
&=\bigl((c,0),(-v,0)\bigr),\\
\Theta_{\mathrm a}
&=\bigl((c,dv),(0,-v)\bigr)
\end{aligned}}
\tag{12}
\]

in \(\operatorname{Cone}(d:\mathcal P\to\mathcal P)\).
Both are cycles. Their difference is the actual degree-two boundary

\[
\boxed{
\Theta_{\mathrm a}-\Theta_{\mathrm m}
=\partial\bigl(0,(0,v)\bigr).
}
\tag{13}
\]

The second component in the parent of (13) is the path \(\mathsf D_v\).
Its first output is \(d\mathsf D_v=\mathsf D_{dv}\); its second output is the difference of the two free coefficient placements. No free \(C\)-label is set to zero.

The same path homotopy preserves the constant unary comparison and its modulo-four Tor. One concrete native realization adds a retained holomorphic scalar spectator \(E_d=e\,dx/x\), with its independent marker, to every chain in (4). Its external product with \(\mathsf D_v\) has no moving-diagonal pole; scalar creation into either order cannot produce a nonzero diagonal face. The marker's action is the original trivial constant action.

Thus the actual spectator subsystem realizes the tensor of (4) with
\[
\partial_{\mathrm u}\mathsf k=-2\mathsf u.
\]

The maps (5), (7) and the homotopy (8) tensor with this unary complex. In particular, \(2\mathsf k\) modulo four is carried as its original chain, while (12)–(13) retain the root Tor. This is a statement about the specified path and holomorphic-spectator subsystem, not survival after every additional non-scalar collision.

## The ordinary vacuum has a different position defect

For ordinary coefficient transport the allowed paths are \(J_a(H)\) with \(a\in I\). Let \(V=A_I^\circ=R\mathbf1\oplus I_{>0}\), embedded in the main coefficient module as well as used at the auxiliary mark. The actual ordinary path complex is

\[
\mathcal P^I_1=I,\qquad
\mathcal P^I_0=V_{\mathrm{main}}\oplus V_{\mathrm{aux}},
\qquad
\partial a=(-a,a).
\tag{14}
\]

It has

\[
\boxed{
H_0(\mathcal P^I)
\cong V\oplus(V/I),
\qquad
V/I\cong R/dR.
}
\tag{15}
\]

The explicit isomorphism sends \([(m,a)]\) to \((m+a,[a])\).
The class of \((-\mathbf1,\mathbf1)\) has exact order \(d\), and its \(d\)-multiple is the boundary of the genuine allowed path \(J_e(H)\).

This ordinary unit-position defect is distinct from the dual \(C[1]\) comparison in (10). The latter has all free dual paths \(\mathsf D_v\); the former has only \(I\)-labelled ordinary paths. An external associative unit does not fill the missing ordinary vacuum path in (14).

The state needed for the earlier-marker channel is, however, allowed:

\[
\boxed{
k_\omega=-(T^{[2]}+3T+3)\omega\in I.
}
\tag{16}
\]

Here \(\omega\in I\) on the standing conformal-line branch, and the supplied coordinate operations preserve \(I\). Consequently the path \(J_{k_\omega}(H)\) is native even though \(J_{\mathbf1}(H)\) is not an allowed ordinary path. The finite root transport below therefore does not require saturation of \(I_0\).

## Its actual root-unary and kernel terms

On a constant weight-two stress state,

\[
N\omega=T\omega+2\omega,\qquad
H_{\mathrm{dist}}\omega=T^{[2]}\omega+2T\omega+\omega.
\]

Thus the state in (16) is exactly

\[
\boxed{k_\omega=-(H_{\mathrm{dist}}+N)\omega.}
\tag{17}
\]

This is the actual antipode \(S(\mathsf h)=\mathsf h+\mathsf d\) acting on that root state. Multiplication by the Cauchy function retains its complete return:

\[
\boxed{
H\,k_\omega
=-(H_{\mathrm{dist}}+N)(H\omega)
 +(\delta_2H)\omega+(DH)(N+1)\omega.
}
\tag{18}
\]

Indeed,
\([H_{\mathrm{dist}}+N,H]=\delta_2H+(DH)(N+1)\).
Every label in (18) lies in the original \(I\). Equation (18) gives a native root-unary interpretation of the path, while retaining both nonhorizontal kernel terms. It does not put the root antipode image to zero in the ordinary source.

## The first collision attachment has a retained fused current

Write \(u_\omega=\omega/\kappa\in U_2\), \(\kappa=12n\), and retain \(e=d\mathbf1\). Let

\[
\begin{aligned}
\mathcal Z_{\mathrm m}(k_\omega)
&=(e,e,\epsilon u_\omega;\
H(y)H(z);\ k_\omega\otimes\mathbf1),\\
\mathcal Z_{\mathrm a}(k_\omega)
&=(e,e,\epsilon u_\omega;\
H(y)H(z);\ \mathbf1\otimes k_\omega).
\end{aligned}
\tag{19}
\]

The free dual field in (19) is distinguished and last. The coefficient \(k_\omega\) is ordinary at either mark; its auxiliary occurrence has the original coordinate transport.

Take the signed actual four-field section

\[
\boxed{
\mathcal B_k:
\quad(e,e,k_\omega,\epsilon u_\omega)
\quad\text{in }(x,y,s,z),\qquad
F=H(y)H(s)H(z).
}
\tag{20}
\]

Its orientation is chosen so that removal of the third field gives
\(\mathcal Z_{\mathrm a}(k_\omega)-\mathcal Z_{\mathrm m}(k_\omega)\).
In the inherited raw ordered convention whose \(34\)-face has sign minus, (20) is minus the raw ordered section.

There is one nonzero moving collision: the third field into the fourth. For a homogeneous first state of weight \(h\), its coefficient is

\[
C_{h,j}(z)=[q^j](1+q)^{h-1}H(z(1+q)).
\tag{21}
\]

The actual translation identity
\[
(T^{[m]}\omega)_j=(-1)^m\binom jm\,\omega_{j-m}
\]

and the actual stress-dual products give the complete fused current

\[
\boxed{
\begin{aligned}
\mathcal F_k={}&
-(e,e,\epsilon Tu_\omega;\
H(y)H(z)\delta_2H(z))\\
&-6(e,e,\epsilon u_\omega;\
H(y)H(z)\mathscr L H(z))\\
&-(e,e,\epsilon\mathbf1;\
H(y)H(z)\delta_2\mathscr L H(z)),
\end{aligned}}
\qquad
\mathscr L=\binom{D+1}{3}.
\tag{22}
\]

Every term has its own actual state-weight frame. To see the coefficients without suppressing a mode, the \(Tu_\omega,u_\omega,\mathbf1\) coefficients before the retained \(H(z)\) factor are respectively

\[
\begin{aligned}
-C_{4,2}+3C_{3,1}-3C_{2,0}&=-\delta_2H,\\
-6C_{4,3}+12C_{3,2}-6C_{2,1}&=-6\mathscr LH,\\
-10C_{4,5}+12C_{3,4}-3C_{2,3}&=-\delta_2\mathscr LH.
\end{aligned}
\tag{23}
\]

The last equality uses the integral operator identity

\[
\delta_2+9\delta_3+18\delta_4+10\delta_5
=\delta_2\mathscr L.
\tag{24}
\]

It follows from the binomial polynomials, or from their actual Hasse coefficient expansions. It does not define the operator by division by twelve.

Put the independent unary marker on the last field in (20):

\[
\mathsf u_4(\mathcal B_k)
=(\mathcal B_k[\mathsf h_4],-H_4\mathcal B_k).
\]

The full marked identity is

\[
\boxed{
\partial\mathsf u_4(\mathcal B_k)
=\mathsf u_3(\mathcal Z_{\mathrm a}(k_\omega))
 -\mathsf u_3(\mathcal Z_{\mathrm m}(k_\omega))
 +\mathsf u_3(\mathcal F_k)
 +d\,\mathcal E_k.
}
\tag{25}
\]

Here \(\mathcal E_k\) is the actual signed sum of the two second-spectator marked faces with their factor \(d\) removed as a coefficient; no scalar field basis has been divided. These faces retain the original \(e,k_\omega,\epsilon u_\omega\) labels, kernel \(H(s)H(z)\), and the main or auxiliary scalar-vacuum creation coefficient.

For completeness, the other faces are as follows.

* Every moving collision involving one of the first two scalar spectators is zero: its scalar creation needs a diagonal pole, while (20) is regular there.
* The first spectator has no marked pole.
* Removing the distinguished fourth field augments its whole unary cone chain, including its ordinary-source component.
* At the two nodal branches, the \(H\)-coefficients vanish and the positive-weight creation expansions have no residue. The holomorphic first scalar spectator has its two opposite scalar node contributions paired. No unpaired node term is discarded.

The source components in (25) are the actual \(-H_i\)-images. Residue covariance gives their equality together with the target bars. Thus \(\mathcal F_k\) is a real collision correction to the coefficient-position homotopy (8), not a term erased by the contraction (6).

## The finite two-mark residue cancellation

The companion [root-inclusive state correlation](root-inclusive-state-correlation.md) uses the actual nodal correlation

\[
\Theta(c;m,a;z)
=\operatorname{pr}_{\epsilon M_0}
Y(t^{L_0}a,t-1)Y(z^{L_0}c,z-1)m
\]

followed by \(R/dR\to R/2R\), and considers the sum of the last-field residues at \(1\) and \(t\). The sum changes some values of the earlier pointed functional; it preserves the displayed root \(\Omega\)-value because the root kernel satisfies \(L(y,t)=0\).

The native endpoints in (19) are the actual main and auxiliary states used by these two contour terms. For the first contour, with the spectator residue included, their values are

\[
\Phi_1(\mathcal Z_{\mathrm m}(k_\omega))=-\zeta_{\mathrm m},
\qquad
\Phi_1(\mathcal Z_{\mathrm a}(k_\omega))=-\zeta_{\mathrm a},
\]

\[
\zeta_{\mathrm m}
=\frac{t^2(3t^2+6t+1)}{(t-1)^6},
\qquad
\zeta_{\mathrm a}
=\frac{t^2(t^2+6t+3)}{(t-1)^6}.
\tag{26}
\]

Their second-contour values are the opposites. The ordinary auxiliary state in (26) carries its actual \(t^{L_0}\) factors, so these two coefficients need not be equal.

The positive-weight outputs in (22) have zero scalar-vacuum correlation on the vacuum coefficients. The scalar fused term has first-contour value

\[
\boxed{
\Phi_1(\mathcal F_k)
=\operatorname{Res}_{z=1}
H(z)\delta_2\mathscr LH(z)\frac{dz}{z}
=-\frac{2t^2(t+1)}{(t-1)^5}.
}
\tag{27}
\]

Consequently

\[
\boxed{
\Phi_1\bigl(
\mathcal Z_{\mathrm a}(k_\omega)
-\mathcal Z_{\mathrm m}(k_\omega)
+\mathcal F_k\bigr)=0
}
\tag{28}
\]

already as an integral residue identity. Indeed,
\(\zeta_{\mathrm m}-\zeta_{\mathrm a}=2t^2(t+1)/(t-1)^5\).

One direct derivation of (27) starts from
\[
\mathscr LH=\frac{z^2}{(z-1)^4}
-\frac{t^2z^2}{(z-t)^4},
\qquad
\delta_2=\frac{z^2}{2}\partial_z^2
\]

as identities for the integral operators. Two residue integrations by parts reduce (27) to
\[
t^2[q^3]\frac{(1+q)^2(1-t+2q)}{(1-t+q)^4},
\]

which is the displayed rational function. The author also checked this new coefficient identity exactly.

The scalar fused differential has poles only at \(1,t\) and no node residues. Hence its two contour residues add to zero. The endpoint totals likewise vanish, and \(d\mathcal E_k\) has value zero modulo two. Thus the companion's two-mark sum closes on the actual boundary (25), with the entire fused state and source retained.

This realizes the coefficient-position interpretation of the finite contour correction. It does not turn the bare coefficient contraction (6) into a full state-labelled collision chain map.

## Finite scope and the original source

The finite attachment consists of the original scalar root diagram, the actual four-field chain

\[
\mathcal A=(e,e,\epsilon u_\omega,\omega;\
H(y)H(w)Y(z))
\]

with markers three and four, all its fused and marked faces, the Cauchy paths and resolution maps (3)–(13), and the new parent \(\mathcal B_k\) with its complete faces (22)–(25). Independent unary source terms are retained. The added non-scalar parent kernels are regular on the diagonals between an active non-scalar input and a scalar spectator.

There is no assertion of closure under multiplication by arbitrary further configuration kernels. In particular, the companion's incoming parent with an additional \(L(y,w)\) factor has an active/spectator pole. Its scalar-function residue is not supplied merely by the physical spectator fusion, whose state product carries \(d\). The two-mark formula can therefore fail on that further parent. This is an obstruction to that formula and its proposed kernel closure, not a proof that every linear extension retaining the old scalar values is impossible.

The source maps here are maps of the original **coefficient resolution** and its actual position comparison. They are not a replacement of the ordinary old-current source by a fused collision source. The original inclusion into the enlarged diagram is kept, with

\[
\boxed{
b\mathscr R=d\mathcal Q-iT_{\mathrm{old}},
\qquad
\partial c=du-z,
\qquad z\text{ retained}.
}
\tag{29}
\]

Linearity in free \(v\) and preservation of \(C\) by the ordinary states make all displayed path and fused formulas compatible with \(C\hookrightarrow U\). Their main \(C\)-faces vanish only through the prescribed quotient; their auxiliary and integrated \(C\)-faces remain.

A full auxiliary-root map on the original old-source relative cone still requires the higher collision corrections to (8), of which (25) is the first explicit instance. In such a map the image of the relation generator must retain its correction by the transported \(z\)-term. No equation \(du=0\), no identification of the new scalar fused kernel with the root kernel, and no cancellation of the original selected phase follows from (28).

The new results are the actual position-resolution maps (7)–(9), their root-Tor homotopy (12)–(13), the separate ordinary unit defect (15), the native antipode path with its kernel returns (18), and the full collision/source attachment (25) with integral residue cancellation (28). These provide a concrete finite source extension for the corrected marker channel. The unrestricted collision and cyclic extension, and any resulting statement about the full class of \(\Omega\), remain open.
