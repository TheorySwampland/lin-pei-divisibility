# Coefficient-root unary extension

Research date: 2026-10-27. Batch 41 began from synchronized commit 3f2ace2; the [entry](../ENTRY.md) was reread in full and the current next step inspected. The corrected finite contour functional extends to an independent actual main-coefficient root action, including mixed moving/root bars, on the explicitly specified family carrier below. Actual Cauchy paths also give a source bar map on the coefficient-position diagram. Its first non-scalar collision has an additional, computed fused return.

The root coordinate is retained as genuine family data. This is not a quotient by total translation, an arbitrary-kernel theorem, or a native cyclic rotation. The first carrier is not closed under arbitrary multiplication by the root coordinate, and a concrete mixed-bar countertest explains that restriction on evaluation at \(\rho=1\). A subsequent actual annular residue extends the cochain through the specified rational root-multiplier ring.

## Root coordinate and actual state action

Work at \(Q=0\) over \(R_t=R[t,t^{-1},(t-1)^{-1}]\), with the original labels
\[
J=I\oplus\epsilon U,\qquad
W_{\mathrm m}=A\oplus\epsilon M,\qquad
W_{\mathrm a}=A_I^\circ\oplus\epsilon U,\qquad
M=U/C.
\]
Keep the free main resolution \(C\to U\), the free integrated and auxiliary \(U\), and \(e=d\mathbf1\), \(v=\epsilon\mathbf1\), with \(d\in2R\).

Let \(\rho\) be the main marked coordinate, in the formal neighborhood of \(1\). The rational families used below have poles only on their stated marked and collision divisors, with \(t-\rho\) invertible. Define
\[
\Theta_\rho(c;m,a;z)=
\operatorname{pr}_{\epsilon M_0}
Y(t^{L_0}a,t-\rho)
Y(z^{L_0}c,z-\rho)\rho^{L_0}m,
\qquad M_0=R/dR,
\tag{1}
\]
followed by \(R/dR\to R/2R\) when taking numerical cochain values. At \(\rho=1\), (1) is exactly the correlation in the [corrected finite record](root-inclusive-state-correlation.md).

Put
\[
K=T+L_0,\qquad
H_{\mathrm{st}}=T^{[2]}+TL_0+\binom{L_0}{2},
\qquad E_s=e^{sT}(1+s)^{L_0}.
\]
Translation covariance and \(\operatorname{pr}_0T=0\) give the actual formal identity
\[
\boxed{\Theta_\rho(c;E_sm,a;z)
=\Theta_{\rho(1+s)}(c;m,a;z).}
\tag{2}
\]
Indeed, \(\rho^{L_0}E_s=e^{s\rho T}(\rho(1+s))^{L_0}\). Move \(e^{s\rho T}\) to the left through both fields; their arguments decrease by \(s\rho\), and vacuum projection removes the remaining left translation. This proof uses the supplied divided translations before passing to the torsion main quotient.

The independent root operators on a section are therefore
\[
\boxed{
N_0=D_\rho+K_{\mathrm m},\qquad
H_0=\delta_{2,\rho}+D_\rho K_{\mathrm m}
+(H_{\mathrm{st}})_{\mathrm m},
\qquad D_\rho=\rho\partial_\rho.
}
\tag{3}
\]
Here \(\delta_{2,\rho}\) is the coefficient of \(s^2\) in substitution \(\rho\mapsto\rho(1+s)\). The displayed formula is integral and satisfies \(2H_0=N_0^2-N_0\); division by two on \(M\) is not used. It preserves \(C\hookrightarrow U\), and it commutes with every moving operator \(N_i,H_i\), since their scalar derivatives and their state factors are independent.

For a full kernel \(F\), (2) gives
\[
\Theta_\rho(N_0(Fc;m,a))=D_\rho(F\Theta_\rho),
\qquad
\Theta_\rho(H_0(Fc;m,a))=\delta_{2,\rho}(F\Theta_\rho).
\tag{4}
\]
In particular the root vacuum does not remove the derivatives of \(F\).

