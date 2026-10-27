# Source coherence at the higher root

Research date: 2026-10-27. Batch 44 began from synchronized commit 6566892; the [entry](../ENTRY.md) was reread in full and the current next step inspected. The same chosen unary lift now extends the corrected scalar \(R\)-boundary and its main \(C\)-resolution by an explicit finite chain map. The next stress/dual parent has a full nonvacuum fused face with new derivatives of the first kernel. Its actual re-root and three-field \(C\)-cell give the next coherence of that lift.

There is also an unscaled result on the original relation labels. The standing inclusion \(C\subset dU\subset2U\) supplies a genuine free half-state for every \(c\in C\). It gives an actual primitive for the unscaled last-stress rotation corner, and refines the same lift on the displayed higher face diagram. No division by two on arbitrary \(U\), moving-unit identification, or replacement of the original selected source is used.

## Carrier and the actual half-state

Retain the actual lattices and scalar branch of [current descent](bubble-current-descent.md#scope) and [the old scalar source](nodal-old-scalar-period.md#the-original-old-source):
\[
A\subseteq L=L^\#\subseteq U=A^\#,\qquad
C=L\cap\nu^{-1}U,\qquad I=A\cap\nu^{-1}U,
\]
\[
\nu=\frac{\eta}{d},\quad \eta\in R^\times,\quad
I_0=C_0=dR\mathbf1,\quad U_0=R\mathbf1,\quad d\in2R.
\]
Here \(R\) is the standing coefficient DVR and \(d\) is a nonunit. Thus \(\nu^{-1}U=dU\), since the unit \(\eta^{-1}\) preserves \(U\). The actual \(R\)-linear map
\[
\boxed{
\mathfrak h:C\longrightarrow U,\qquad
\mathfrak h(c)=\frac d2\,\eta^{-1}(\nu c),\qquad
2\mathfrak h(c)=c
}
\tag{1}
\]
is integral: \(\nu c\in U\) by the definition of \(C\). Its value need not lie in \(C\). This is not a saturation of \(C\), and it does not define \(1/2\) on all of \(U\). Both lattices are torsion-free inside the rational state space, so (1) is the unique free half-state of \(c\). It commutes with every actual ordinary mode and divided coordinate operator on \(C\).

Work at \(Q=0\) on the separated-mark chart over the standing \(R_t\), retaining the root coordinate \(\rho\). Use only the rational state/kernel families displayed below, their literal faces and coefficient-resolution terms, and their indicated ordinary and Hasse operator orbits. No closure under arbitrary punctured-root multipliers is imposed. Integrated and auxiliary dual labels remain free in \(U\); the main dual label retains \(C\to U\to M=U/C\).

Use the field, unary, coefficient order from [the first rotation correction](native-unary-source-rotation.md):
\[
\partial=b+(-1)^r\partial_{\mathrm u}
+(-1)^{r+p}\delta_C,\qquad
u_i(a)=(a[h_i],-H_i a),
\]
\[
k_i(a)=\bigl(a[d_i|d_i],((1-N_i)a)[d_i]\bigr),
\qquad
B_r(a)=(-1)^{r+1}\frac d2\,k_i(a).
\tag{2}
\]
The direction \(i\) is always specified. A face removing that marked direction augments the whole unary factor, including the ordinary source. A retained face acts on both entries. The identity \(\partial_{\mathrm u}k_i=-2u_i\) is unchanged.

## The corrected kernel and the next full collision

Put
\[
\begin{aligned}
k_\rho(x,y)&=Z(x/y)-Z(x/\rho)+Z(y/\rho),\\
L_\rho(y,z)&=Z(y/z)-Z(y/t)+Z(z/\rho)-Z(t/\rho),\\
H_{z,t}(s)&=Z(s/t)-Z(s/z),\qquad Z(s)=\frac{s}{s-1}.
\end{aligned}
\tag{3}
\]
Thus \(k_\rho=\widehat K+\alpha\), where \(\alpha=Z(t/\rho)\). The required \(\widetilde R=R+\alpha S\) and \(\widetilde T=T_{\mathrm{old}}+\alpha T_{\mathrm{flat}}\) remain literal chains. Three identities control the re-rooted faces:
\[
\boxed{
k_\rho(x,y)=k_y(\rho,x),\qquad
k_z(x,y)-k_t(x,y)=L_x(y,z),\qquad
k_\rho(x,z)-k_\rho(x,t)=L_\rho(x,z).
}
\tag{4}
\]
The first identity is the actual three-position cyclic kernel identity. It does not supply a cyclic map of state labels by itself.

Let \(e=d\mathbf1\), let the standing \(\omega\in I_2\) be allowed, and take \(c\in C_h\). If only \(\lambda\omega\in I\) is supplied, every term containing this one ordinary stress field is multiplied by \(\lambda\). The next actual parent is
\[
\boxed{
R_c^\omega=
(e_x,\omega_y,\epsilon c_z;
\mathbf1_\rho,\mathbf1_t;
k_\rho(x,y)L_\rho(y,z)).
}
\tag{5}
\]
The current frames are \(dx/x\), \(y^2\,dy/y\), and \(z^h\,dz/z\), with their stated scalar or state labels. There is an actual adjacent pole \(y=z\).

Write \(D_z=z\partial_z\), \(\delta_j=z^j\partial_z^{[j]}\), \(p=Z(z/t)\), \(a=Z(z/\rho)-Z(t/\rho)\), and
\[
C_{-1}=1,\quad C_0=A_0=2-p+a,\quad
C_1=A_1=1-(D_z+1)p+a,\quad
C_j=-\beta_j=-(\delta_j+\delta_{j-1})p\quad(j\ge2).
\]
For \(k=k_\rho(x,z)\), define the complete convolution
\[
\boxed{\Phi_n(k)=\sum_{\ell=0}^{n+1}\delta_\ell k\,C_{n-\ell},
\qquad -1\le n\le h+1.}
\tag{6}
\]
At \(y=z(1+q)\), the exact product of the current frame and kernel is
\[
(1+q)k_\rho(x,z(1+q))L_\rho(z(1+q),z)
=\sum_{n\ge-1}\Phi_n(k)q^n.
\]
Thus the entire fused face is
\[
\boxed{
F_c^k=\sum_{n=-1}^{h+1}
(e_x,\epsilon\omega_n c_z;
\mathbf1_\rho,\mathbf1_t;\Phi_n(k)).
}
\tag{7}
\]
Every output frame and state remains. Its first three coefficients are
\[
\Phi_{-1}=k,\qquad
\Phi_0=kA_0+D_zk,\qquad
\Phi_1=kA_1+(D_zk)A_0+\delta_2k.
\]
Consequently \(F_c^k\) is not \(k\) times the earlier collapsed current. At \(c=\omega\), the four states are \(\omega_{-1}\omega,T\omega,2\omega,\kappa\mathbf1\), with \(\kappa=12n\), and
\[
\Phi_3(k)=
-k\beta_3-(D_zk)\beta_2+\delta_2k\,A_1+\delta_3k\,A_0+\delta_4k.
\tag{8}
\]
The weight-four normal product and the derivatives through \(\delta_4k\) are retained. No \(\kappa\)-normalization or vacuum projection replaces them.

Define
\[
A_c^R=(e_x,\epsilon c_z;\mathbf1_\rho,\omega_t;k_\rho(x,t)),
\qquad
T_c^\omega=(e_x,\omega_y;\epsilon c_\rho,\mathbf1_t;k_\rho(x,y)).
\]
The main label of \(T_c^\omega\) remains in the free resolution. The full ordered face table is:

| Face of \(R_c^\omega\) | Actual output |
| --- | --- |
| First main \(x=\rho\) | \(+dP_c\), for the preceding \((\omega,\epsilon c;L)\) parent |
| First adjacent collision \(x=y\) | \(-dP_c\) |
| Middle main \(y=\rho\) | \(0\): the pole of \(k_\rho\) is cancelled by the zero of \(L_\rho\) |
| Middle auxiliary \(y=t\) | \(-A_c^R\) |
| Second adjacent collision \(y=z\) | \(+F_c^k\), with every term of (7) |
| Last main \(z=\rho\) | \(-T_c^\omega\) |
| Last auxiliary and nonadjacent scalar face | \(0\) |

Therefore
\[
\boxed{bR_c^\omega=F_c^k-A_c^R-T_c^\omega.}
\tag{9}
\]
The paired node representatives remain. The corrected first kernel has equal scalar branch values. Positive moving states have zero node-vacuum output; scalar inputs retain their two opposite branch actions. A scalar fused output in (7) has only derivatives in its kernel and vanishes at both moving-node branches. No individual free current is discarded.

## The higher main resolution has a full endpoint

The first-main and collision faces of \(T_c^\omega\) cancel. To compute its second-main face, put
\[
b_j(x,\rho)=\left.\delta_{j,y}Z(x/y)\right|_{y=\rho}.
\]
The expansion is
\[
k_\rho(x,\rho(1+q))=q^{-1}+1+\sum_{j\ge1}b_jq^j.
\]
Multiplication by the stress frame \(1+q\) gives
\[
\boxed{
N_c=
J_e(1;\epsilon\omega_{-1}c)
+2J_e(1;\epsilon Tc)
+J_e(1+b_1;\epsilon L_0c)
+\sum_{j=2}^{h+1}J_e(b_j+b_{j-1};\epsilon\omega_jc),
\qquad bT_c^\omega=N_c.
}
\tag{10}
\]
The second argument is the main coefficient at \(\rho\), with its own frame. Every state lies in \(C\). In particular \(T_c^\omega\) is not treated as a closed main-quotient zero.

Let \(\Gamma_T(c)\) be this same two-field chain with main \(c\) in \(C\)-degree one. In \(D_Y=b+(-1)^r\delta_C\),
\[
D_Y\Gamma_T(c)=N_C+T_c^\omega,\qquad
D_YN_C=-N_c,
\]
\[
\boxed{
\widehat R_c^\omega=R_c^\omega+\Gamma_T(c),\qquad
D_Y\widehat R_c^\omega=F_c^k-A_c^R+N_C.
}
\tag{11}
\]
Here \(N_C\) is precisely (10) in resolution degree one. Its field boundary is zero: at \(x=\rho(1+v)\), each \(b_j\,dx/x\), \(j\ge1\), has pure pole \(v^{-j-1}dv\) and hence zero scalar-current residue; the constant terms retain their opposite node actions. This lower \(C\)-term remains.

The chosen shifted source in convention (2) is
\[
\Sigma_d(a)=(-1)^r(0,da),\qquad
\partial\Sigma_d(a)=(da,0)-\Sigma_d(D_Ya).
\]
The factor \((-1)^r\) converts the unary-first convention of [the first collision lift](source-lift-collision.md). Applying it to the actual higher parents gives
\[
\begin{aligned}
\partial\Sigma_d(R_c^\omega)
&=(dR_c^\omega,0)-\Sigma_d(F_c^k)
+\Sigma_d(A_c^R)+\Sigma_d(T_c^\omega),\\
\partial\bigl(\Sigma_d(R_c^\omega)+\Sigma_d(\Gamma_T(c))\bigr)
&=(d\widehat R_c^\omega,0)-\Sigma_d(F_c^k)
+\Sigma_d(A_c^R)-\Sigma_d(N_C).
\end{aligned}
\tag{12}
\]
The target, full collapsed state, nonconstant auxiliary kernel, and actual main resolution are all retained. These are unary-source entries of this specified extended diagram, not additions to the original old \(I\)-current source.

## The literal higher re-root

Re-root (5) at its last dual position:
\[
\boxed{
V_{R,c}^\omega=
(\mathbf1_\rho,e_x,\omega_y;
\epsilon c_z,\mathbf1_t;
k_\rho(x,y)[H_{z,t}(\rho)-H_{z,t}(y)]).
}
\tag{13}
\]
The old root vacuum is now the marked moving unit in direction \(1\), on the ambient side of the original unit-position comparison. The new main coefficient retains its \(z^hc\) frame.

Let \(V_c^\omega=(\mathbf1_\rho,\omega_y;\epsilon c_z;L_\rho(y,z))\) be the preceding two-field re-root. Let \(M_c^k\) be the entire expression (7) placed at the new main coefficient \(z\), with remaining moving states \((\mathbf1_\rho,e_x)\). Let \(A_c^k\) have those same moving states, main \(\epsilon c_z\), auxiliary \(\omega_t\), and kernel \(k_\rho(x,t)\).

The three faces removing the unit marker are
\[
+(e_x,\omega_y;\epsilon c_z;k_z(x,y)),\quad
-(e_x,\omega_y;\epsilon c_z;k_t(x,y)),\quad
-(e_x,\omega_y;\epsilon c_z;L_x(y,z)).
\]
They cancel by (4), and each augments to zero on \(u_1,k_1\). The nonadjacent \(\rho=y\) face is regular because the pole of \(k_\rho\) is multiplied by the zero of the second factor. The retained faces are:

| Face of \(V_{R,c}^\omega\) | Actual output |
| --- | --- |
| Scalar/stress collision \(x=y\) | \(+dV_c^\omega\) |
| Last main \(y=z\) | \(-M_c^k\) |
| Last auxiliary \(y=t\) | \(+A_c^k\) |

Thus
\[
\boxed{
bV_{R,c}^\omega=dV_c^\omega-M_c^k+A_c^k,\qquad
\partial u_1(V_{R,c}^\omega)
=d\,u_1(V_c^\omega)-u_1(M_c^k)+u_1(A_c^k).
}
\tag{14}
\]
This is a full-state identity before projecting any coefficient \(dc\) to \(M\).

At both nodes of the moving unit coordinate, the kernel value is \(-Z(x/y)H_{z,t}(y)\). Its \(\rho\)-derivatives have zero branch values. The unit-marker paired actions therefore cancel with their original orientations. No new root-node theorem for every positive main coefficient is inferred.

## The mixed ordinary source is nonzero

Put \(f_1=D_\rho L_\rho\), \(f_2=\delta_{2,\rho}L_\rho\), as in the preceding record. The ordinary source of (13) is
\[
-H_1(k_\rho L_\rho)
=-\bigl((\delta_{2,\rho}k_\rho)L_\rho
+(D_\rho k_\rho)(D_\rho L_\rho)
+k_\rho\delta_{2,\rho}L_\rho\bigr).
\tag{15}
\]
With \(\delta_j=0\) for \(j<0\), the exact second-main source coefficient for the \(n\)-th state is
\[
\boxed{
\delta_{2,\rho}\Phi_n(k)=
\Phi_n(\delta_{2,\rho}k)
+f_1(\delta_nD_\rho k+\delta_{n-1}D_\rho k)
+f_2(\delta_nk+\delta_{n-1}k).
}
\tag{16}
\]
The source of \(u_1(M_c^k)\) is the negative of this expression on each coefficient state. It retains the crossed derivatives, the normal product and every lower state.

The auxiliary source is also nonzero:
\[
-H_1A_c^k
=-J_{\mathbf1,e}
(\delta_{2,\rho}k_\rho(x,t);\epsilon c_z,\omega_t),
\]
\[
\delta_{2,\rho}k_\rho(x,t)
=-\frac{\rho^2x}{(x-\rho)^3}
+\frac{\rho^2t}{(t-\rho)^3}.
\tag{17}
\]
It cannot be replaced by the zero source of the first overlap's constant-kernel auxiliary face.

For the unrotated parent, \(H_0R_c^\omega\) has the same three product-rule summands before the overall source minus sign in (15). Its last-main residue is the negative of the full root action on \(T_c^\omega\), with the three kernel/main-state pairs
\[
(\delta_{2,\rho}k_\rho,c),\qquad
(D_\rho k_\rho,Kc),\qquad
(k_\rho,H_{\mathrm{st}}c),
\quad K=T+L_0,\quad
H_{\mathrm{st}}=T^{[2]}+TL_0+\binom{L_0}{2}.
\tag{18}
\]
These arise from the simple, double and triple main poles. The actual ordinary source \(-H_0R_c^\omega\) has the opposite last-main sign. No nonvacuum main state is omitted.

## The next \(C\)-cell and the same \(k\)-lift

Let \(W_{R,c}\) be (13) with main \(c\) in resolution degree one, and let \(V_C,M_C^k,A_C^k\) be its retained faces in that degree. Then
\[
D_YW_{R,c}=dV_C-M_C^k+A_C^k-V_{R,c}^\omega,
\]
\[
\partial u_1(W_{R,c})
=d\,u_1(V_C)-u_1(M_C^k)+u_1(A_C^k)
+u_1(V_{R,c}^\omega).
\tag{19}
\]
The coefficient sign differs from that of the preceding two-field \(W_c\). The same chosen lift gives
\[
\boxed{
\begin{aligned}
\partial B_3(V_{R,c}^\omega)
&=d\,u_1(V_{R,c}^\omega)-dB_2(V_c^\omega)
+B_2(M_c^k)-B_2(A_c^k),\\
\partial B_3(W_{R,c})
&=d\,u_1(W_{R,c})-dB_2(V_C)
+B_2(M_C^k)-B_2(A_C^k)-B_3(V_{R,c}^\omega).
\end{aligned}}
\tag{20}
\]
Here \(B_3=(d/2)k_1\), with ordinary source
\[
\frac d2\,((1-D_\rho)(k_\rho L_\rho))[d_1].
\]
It keeps the actual three moving states and the original main \(C\)-label on \(W_{R,c}\). The mixed and auxiliary returns are those in (15)–(18). The same cell also has
\[
\partial\Sigma_d(W_{R,c})
=(dW_{R,c},0)-d\Sigma_d(V_C)
+\Sigma_d(M_C^k)-\Sigma_d(A_C^k)
+\Sigma_d(V_{R,c}^\omega).
\tag{21}
\]

## A finite map for the complete scalar higher root

Replace the ordinary \(\omega\) by \(e\), and allow any free \(w\in U\). Denote the corrected unrotated families by \(\widetilde R_w,\mathcal Q_w,\widetilde T_w,E_w\), with
\[
b\widetilde R_w=d\mathcal Q_w-\widetilde T_w,\qquad
b\widetilde T_w=dE_w,\qquad b\mathcal Q_w=E_w.
\]
Let \(V_w,V_{R,w}\) be the literal two- and three-field re-rooted charts. On free \(U\), their last retained faces satisfy
\[
\boxed{
M_w^k-A_w^k=d\,V_w,\qquad
\partial u_1(V_{R,w})=0.
}
\tag{22}
\]
Their scalar coefficient placements agree by multiplication by \(d\), and their kernel difference is (4). The identity also holds on the ordinary sources. It uses neither \(d\bar w=0\) nor a scalar-weight assumption on \(w\). Dropping a last face would incorrectly give boundary \(d\,u_1(V_w)\).

Rotate the old two-field term at its last moving state. Its image is \(d\,u_1(T_w^{\mathrm{base}})\), where
\[
\boxed{
T_w^{\mathrm{base}}=
(\epsilon w_\rho,e_x;\mathbf1_y,\mathbf1_t;k_y(\rho,x)).
}
\tag{23}
\]
All its moving labels are native. Its first-main, diagonal and second-main outputs are \(E_w,-dK_w,+dK_w\), where \(K_w=J_{\epsilon w}(1)\). The first two remove the marker; the last retains it. Hence
\[
\partial u_1(T_w^{\mathrm{base}})=d\,u_1(K_w).
\]
Its ordinary source is the negative of the three terms with kernel/state pairs
\[
(\delta_{2,\rho}k_y,w),\qquad
(D_\rho k_y,Kw),\qquad
(k_y,H_{\mathrm{st}}w).
\]
The retained second-main source is \(-dK_{H_{\mathrm{st}}w}\). Thus positive-weight \(w\) keeps its full state action.

Retain \(B_w=(d/2)k_1(K_w)\), and define
\[
H_w=\frac d2\,k_1(T_w^{\mathrm{base}}),\qquad
B_2(V_w)=-\frac d2\,k_1(V_w).
\]
Their actual boundaries are
\[
\boxed{
\partial H_w=-d\,u_1(T_w^{\mathrm{base}})+dB_w,\qquad
\partial B_2(V_w)=d\,u_1(V_w).
}
\tag{24}
\]
Both corrections are needed because the raw higher re-root (22) is closed.

Let \(e(w),q(w),t(w),r(w)\) be the root-marked original \(E,\mathcal Q,\widetilde T,\widetilde R\) entries. Let \(c_E(c),c_T(c)\) be their original main \(C\)-resolution entries. Their nonzero boundaries are
\[
\partial q=e,\quad\partial t=de,\quad\partial r=dq-t,\qquad
\partial c_E(c)=e(c),\quad
\partial c_T(c)=d\,c_E(c)-t(c).
\]
The same chosen lift extends to:

| Original entry | Actual image under \(\mathcal T\) |
| --- | --- |
| \(e(w)\) | \(d\,u_1(K_w)\) |
| \(q(w)\) | \(u_1(V_w)+B_w\) |
| \(t(w)\) | \(d\,u_1(T_w^{\mathrm{base}})\) |
| \(r(w)\) | \(u_1(V_{R,w})+B_2(V_w)+H_w\) |
| \(c_E(c)\) | \(B_c\) |
| \(c_T(c)\) | \(H_c\) |

Equations (22)–(24) prove every boundary equation directly, including
\[
\boxed{
\partial\mathcal T r=d\,\mathcal T q-\mathcal T t,\qquad
\partial\mathcal T c_T=d\,\mathcal T c_E-\mathcal T t(c).
}
\tag{25}
\]
This map is linear on the original free lattices. Its ordinary sources are the displayed \(u_1,k_1\) entries. Neither Tor layer is quotiented out.

For a further literal coherence, let \(V_c^C,V_{R,c}^C\) be the scalar charts with main \(c\) in \(C\)-degree one. Their field faces cancel as in (22), and
\[
\partial u_1(V_{R,c}^C)=u_1(V_{R,c}),\qquad
\partial B_2(V_c^C)=d\,u_1(V_c^C)+B_2(V_c).
\]
Thus the higher \(C\)-cycle has the actual primitive
\[
\boxed{
\partial\bigl(u_1(V_{R,c}^C)+B_2(V_c^C)\bigr)
=u_1(V_{R,c})+B_2(V_c)+d\,u_1(V_c^C).
}
\tag{26}
\]
The right side compares \(r(c)-c_T(c)\) with \(d\) times the preceding \(q(c)-c_E(c)\) correction. The free integrated relation and original main resolution remain.

## The last-stress rotation is unscaled

For \(T_c^\omega\), rotation at its last moving state gives the native configuration
\[
\boxed{
\tau T_c^\omega=
(\epsilon c_\rho,e_x;\omega_y,\mathbf1_t;k_y(\rho,x)),
\qquad
R'_c=J_{\epsilon c}(1;\omega_y,\mathbf1_t).
}
\tag{27}
\]
The root change itself supplies no factor \(d\): its new main state is \(\omega\). Any use of \(c\in dU\) must come from the actual lattice inclusion (1). The scalar \(e\) has not been moved to the root by choosing a different cyclic power.

The first-main face retains the full right field. Put
\[
c_n^{\mathrm R}\omega
=[q^{-n-1}]\,e^{qT}Y_U(\omega,-q)c
=\sum_{m=0}^{h+1-n}(-1)^{n+m+1}T^{[m]}\omega_{n+m}c
\quad(n\ge-1).
\]
Since
\[
k_y(y(1+q),x)
=-q^{-1}+\sum_{\ell\ge1}\delta_{\ell,y}Z(y/x)q^\ell,
\]
the entire oriented first-main output is
\[
\boxed{
J_e(1;\epsilon c_{-1}^{\mathrm R}\omega)
+\sum_{n=0}^{h+1}J_e\!\left(
\binom{h-1}{n+1}
-\sum_{\ell=1}^{n}\binom{h-1}{n-\ell}\delta_{\ell,y}Z(y/x);
\epsilon c_n^{\mathrm R}\omega\right).
}
\tag{28}
\]
This includes the normal product and every nonprimary component. At \(c=\omega\), it has main states \(\omega_{-1}\omega,T\omega,-2\omega,-\kappa\mathbf1\), with the last two kernels \(D_yZ(y/x)\) and \(\binom{D_y+1}{3}Z(y/x)\).

The diagonal and second-main faces are \(-dR'_c,+dR'_c\). The first-main and diagonal faces augment the marked factor, so
\[
\partial u_1(\tau T_c^\omega)=d\,u_1(R'_c),\qquad
\partial B_c^\omega=d\,u_1(R'_c),\quad
B_c^\omega=\frac d2\,k_1(R'_c).
\]
The unmarked \(R'_c\) still has the actual right-field endpoint \(\epsilon\mathsf A(c)\) from the preceding record; that endpoint removes its marker. Thus
\[
\Theta_c=u_1(\tau T_c^\omega)-B_c^\omega
\]
is a coefficient-one cycle, and \(2\Theta_c=-\partial k_1(\tau T_c^\omega)\). This alone would not justify deleting it.

The half-state (1) gives the stronger actual filling:
\[
\boxed{
X_c=-k_1(\tau T_{\mathfrak h(c)}^\omega),\qquad
\partial X_c
=u_1(\tau T_c^\omega)-\frac d2\,k_1(R'_c)=\Theta_c.
}
\tag{29}
\]
The helper \(\mathfrak h(c)\) is a free integrated \(U\)-state; it need not lie in \(C\). Formula (28) and the full moving-state \(N_1,H_1\) actions still apply. The ordinary source of \(X_c\) is the negative of \(((1-N_1)\tau T_{\mathfrak h(c)}^\omega)[d_1]\), with every kernel and state derivative. The construction uses the certified relation-label lattice, without changing the ordinary root state or the main quotient.

For each displayed free-state parent \(a(c)\) linear in a relation label, define
\[
\boxed{
J_r(a(c))=(-1)^{r+1}k_1(a(\mathfrak h(c))),
\qquad d\,J_r(a(c))=B_r(a(c)).
}
\tag{30}
\]
Mode and coordinate covariance of \(\mathfrak h\), applied to the actual face tables, gives
\[
\partial J_r(a(c))
=u_1(a(c))-J_{r-1}(b_{\mathrm{ret}}a(c)).
\]
Here \(b_{\mathrm{ret}}\) is precisely the shown faces retaining the marker; the other faces have their actual augmentation zero. For the higher stress re-root,
\[
\boxed{
\partial J_3(V_{R,c}^\omega)
=u_1(V_{R,c}^\omega)
-dJ_2(V_c^\omega)+J_2(M_c^k)-J_2(A_c^k).
}
\tag{31}
\]
Its mixed and auxiliary sources are the half-state versions of (16)–(17). This refines the same \(B_r\) lift by an actual lattice map. It does not divide arbitrary chains by \(d\). Formula (30) concerns free-state relation-label faces; the positive \(C\)-resolution degrees remain governed by (19)–(21) and (26).

## Source and node scope

The companion [selected source rotation](native-selected-source-rotation.md) attaches the original selected \(z\)-term using the actual \(LH\) family and its source corrections. The map (25), the full-state tables (9) and (14), and the unscaled refinement (29)–(31) give compatible finite input. They do not erase the \(z_{\mathrm{sel}}\)-entry in \(\partial c_{\mathrm{sel}}=du_{\mathrm{sel}}-z_{\mathrm{sel}}\).

The original \(D^\dagger,S^\dagger,F^\dagger\) data remain, including
\[
S_h^\dagger(Gw)=G S_h^\dagger(w)+(D_\rho G)S_d^\dagger(w).
\]
The correction \(\alpha S\), the old \(\alpha T_{\mathrm{flat}}\), and the added paired-root cycle are retained. The moving unit in the \(V\)-charts stays on the ambient side. The native half-state helper in (29) does not remove it. Earlier exact-order theorems on smaller carriers are not automatically extended here.

Both Tor layers and the total-direction relation remain. The construction does not identify punctured-root currents with regular plumbing currents or omit \(Q^2\) in the true pair \((Q^2L_{-2},-L_2)\). The new node assertions concern the stated kernels and the moving-unit pair; arbitrary positive root coefficients and full higher sewing are additional conditions.

The new result is the higher scalar chain map with its \(C\)-coherence, the full nonvacuum higher collision/source table, and the unscaled primitive on every original relation label. It supplies no universal divisibility proof and no primitive of \(\Omega\) in an unrestricted native carrier.

Seventeen new exact rational kernel/coefficient checks passed. The three kernel identities were checked symbolically; the convolution through \(n=3\) and right-field expansion were checked at separated rational marks, and the mixed second-root source was checked as a rational identity in the remaining root variable. The general derivations are displayed above. No unchanged certificate, family divisibility scan, or independent proof audit was run.