The actual stress example checks the coordinate weights. With \(u_\omega=\omega/\kappa\),
\[
\Theta_\rho(\omega;\epsilon\bar u_\omega,1;z)
=\frac{\rho^2z^2}{(z-\rho)^4},
\]
\[
\begin{aligned}
\Theta_\rho(\omega;\epsilon K\bar u_\omega,1;z)
&=\frac{2\rho^2z^2}{(z-\rho)^4}
 +\frac{4\rho^3z^2}{(z-\rho)^5},\\
\Theta_\rho(\omega;\epsilon H_{\mathrm{st}}\bar u_\omega,1;z)
&=\frac{\rho^2z^2}{(z-\rho)^4}
 +\frac{8\rho^3z^2}{(z-\rho)^5}
 +\frac{10\rho^4z^2}{(z-\rho)^6}.
\end{aligned}
\tag{5}
\]
These are respectively the first and second root Hasse coefficients of the first expression. The auxiliary placement \(t^2z^2/(z-t)^4\) is independent of \(\rho\), as required for a vacuum main coefficient.

## Actual absorption at the root

For a homogeneous moving state \(c\) of weight \(h\), write \(z=\rho(1+q)\). Its absorption into the main coefficient is the actual map
\[
\boxed{
B_\rho(F;c,m)
=\operatorname{Res}_{q=0}
(1+q)^{h-1}F(\rho(1+q),\rho)
Y(c,q)m\,dq.
}
\tag{6}
\]
The output retains its coefficient zero-form frame. For a term \(c_jm\), the moving current frame, the input coefficient frame and the OPE factor give \(\rho^{h+\mathrm{wt}(m)-j-1}\), exactly the frame \(\rho^{\mathrm{wt}(c_jm)}\).

The root covariance of (6) includes a cancellation that a fixed-pole scalar derivative misses:
\[
[K,B_\rho(F)]=-B_\rho(D_zF),
\qquad
D_\rho B_\rho(F)=B_\rho(D_\rho F+D_zF).
\tag{7}
\]
The first identity follows from
\([K,Y(c,q)]=(1+q)\partial_qY(c,q)+hY(c,q)\)
and residue integration by parts. In the second identity \(D_\rho F\) holds \(z\) fixed. Thus
\[
\boxed{
B_\rho N_0=N_0B_\rho,\qquad
B_\rho H_0=H_0B_\rho.
}
\tag{8}
\]
The second identity follows integrally from the same \(E_s\) coordinate change as (2), applied to (6). The change of local variable is \(1+q\mapsto(1+s)(1+q)\), with its actual Jacobian.

The removed moving direction still satisfies \(B_\rho N_i=B_\rho H_i=0\), by the actual ordinary and Hasse residue identities. Consequently the distribution map for absorption is
\[
\mathscr H_0\otimes\mathscr H_i
\longrightarrow\mathscr H_0,\qquad
1\otimes\varepsilon,
\tag{9}
\]
with the root factor retained. Auxiliary absorption commutes with the independent main-root action directly. Moving collisions commute with it because their relative coordinate has no root dependence; their unchanged map augments the first moving factor and retains the second. The paired node maps commute with the root action before vacuum-channel evaluation. These statements attach (3) to the actual residue faces, not just to a scalar distribution algebra.

## Root kernel and contour

Use the actual root-dependent functions
\[
\begin{aligned}
H_{\rho,t}(z)&=Z(z/t)-Z(z/\rho),\\
\widehat K(\rho;x,y,t)
&=Z(x/y)-Z(x/\rho)+Z(y/\rho)-Z(t/\rho),\\
\widehat L(\rho;y,z,t)
&=Z(y/z)-Z(y/t)+Z(z/\rho)-Z(t/\rho).
\end{aligned}
\tag{10}
\]
The conformal kernel is \(Y(z/\rho)\). Thus the three displayed parents from the corrected record become
\[
\begin{aligned}
\widehat{\mathcal A}:&
\quad H_{\rho,t}(y)H_{\rho,t}(w)Y(z/\rho),\\
\widehat{\mathcal A}_*:&
\quad H_{\rho,t}(y)\widehat L(\rho;y,w,t)
H_{\rho,t}(w)Y(z/\rho),\\
\widehat{\mathcal B}_k:&
\quad H_{\rho,t}(y)H_{\rho,t}(s)H_{\rho,t}(z),
\end{aligned}
\tag{11}
\]
with precisely their original state labels and orientations. The root diagram has kernel \(\widehat K\widehat L\).

For example,
\[
D_\rho H_{\rho,t}(z)=-P(z/\rho),\qquad
\delta_{2,\rho}H_{\rho,t}(z)
=-\frac{\rho^2z}{(z-\rho)^3},
\tag{12}
\]
\[
D_\rho\widehat K=-P(x/\rho)+P(y/\rho)-P(t/\rho),
\qquad
D_\rho\widehat L=P(z/\rho)-P(t/\rho).
\]
Every product in (11) retains all first and second Hasse product terms. In particular \(\widehat{\mathcal A}_*\) retains its actual active/spectator diagonal \(w=y\); no scalar-function residue at that diagonal is dropped.

Take the \(z\)-residue first and define
\[
\boxed{
\Lambda_\rho(a)=
\operatorname{CT}_x
(\operatorname{Res}_{y=\rho}+\operatorname{Res}_{y=t})
(\operatorname{Res}_{z=\rho}+\operatorname{Res}_{z=t})
F\Theta_\rho(c;m,a;z)\,\frac{dz}{z}\frac{dy}{y}
}
\tag{13}
\]
on the label pattern \((e,e,c)\), and zero on the other patterns, with the original linear treatment of \(d\)-multiple spectator faces.

Differentiating a moving residue adds a derivative in its local variable, which has zero residue. Hence both root Hasse operations commute with (13):
\[
\Lambda_\rho(N_0a)=D_\rho\Lambda_\rho(a),
\qquad
\Lambda_\rho(H_0a)=\delta_{2,\rho}\Lambda_\rho(a).
\tag{14}
\]
All moving unary images have zero value, by the same actual correlation identity and integration by parts as before.

Uniform dilation in (1) gives
\[
\Theta_\rho(c;m,a;z)
=\Theta_1(c;m,a;z/\rho)\big|_{t\mapsto t/\rho}.
\tag{15}
\]
The functions in (10) transform in the same way, and logarithmic residues and constant term are unchanged. Thus the natural families of every displayed three-field face have the previous contour value with \(t\) replaced by \(t/\rho\). The previous table has value zero on all the faces of \(\mathcal A,\mathcal A_*,\mathcal B_k\), and value one on the unary-degree-one component of \(\Omega\). These values are therefore genuinely independent of \(\rho\). For the additional diagonal parent, both formerly nonzero one-contour values \(-\eta(t/\rho)\) are still canceled by the second spectator contour.

## Actual root path

Let \(\mathsf D_w=J_{\epsilon w}(H_{\rho,t})\), with orientation
\(\partial\mathsf D_w=\operatorname{aux}(w)-\operatorname{main}(\bar w)\).
Enlarge the actual coefficient-path diagram by its root derivatives, retaining them as currents. At the main mark, (12) has local coefficients
\[
D_\rho H_{\rho,t}=-\frac{1+q}{q^2},
\qquad
\delta_{2,\rho}H_{\rho,t}=-\frac{1+q}{q^3}.
\]
The creation identity therefore gives
\[
\boxed{
\begin{aligned}
\partial J_{\epsilon w}(D_\rho H_{\rho,t})
&=-\operatorname{main}(\overline{Kw}),\\
\partial J_{\epsilon w}(\delta_{2,\rho}H_{\rho,t})
&=-\operatorname{main}(\overline{H_{\mathrm{st}}w}).
\end{aligned}
}
\tag{16}
\]
Their auxiliary creation faces are zero because the differentiated functions are regular there. The identical formulas hold for an allowed ordinary path label in \(I\). Neither current in (16) is set to zero.

On this enlarged path diagram, let \(R_x\) denote its actual root action and \(Q_x\) the constant-state action on \(Q_M=(C\to U)\), so \(Q_{\mathsf d}=K\) and \(Q_{\mathsf h}=H_{\mathrm{st}}\). The main embedding is strict. The auxiliary embedding remains
\[
i_{\mathrm a,0}(w)=(0,w),\qquad
i_{\mathrm a,1}(c)=(c,\iota c).
\tag{17}
\]
The path \(\mathsf D_{\iota c}\) in the second formula remains present.

## Source bar map

Use the actual coefficient-position homotopy
\[
\mathsf H(w)=\mathsf D_w,\qquad \mathsf H(c)=0,
\qquad
i_{\mathrm a}-i_{\mathrm m}
=\partial\mathsf H+\mathsf H\partial.
\]
For a root distribution \(x\), define an actual degree-one map
\[
\boxed{S_x=R_x\mathsf H-\mathsf H Q_x.}
\tag{18}
\]
The strictness of \(i_{\mathrm m}\) gives
\[
\boxed{
\partial S_x+S_x\partial=R_xi_{\mathrm a}-i_{\mathrm a}Q_x,
\qquad
S_{xy}=R_yS_x+S_yQ_x.
}
\tag{19}
\]
The second equation follows by expanding (18), using the commuting distribution actions; no higher correction is being assumed.

For a constant free label,
\[
\begin{aligned}
S_{\mathsf d}(w)
&=J_{\epsilon w}(D_\rho H)-\mathsf D_{Kw},\\
S_{\mathsf h}(w)
&=J_{\epsilon w}(\delta_{2,\rho}H)-\mathsf D_{H_{\mathrm{st}}w}.
\end{aligned}
\tag{20}
\]
By (16), their boundaries are respectively \(-\operatorname{aux}(Kw)\) and \(-\operatorname{aux}(H_{\mathrm{st}}w)\), precisely the right side of (19). On degree-one \(c\in C\), \(S_x(c)=0\), but \(S_x(\iota c)\) is retained; (19) on that degree accounts for the source path in (17).

For a scalar background \(G\), the actual Hasse product rule is
\[
S_{\mathsf d}(Gw)=G S_{\mathsf d}(w),\qquad
S_{\mathsf h}(Gw)=G S_{\mathsf h}(w)+(D_\rho G)S_{\mathsf d}(w).
\tag{21}
\]
In particular a nonhorizontal background is not omitted from the source correction.

Here is an explicit bar map, rather than just a homotopy assertion. Use bar/internal total differential \(b+(-1)^p\partial\) in bar degree \(p\). Then
\[
\boxed{
\begin{aligned}
F_0&=i_{\mathrm a},\\
F_p\bigl(w[x_1|\cdots|x_p]\bigr)
&=i_{\mathrm a}(w)[x_1|\cdots|x_p]
+(-1)^pS_{x_1}(w)[x_2|\cdots|x_p],
\quad p\ge1.
\end{aligned}
}
\tag{22}
\]
For \(p=1\), the extra boundary is exactly the first identity in (19). For \(p=2\), the remaining term is
\(S_{xy}-R_yS_x-S_yQ_x=0\).
All later multiplication faces cancel identically, so the same formula works in every bar degree. Sign conjugation by \((-1)^{p r}\) gives the convention \(\partial_{\mathrm{col}}+(-1)^r\partial_{\mathrm u}\) used in the preceding finite carrier.

Formula (22) agrees on the ordinary subalgebra, hence induces a map of the ordinary-to-second-distribution comparison cones. It is a chain map on the actual root-jet coefficient-path diagram, including \(C\to U\), its scalar-spectator copies, and their sources. It is not asserted to be a chain map beside arbitrary further non-scalar currents.

## First non-scalar collision return

The restriction on the last statement is concrete. Put \(k=k_\omega=-(H_{\mathrm{st}}+K)\omega\in I\), and retain the dual stress field beside its path. For a first-field scalar kernel \(f(s)\), the complete fused map from the [native source record](native-root-source-attachment.md) is
\[
\boxed{
\mathcal C_k(f)
=-\epsilon Tu_\omega\,\delta_{2,s}f
-6\epsilon u_\omega\,\mathscr L_s f
-v\,\delta_{2,s}\mathscr L_s f,
\qquad
\mathscr L_s=\binom{D_s+1}{3}.
}
\tag{23}
\]
The output is evaluated at the retained variable \(z\), with its retained kernel and state frame.

Actual first-field unary augmentation implies, integrally,
\[
\mathcal C_{Kk}(f)=-\mathcal C_k(D_sf),
\qquad
\mathcal C_{H_{\mathrm{st}}k}(f)
=\mathcal C_k((\delta_{2,s}+D_s)f).
\tag{24}
\]
The first formula is the vanishing of the full \(N_s(fk)\) residue. Apply the full \(H_s(fk)\) residue identity and then the first formula to obtain the second.

Consequently the path commutators (20) have the additional fused returns
\[
\boxed{
\begin{aligned}
\mathcal E_{\mathsf d}
&=\mathcal C_k((D_\rho+D_s)H_{\rho,t})
=\mathcal C_k(-P(s/t)),\\
\mathcal E_{\mathsf h}
&=\mathcal C_k((\delta_{2,\rho}-\delta_{2,s}-D_s)H_{\rho,t})
=\mathcal C_k\!\left(-\frac{t^2s}{(s-t)^3}\right).
\end{aligned}
}
\tag{25}
\]
With background \(G\), retain \(G\mathcal E_{\mathsf d}\) and
\(G\mathcal E_{\mathsf h}+(D_\rho G)\mathcal E_{\mathsf d}\), as dictated by (21). These are actual state-valued currents. For example the \(\epsilon Tu_\omega\) coefficient in \(\mathcal E_{\mathsf d}\) is
\[
\delta_{2,s}P(s/t)=\frac{ts^2(s+2t)}{(s-t)^4}\ne0.
\tag{26}
\]
Thus the coefficient-path map (22), without these collision corrections, is not promoted to a map on the entire collision diagram.

The two finite path-commutator parents used here are (20) with the spectator and retained factors \(G=H_{\rho,t}(y)H_{\rho,t}(z)\), and labels \((e,e,k,\epsilon u_\omega)\). Use the same path orientation as \(\widehat{\mathcal B}_k\). For the second parent the extra \((D_\rho G)S_{\mathsf d}\) is included. Their marked, fused and paired node faces are all retained. The positive fused states in (23) have zero vacuum correlation; the scalar fused coefficients have poles only at \(\rho,t\) and vanish at the two nodes. Their total marked residue is zero. The same is true of the actual main and auxiliary creation correlations, for either moving marker orientation and for a root marker. Their scalar-spectator faces retain a factor \(d\).

This supplies the finite collision test for the new source correction. It records the nonzero chain return as well as its zero contour value.

## Specified family carrier

Call the following actual native family carrier \(\mathcal N_0\). Its finite geometric generators are the natural root-dependent families of the corrected root diagram \(\mathscr R,\mathcal Q,T_{\mathrm{old}}\), the three parents (11), the coefficient-position paths and sources (16)–(20), and the two path-commutator parents specified after (26). Include all their actual marked, fused and paired node faces. Attach the original main coefficient resolution and the independent root and moving ordinary/distribution bars with their actual module actions. Close under those operators, those face maps, and \(R_t\)-linear combinations.

For the coefficient-path subsystem, its scalar-spectator copies mean at most two retained \(e\)-spectators, with backgrounds \(1\), \(H_{\rho,t}(y)\), or \(\widehat K(\rho;x,y,t)\), and their stated operator orbits. These backgrounds are independent of the inserted path variable. No further non-scalar product of the source bar map (22) is adjoined beyond the two explicit parents after (26). Formula (21) is a product identity, not permission to add every background.

Here \(R_t\) is the fixed external coefficient ring: its \(t\) is held fixed by \(D_\rho\). The objects are actual rational families, or their formal germs at \(\rho=1\), and their root jets remain data. Families are not identified merely because their specializations agree. The stated natural lift of each geometric generator is part of the definition; arbitrary root-coordinate multiplication is not an additional closure operation. “Finite” refers to the displayed geometric generators, not to the number of unary descendants.

This formulation preserves all actual state and kernel relations among the families themselves. Specialization gives the old moving-unary values on the original displayed generators and faces. It does not claim that the root action descends to the image of specialization after forgetting those family data.

Let
\[
\widetilde{\mathscr D}_r=\mathscr H_0\otimes
\mathscr H_1\otimes\cdots\otimes\mathscr H_r,
\qquad
\widetilde{\mathscr P}_r=R_t[\mathsf d_0,\ldots,\mathsf d_r],
\]
where \(\mathscr H=R_t[\mathsf d,\mathsf h]/(\mathsf d^2-\mathsf d-2\mathsf h)\).
On target unary degree one and field degree three define
\[
\boxed{
\Psi_0(a[\xi])
=\left.\Lambda_\rho(a)\right|_{\rho=1}
\chi(\xi)\pmod2,\qquad
\chi(\mathsf h_i)=1,\quad
\chi(\mathsf d_i)=0\quad(0\le i\le3).
}
\tag{27}
\]
Extend \(\chi\) as the augmentation derivation. Values on the shifted ordinary source, positive coefficient-resolution degree, and all other total-degree-four components are zero.

On the scalar-spectator copies of the source paths, the new corrections have zero value: positive free path labels have zero vacuum correlation, while a scalar label has the total marked residue of \(H\) or its root derivatives, which is zero. The non-scalar copies explicitly included in the carrier have the zero values proved after (26). Thus zero source values here follow from actual currents and correlations.

## Incoming boundary test

The root-dependent base faces have contour values zero or one by (13)–(15) and (25). In this \(R_t\)-module, (14) therefore kills their positive root-action orbits; moving unary images are killed by residues. This proves augmentation-linearity for every action in the specified carrier.

The independent root one-bar parent has all its residue faces:
\[
\mathsf u_0(A)=(A[\mathsf h_0],-H_0A),
\qquad
\partial_{\mathrm{col}}\mathsf u_0(A)
=\mathsf u_0(\partial_{\mathrm{col}}A).
\tag{28}
\]
The root factor is retained by (9). For \(A=\widehat{\mathcal A},\widehat{\mathcal A}_*,\widehat{\mathcal B}_k\), and for the two parents after (26), each three-field face has zero value under (27), including the actual spectator-diagonal face of \(\widehat{\mathcal A}_*\). Hence every root one-bar incoming boundary on these parents is killed. The same assertion holds for both moving marker orientations.

Mixed bars impose additional conditions, which are also checked. For example,
\[
b\bigl(a[\mathsf h_0|\mathsf h_i]
-a[\mathsf h_i|\mathsf h_0]\bigr)
=(H_0a)[\mathsf h_i]-(H_i a)[\mathsf h_0],
\tag{29}
\]
and both terms have zero value by (14) and moving integration by parts. The bars with \(\mathsf d_0,\mathsf h_i\), with \(\mathsf h_0,\mathsf d_i\), and with two root entries are killed by the same augmentation-linearity and the augmentation derivation law. This includes multiplication faces, not only scalar root derivatives.

An explicit cone test retaining the ordinary source is
\[
\mathsf s_{0i}(a)=
\left(
a[\mathsf d_0|\mathsf h_i]-a[\mathsf h_i|\mathsf d_0],
(H_i a)[\mathsf d_0]
\right),
\]
\[
\boxed{
\partial_{\mathrm u}\mathsf s_{0i}(a)=\mathsf u_i(N_0a).
}
\tag{30}
\]
Commutation of the actual root and moving operators proves the identity. Its source entry is essential to the equality, although (27) evaluates that entry to zero. Formula (14) makes the right side have zero value on this carrier. Coefficient-resolution incoming faces are killed by the actual factorization through \(U/C\); no free integrated or auxiliary \(C\)-chain is removed.

These checks cover all incoming terms at the cochain degree: four-field one-bars from the listed geometric parents, three-field two-bars from their full module orbit, ordinary-source inclusions, and coefficient-resolution terms. Additional parent kernels or state replacements are not being quantified over.

It follows that (27) is a cocycle on the specified native family carrier. The old literal relation lifts to these families and gives
\[
\Psi_0(\Omega)=1,\qquad
\partial\mathsf k_3(\widehat{\mathscr R})=2\Omega,
\qquad
\boxed{\operatorname{Ann}_{R_t}[\Omega]=2R_t}
\tag{31}
\]
in precisely \(\mathcal N_0\).

## Root multiplier limit

The family restriction is substantive. If arbitrary root-coordinate multiples are added while keeping the evaluation formula (27), let \(a=\rho\widehat{\mathscr R}\). Its actual normalized period is \(\Lambda_\rho(a)=\rho\), so
\[
\left.\Lambda_\rho(N_0a)\right|_{\rho=1}=1.
\]
The genuine mixed-bar parent (30), with \(i=3\), then has
\[
\boxed{\Psi_0(\partial\mathsf s_{03}(\rho\widehat{\mathscr R}))=1.}
\tag{32}
\]
Its collision output has field degree two and contributes zero to this degree-four cochain; the ordinary source has been retained in (30). This is an actual incoming-bar failure of the proposed evaluation formula on that larger carrier.

Equation (32) does not exclude every differently defined \(\Omega\)-normalized cochain on a larger root-family module. It excludes enlarging this formula by arbitrary root-coordinate multiplication. In particular no unrestricted coefficient-root function theorem follows from (31).

## Actual root annular period

There is a further positive extension for the actual rational families. Put
\[
B=R_t[\rho,\rho^{-1},(t-\rho)^{-1}].
\]
The expansion at the root node is integral:
\[
\boxed{
B\hookrightarrow R_t((\rho)),\qquad
\frac1{t-\rho}
=t^{-1}\sum_{j\ge0}(\rho/t)^j.
}
\tag{33}
\]
Only the already invertible element \(t\) is used. A rational element of \(B\) has a finite negative Laurent tail, so its constant term is well defined. Higher denominator powers use integral binomial coefficients. This is a specified expansion of rational families, not a continuation operation on arbitrary formal germs at \(\rho=1\).

Let \(\mathcal N_{\mathrm{ann}}\) be the actual \(B\)-span of the family modules in \(\mathcal N_0\), with the same geometric parents and all their literal faces, coefficient resolutions and sources. Keep the independent unary bars over \(R_t\). The root action has the full rules
\[
\begin{aligned}
N_0(\alpha a)&=(D_\rho\alpha)a+\alpha N_0a,\\
H_0(\alpha a)&=(\delta_{2,\rho}\alpha)a
+(D_\rho\alpha)N_0a+\alpha H_0a.
\end{aligned}
\tag{34}
\]
The ring \(B\) is stable under these integral Hasse operations. The moving operators commute with \(\alpha\in B\), and every actual collision, marked and paired moving-node face factors \(\alpha\) through unchanged. Thus these actual modules are closed under the stated differential; no new geometric incoming parent has been inserted.

Define the root period only after the original ordered operations: first the two \(z\)-marked residues, then the two \(y\)-marked residues, then \(\operatorname{CT}_x\), and finally (33). Put
\[
\boxed{
\Psi_{\mathrm{ann}}(a[\xi])
=\operatorname{CT}_\rho\Lambda_\rho(a)\,\chi(\xi)
\pmod2,
\qquad
\operatorname{CT}_\rho\Lambda_\rho(a)
=\operatorname{Res}_{\rho=0}
\Lambda_\rho(a)\frac{d\rho}{\rho}.
}
\tag{35}
\]
The support and zero source values are the same as in (27). The residue order is part of the definition and is not interchanged at diagonal intersections. On this carrier \(\Lambda_\rho(a)\) lies in \(B/2B\); (33) defines its constant term equally before or after reduction.

For an integral Laurent series \(\sum_n a_n\rho^n\),
\[
\operatorname{CT}_\rho D_\rho\!\left(\sum_n a_n\rho^n\right)=0,
\qquad
\operatorname{CT}_\rho\delta_{2,\rho}\!\left(\sum_n a_n\rho^n\right)=0,
\tag{36}
\]
since the constant-term multipliers are \(0\) and \(\binom02=0\). Equations (14) and (36) prove root augmentation-linearity on the full stated \(B\)-span, not just on constant-period families. Moving augmentation-linearity is unchanged. All mixed bars, including (30), are therefore killed. The displayed four-field face periods remain zero after multiplication by \(B\); coefficient-resolution and ordinary-source faces retain their zero values.

The source correction also retains its derivative term:
\[
\boxed{
S_{\mathsf h}(\alpha a)
=\alpha S_{\mathsf h}(a)
+(D_\rho\alpha)S_{\mathsf d}(a).
}
\tag{37}
\]
The actual path and fused periods of both terms are zero on the specified finite source parents. The coefficient-path map (22) therefore extends with its original scope and its full background rule; no complete non-scalar collision bar map is inferred.

It follows that (35) is a cocycle on \(\mathcal N_{\mathrm{ann}}\). It restricts to \(\Psi_0\) on \(\mathcal N_0\), whose periods are independent of \(\rho\). In particular
\[
\boxed{
\Psi_{\mathrm{ann}}(\Omega)=1,\qquad
\Psi_{\mathrm{ann}}
\bigl(\partial\mathsf s_{03}(\rho\widehat{\mathscr R})\bigr)=0,
\qquad
\operatorname{Ann}_{R_t}[\Omega]=2R_t
\ \text{in }\mathcal N_{\mathrm{ann}}.
}
\tag{38}
\]
The second equality uses \(\operatorname{CT}_\rho(\rho)=0\); it repairs (32) by changing the root-period operation. The last equality uses the retained boundary for \(2\Omega\). This is an \(R_t\)-linear result. Multiplication by a general element of \(B\) does not commute with the root unary differential, and the constant-term functional is not \(B\)-linear, so no \(B\)-annihilator statement is made.

No new paired-root-node face is needed to define this functional on the existing family complex. It is a chosen local coefficient-root annular period. If the root is later made a new geometric moving input, or its two node branches are attached by additional cyclic or sewing faces, those are additional incoming conditions. For example the period of \(\Omega\) is \(d\rho/\rho\), with residues \(+1\) at zero and \(-1\) at infinity; the present choice does not prove compatibility with a future relation pairing those two root branches. Thus (35) is a genuine iterated rational residue, while full root-node, cyclic and sewing closure remains unproved.

## Retained source and scope

The source bar map (22) preserves the actual \(C\)-component of the original root Tor, its path correction in (17), and the ordinary/distribution comparison. The constant unary chains still satisfy \(\partial_{\mathrm u}\mathsf k=-2\mathsf u\), with the modulo-four representative \(2\mathsf k\). Neither Tor resolution is contracted.

The original source identities remain
\[
b\mathscr R=d\mathcal Q-iT_{\mathrm{old}},
\qquad
\partial c=du-z,
\qquad z\ \text{retained}.
\]
Before diagonal reduction the actual root-inclusive relation is still
\[
\mathsf u_0+\sum_i\mathsf u_i-\mathsf u_{\mathrm{tot}}
=-\partial_{\mathrm u}\mathsf t_q.
\tag{39}
\]
At field degree three, (27) evaluates the total marker to \(4=0\pmod2\). This is a cochain value, not a deletion of the total-distribution chain or its ordinary mixed-bar correction.

The companion [derived native unit position](derived-native-unit-position.md) gives a stronger obstruction for a different enlargement: allowing the genuine first scalar input \(d/2\) outside \(I_0=dR\) yields an actual ambient chain whose boundary is \(\Omega\). The present construction keeps the native input lattice and does not cross that unit-position comparison. Its first-slot replacements are compatible with the stated \(\mathcal N_0\): the additional path-commutator parents have first label \(e\) and kernels independent of that first coordinate, so their actual replacements retain the same path and fused formulas. The shifted native cocycle can therefore be used in that separate derived comparison without asserting an ambient cocycle. The companion also retains the identical original old source on both sides of that relative comparison; this does not require the present cocycle to extend to the absolute old-source cone.

The new positive result is the actual independent-root extension (3), its absorption covariance (8), the source bar map (22) on its stated coefficient-path domain, the finite root/mixed-bar cocycle (27), and its annular extension (35) through the rational multiplier ring \(B\). The first non-scalar source defect is the retained state-valued return (25). Arbitrary formal root germs, arbitrary geometric parents, new paired-root-node faces, a complete collision extension of (22), native cyclic rotation, extension to the absolute original-old-source cone and survival of \(\Omega\) there, and positive sewing remain outside the theorem.

Eight new rational frame/path identities, including (5), (12), and the scalar kernels in (25), were checked exactly. The bar-map and mixed-bar identities are the displayed algebraic derivations; no unchanged certificate or family scan was rerun.
