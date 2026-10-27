# Source lift through a moving collision

Research date: 2026-10-27. Batch 43 began from synchronized commit `de5b177`; the [entry](../ENTRY.md) was reread in full and the latest next step inspected. This record extends the retained shifted unary-source lift through an actual stress/dual moving-diagonal parent. It computes the entire collapsed state, its nested marked endpoints, an actual main-coefficient resolution, and the first overlap with the cyclic root-marker repair.

The new cells belong to the specified extension of the ordinary-to-second-distribution comparison. They are not fillers in the original old-current carrier. The latter retains its original kernel and auxiliary restrictions, as in the [old-current source obstruction](native-root-cyclic-source.md). The [paired-node repair](paired-root-node-attachment.md) and its extra cycle and source remain present.

## Actual state and kernel

Work at the nodal fiber \(Q=0\), keeping the main coordinate \(\rho\), the auxiliary mark \(t\), and the original coefficient resolution
\[
C\xrightarrow{\iota}U\longrightarrow M=U/C.
\]
Integrated and auxiliary dual states remain free in \(U\). The actual coordinate-stable \(A\)-submodule \(C\) contains \(I\), as in the [current descent](bubble-current-descent.md). In particular every state output below lies in \(C\subset U\), but an integrated \(C\)-state is not set to zero.

Use the standing allowed conformal state \(\omega\in I_2\), and let \(c\in C_h\) be homogeneous. If only \(\lambda\omega\in I\) is supplied, every formula involving the one ordinary stress field is multiplied by \(\lambda\). Set
\[
\begin{aligned}
Z(x)&=\frac{x}{x-1},\qquad D_z=z\partial_z,
\qquad \delta_{j,z}=z^j\partial_z^{[j]}=\binom{D_z}{j},\\
L_\rho(s,z)&=Z(s/z)-Z(s/t)+Z(z/\rho)-Z(t/\rho),\\
\mathcal P_c&=(\omega_s,\epsilon c_z;
L_\rho(s,z);\mathbf1_{\mathrm m},\mathbf1_{\mathrm a}).
\end{aligned}
\tag{1}
\]
The form in the first field is \(s^2\,ds/s\); the second has \(z^h\,dz/z\). The pole at \(s=z\) is genuine. This is the previous global two-field kernel with a new ordinary stress label and a free relation label, not a formal generator assigned a desired differential.

Write
\[
\begin{aligned}
p(z)&=Z(z/t),\qquad a(\rho,z)=Z(z/\rho)-Z(t/\rho),\\
A_0&=2-p+a,\qquad A_1=1-(D_z+1)p+a,\\
\beta_j&=(\delta_{j,z}+\delta_{j-1,z})p\quad(j\ge2).
\end{aligned}
\tag{2}
\]
With \(s=z(1+q)\), the complete first-current factor at the collision is
\[
(1+q)L_\rho(z(1+q),z)
=\frac{(1+q)^2}{q}-(1+q)p(z(1+q))+(1+q)a.
\tag{3}
\]
Its coefficients of \(q^{-1},q^0,q^1,q^j\), for \(j\ge2\), are respectively \(1,A_0,A_1,-\beta_j\).

Let \(J_{\epsilon w}(f)\) denote the genuine one-current section with kernel \(f\) and the inherited state frame. The full collapsed current is therefore
\[
\boxed{
\mathcal F_c=
J_{\epsilon\omega_{-1}c}(1)
+J_{\epsilon Tc}(A_0)
+J_{\epsilon L_0c}(A_1)
-\sum_{j=2}^{h+1}J_{\epsilon\omega_jc}(\beta_j).
}
\tag{4}
\]
All terms use their own output weight. In particular the first term has weight \(h+2\), and the last possible output has weight zero. The normal product \(\omega_{-1}c\), the nonprimary descendants, and every lower state are retained. Formula (4) is not a vacuum projection or a primary-state approximation. The upper limit follows from nonnegative grading, and the Hasse coefficients are integral.

## Every face and its nested endpoint

Define two actual one-field terms
\[
\begin{aligned}
E_{\mathrm a}(c;\omega)
&=(\epsilon c;1;\mathbf1_{\mathrm m},\omega_{\mathrm a}),\\
E_{\mathrm m}(c;\omega)
&=(\omega;1;\epsilon c_{\mathrm m},\mathbf1_{\mathrm a}).
\end{aligned}
\tag{5}
\]
The main label in the second line is a free resolution label before projection to \(M\). Use the ordered two-field orientation in the [scalar re-rooting calculation](native-root-cyclic-source.md): the first auxiliary, collision, and last main contributions have signs \(+,-,+\). The literal face table is

| Face | Output |
| --- | --- |
| First main, \(s=\rho\) | \(0\), since \(L_\rho(\rho,z)=0\) and the ordinary vacuum creation series is regular |
| First auxiliary, \(s=t\) | \(+E_{\mathrm a}(c;\omega)\) |
| Moving diagonal, \(s=z\) | \(-\mathcal F_c\), including the normal product |
| Last main, \(z=\rho\) | \(+E_{\mathrm m}(c;\omega)\) |
| Last auxiliary, \(z=t\) | \(0\), since \(L_\rho(s,t)=0\) |

Thus
\[
\boxed{b\mathcal P_c=E_{\mathrm a}-\mathcal F_c+E_{\mathrm m}.}
\tag{6}
\]
For example, the first auxiliary pole comes from \(-Z(s/t)\); its residue and the first-field orientation give the displayed plus sign. The last main pole comes from \(+Z(z/\rho)\).

The two node representatives are retained with the existing \(\gamma=e^{L_1}(-1)^{L_0}\) gluing. Positive-weight current outputs kill the node vacuum channel. If \(c\) is scalar, its constant dual-current branch values agree and the two oriented node residues cancel. In (4), a possible scalar collapsed output has a coefficient \(-\beta_j\) with \(j\ge2\); every derivative in that coefficient vanishes at both nodes. These are paired-node statements, not relations discarding an individual logarithmic current or node residue.

The one-field terms in (6) are not generally closed. Put
\[
K=T+L_0,
\qquad
\mathsf A(c)=
\sum_{j=0}^{h+1}(-1)^{j+1}
\sum_{m=0}^{j}
\binom{h-1}{j-m}T^{[m]}\omega_jc.
\tag{7}
\]
The second expression is the actual right-field residue
\[
\operatorname{Res}_{q=0}
(1+q)^{h-1}e^{qT}Y_U(\omega,-q)c\,dq.
\]
Consequently, with \(m(w)\) and \(a(w)\) indicating the stated main and auxiliary dual endpoints,
\[
\boxed{
bE_{\mathrm m}=m(\epsilon Kc),\qquad
bE_{\mathrm a}=a(\epsilon\mathsf A(c)),\qquad
b\mathcal F_c=m(\epsilon Kc)+a(\epsilon\mathsf A(c)).
}
\tag{8}
\]
These terms cancel in \(b^2\mathcal P_c\), while remaining individually present. For \(j\ge2\), the auxiliary expansion giving the last sum is
\[
-\beta_j\bigl(t(1+q)\bigr)
=(-1)^{j+1}\frac{(1+q)^{j-1}}{q^{j+1}}.
\]
Multiplication by the output frame \((1+q)^{h-j}\) and the creation series gives exactly the \(j\)-summand of (7). The \(j=0\) and \(j=1\) contributions are \(-Tc\) and \((h-1)L_0c+TL_0c\).

Two concrete instances distinguish the scalar and full-state effects. For \(c=d\mathbf1\in C_0\),
\[
\mathcal F_{d\mathbf1}=dK_\omega,
\qquad K_w=J_{\epsilon w}(1),
\qquad Kc=\mathsf A(c)=0.
\tag{9}
\]
The main \(d\mathbf1\)-coefficient is zero only after passing to \(M\). Its free resolution and the moving \(d\mathbf1\)-current are still present.

For \(c=\omega\in C_2\), with \(\omega_3\omega=\kappa\mathbf1\), \(\kappa=12n\), the full result is
\[
\boxed{
\mathcal F_\omega=
J_{\epsilon\omega_{-1}\omega}(1)
+J_{\epsilon T\omega}(A_0)
+2J_{\epsilon\omega}(A_1)
-\kappa J_{\epsilon\mathbf1}(\mathcal Lp),
\qquad \mathcal L=\binom{D_z+1}{3}.
}
\tag{10}
\]
No factor \(\kappa\) is divided out. This relation uses the actual allowed \(\omega\), not the normalized free label \(u_\omega=\omega/\kappa\) in place of a \(C\)-state. The nested residues can be read separately:

| Term of \(\mathcal F_\omega\) | Main endpoint | Auxiliary endpoint |
| --- | --- | --- |
| \(J_{\epsilon\omega_{-1}\omega}(1)\) | \(0\) | \(0\) |
| \(J_{\epsilon T\omega}(A_0)\) | \(\epsilon T\omega\) | \(-\epsilon T\omega\) |
| \(2J_{\epsilon\omega}(A_1)\) | \(2\epsilon\omega\) | \(2\epsilon T\omega+2\epsilon\omega\) |
| \(-\kappa J_{\epsilon\mathbf1}(\mathcal Lp)\) | \(0\) | \(0\) |

Both totals are \(\epsilon K\omega\). This is an actual positive-state witness for (8).

## The main coefficient resolution

Let \(Y\) be the actual field complex generated by the finite field/face diagram just specified, its literal coefficient-resolution terms, and its indicated ordinary and Hasse operator orbits. For field degree \(r\), use
\[
D_Y=b+(-1)^r\delta_C.
\tag{11}
\]
Let \(\Gamma_{\mathrm m}(c)\) be the one-current \(J_\omega(1)\) with main label \(c\) in \(C\)-degree one. Its actual differential is
\[
D_Y\Gamma_{\mathrm m}(c)
=\underline{Kc}_C-E_{\mathrm m}(c;\omega).
\tag{12}
\]
Here \(\underline{Kc}_C\) is the zero-field main \(C\)-term and \(D_Y\underline{Kc}_C=m(\epsilon Kc)\). Thus, on putting \(G_c=-\Gamma_{\mathrm m}(c)\),
\[
D_YG_c=E_{\mathrm m}-\underline{Kc}_C,
\qquad
\widehat{\mathcal P}_c=\mathcal P_c-G_c,
\qquad
D_Y\widehat{\mathcal P}_c
=E_{\mathrm a}-\mathcal F_c+\underline{Kc}_C.
\tag{13}
\]
For \(c=d\mathbf1\), \(G_c\) is a genuine primitive of \(E_{\mathrm m}\), and the last equation is an actual homotopy between \(E_{\mathrm a}(d\mathbf1;\omega)\) and \(dK_\omega\). For a general \(c\), its nonzero lower \(C\)-endpoint cannot be omitted.

## The retained shifted source

Use ordinary unary bars \(P\), second-distribution bars \(D^{(2)}\), and the comparison cone
\[
\mathscr C(Y)=\operatorname{Cone}
\bigl(B_P(Y)\longrightarrow B_{D^{(2)}}(Y)\bigr).
\]
Here “ordinary source” means the ordinary unary presentation of this specified diagram. It does not mean that \(\mathcal P_c\), its auxiliary face, or a later moving-unit chart has been admitted into the original old \(I\)-current source.

In this section, unary degree is totaled first:
\[
D=\partial_u+(-1)^pD_Y.
\tag{14}
\]
For a zero-bar field chain \(A\), write
\[
\Sigma_d(A)=(0,dA),\qquad i_d(A)=(dA,0).
\]
The retained source has the exact differential
\[
D\Sigma_d(A)=i_d(A)-\Sigma_d(D_YA).
\tag{15}
\]
Applying this to the actual two-field parent, not merely to a symbolic naturality square, gives
\[
\boxed{
D\Sigma_d(\mathcal P_c)
=(d\mathcal P_c,0)
-\Sigma_d(E_{\mathrm a})
+\Sigma_d(\mathcal F_c)
-\Sigma_d(E_{\mathrm m}).
}
\tag{16}
\]
The target \(d\mathcal P_c\), the full state in (4), and all three shifted faces are retained. Their individual further differentials are
\[
\begin{aligned}
D\Sigma_d(E_{\mathrm a})
&=(dE_{\mathrm a},0)-\Sigma_d(a(\epsilon\mathsf A(c))),\\
D\Sigma_d(\mathcal F_c)
&=(d\mathcal F_c,0)
-\Sigma_d(m(\epsilon Kc)+a(\epsilon\mathsf A(c))),\\
D\Sigma_d(E_{\mathrm m})
&=(dE_{\mathrm m},0)-\Sigma_d(m(\epsilon Kc)).
\end{aligned}
\tag{17}
\]
In particular the positive endpoints in (10) have not been replaced by closed one-field source terms.

The actual main primitive gives the additional, typed correction
\[
\boxed{
D\bigl(\Sigma_d(\mathcal P_c)-\Sigma_d(G_c)\bigr)
=(d(\mathcal P_c-G_c),0)
-\Sigma_d(E_{\mathrm a})
+\Sigma_d(\mathcal F_c)
-\Sigma_d(\underline{Kc}_C).
}
\tag{18}
\]
This extends the original relation \(D(0,dK_c)=(dK_c,0)\) through a genuine collision while preserving its target and source components.

## Actual root descendant and its bar

Use the independent main-root operators from the [root extension](coefficient-root-unary-extension.md),
\[
N_0=D_\rho+K_{\mathrm m},\qquad
H_0=\delta_{2,\rho}+D_\rho K_{\mathrm m}+(H_{\mathrm{st}})_{\mathrm m},
\qquad
H_{\mathrm{st}}=T^{[2]}+TL_0+\binom{L_0}{2}.
\]
The main coefficient of \(\mathcal P_c\) is the ordinary vacuum, so its actual root descendants have kernels
\[
\begin{aligned}
f_1(\rho,z)&=D_\rho L_\rho(s,z)
=\frac{\rho z}{(z-\rho)^2}-\frac{\rho t}{(t-\rho)^2},\\
f_2(\rho,z)&=\delta_{2,\rho}L_\rho(s,z)
=\frac{\rho^2z}{(z-\rho)^3}-\frac{\rho^2t}{(t-\rho)^3}.
\end{aligned}
\tag{19}
\]
Write these two actual parents as \(\mathcal P_c^D\) and \(\mathcal P_c^H\). Their complete nonzero marked faces are
\[
\boxed{
b\mathcal P_c^D=E_{\mathrm m}(Kc;\omega)-J_{\epsilon Kc}(f_1),
\qquad
b\mathcal P_c^H=E_{\mathrm m}(H_{\mathrm{st}}c;\omega)-J_{\epsilon Kc}(f_2).
}
\tag{20}
\]
Indeed the kernels are independent of the first variable \(s\); at \(s=z\), the factor \(1+q\) gives exactly \(\omega_0c+\omega_1c=Kc\). At \(z=\rho\), the singular factors are \((1+q)/q^2\) and \((1+q)/q^3\). Multiplying by \((1+q)^{h-1}e^{qT}c\) gives \(Kc\) and \(H_{\mathrm{st}}c\). The other marked faces vanish and the paired node representatives remain. This also checks root covariance of (6) directly: \(N_0E_{\mathrm a}=H_0E_{\mathrm a}=0\), \(N_0\mathcal F_c=J_{\epsilon Kc}(f_1)\), and \(H_0\mathcal F_c=J_{\epsilon Kc}(f_2)\).

For any retained direction \(i\), define the usual actual cone chains
\[
u_i(A)=(A[h_i],-H_iA),\qquad
k_i(A)=\bigl(A[d_i|d_i],((1-N_i)A)[d_i]\bigr).
\tag{21}
\]
Their unary differential satisfies \(\partial_uk_i(A)=-2u_i(A)\). Since \(d\in2R\), the existing integral scalar \(d/2\in R\) defines
\[
\mathcal K_i(A)=-\frac d2 k_i(A),\qquad
D\mathcal K_i(A)=d\,u_i(A)+\mathcal K_i(D_YA).
\tag{22}
\]
Thus the root extension of the collision is the explicit chain identity
\[
\boxed{
D\mathcal K_0(\mathcal P_c)
=d\,u_0(\mathcal P_c)
+\mathcal K_0(E_{\mathrm a})
-\mathcal K_0(\mathcal F_c)
+\mathcal K_0(E_{\mathrm m}).
}
\tag{23}
\]
Its ordinary source is \(-\frac d2(\mathcal P_c-\mathcal P_c^D)[d_0]\); the one-bar source of \(u_0(\mathcal P_c)\) is \(-\mathcal P_c^H\). Both are actual sections with the kernels (19). Replacing \(\mathcal P_c\) by \(\widehat{\mathcal P}_c\) in (23) replaces its last face by the \(C\)-term in (13).

No \(h_i\)-bar has been inserted into the ordinary \(P\)-source. Formula (22) fills only the displayed \(d\)-multiple; it does not contract the unary Tor class or normalize \(d\) to a unit.

## The first cyclic overlap uses the same relation label

The actual kernel identity
\[
L_\rho(s,z)=H_{z,t}(\rho)-H_{z,t}(s),
\qquad H_{z,t}(x)=Z(x/t)-Z(x/z),
\tag{24}
\]
allows the literal re-rooted chart
\[
V_c^\omega=(\mathbf1_\rho,\omega_s;
\epsilon c_{\mathrm m,z},\mathbf1_{\mathrm a,t};
F=H_{z,t}(\rho)-H_{z,t}(s)).
\tag{25}
\]
The coefficient keeps its zero-form frame \(z^hc\); \(\omega_s\) keeps its original current frame. The old root vacuum becomes the moving unit \(\mathbf1_\rho\). This chart is in the ambient unit comparison, because \(\mathbf1\notin I_0=dR\mathbf1\) in general. It is not silently a cyclic operator on native moving labels.

Let \(M_c\) be the one-current with remaining moving unit at \(\rho\) and the entire expression (4) placed at the main coefficient \(z\):
\[
\begin{aligned}
M_c={}&J_{\mathbf1}(1;\epsilon\omega_{-1}c)
+J_{\mathbf1}(A_0;\epsilon Tc)
+J_{\mathbf1}(A_1;\epsilon L_0c)\\
&-\sum_{j=2}^{h+1}J_{\mathbf1}(\beta_j;\epsilon\omega_jc).
\end{aligned}
\tag{26}
\]
The second argument indicates the main coefficient. Each \(\rho,z\)-dependent kernel remains attached to its own coefficient state. Let
\[
A_c=J_{\mathbf1}(1;\epsilon c_{\mathrm m,z},\omega_{\mathrm a,t}).
\]
The re-rooted face table is

| Face of \(V_c^\omega\) | Output |
| --- | --- |
| First main, \(\rho=z\) | \( +J_\omega(1;\epsilon c_{\mathrm m,z})\) |
| First auxiliary, \(\rho=t\) | \( -J_\omega(1;\epsilon c_{\mathrm m,z})\) |
| Moving diagonal, \(\rho=s\) | \(0\), since \(F\) vanishes there |
| Second main, \(s=z\) | \(+M_c\), with every term of (26) |
| Second auxiliary, \(s=t\) | \(-A_c\) |

The first two terms cancel as coefficient placements, but the last two do not. Thus
\[
\boxed{bV_c^\omega=M_c-A_c.}
\tag{27}
\]
Even for \(c=d\mathbf1\), these remaining terms place \(d\epsilon\omega\) at the main coefficient and \(\epsilon d\mathbf1\otimes\omega\) at the main/auxiliary pair. The cancellation from a scalar moving \(e=d\mathbf1\) in the earlier \(Q\)-chart does not apply to the stress parent.

At the two nodes of the moving unit variable, both values of \(F\) are \(-H_{z,t}(s)\). Its \(\rho\)-derivatives have zero branch values, so the marker's paired node actions cancel with their original orientations. This checks the moving-unit pair; it does not assert a new root-node theorem for every positive main coefficient in (26).

Let direction \(1\) now denote the moving unit marker \(\rho\). On this chart \(N_1=D_\rho\) and \(H_1=\delta_{2,\rho}\), including the full kernel \(F\). The ordinary source of \(u_1(V_c^\omega)\) is \(-\delta_{2,\rho}F\). Its second-main face is the actual, generally nonzero source
\[
\boxed{-J_{\mathbf1}(f_2(\rho,z);\epsilon Kc_{\mathrm m,z}).}
\tag{28}
\]
Its second-auxiliary face is zero. Formula (28) follows either from the local \(s\)-residue of the \(s\)-independent kernel \(f_2\), or from \(H_1M_c=J_{\mathbf1}(f_2;\epsilon Kc)\) and \(H_1A_c=0\). It is not a constant marker word.

There is a literal common coefficient-resolution cell: let \(W_c\) be (25) with the same \(c\) placed in main \(C\)-degree one. Write \(M_C,A_C\) for (26) and \(A_c\) with all their main states in \(C\)-degree one. Then
\[
D_YW_c=V_c^\omega+M_C-A_C,
\qquad D_Y(M_C-A_C)=-(M_c-A_c).
\tag{29}
\]
For completeness, the two marked unit-current residues in \(M_C\) are opposite copies of the same main \(Kc\)-coefficient: the pole of \(a(\rho,z)\) at \(\rho=z\) has residue \(-1\), and that at \(\rho=t\) has residue \(+1\). They cancel without moving the coefficient state to the auxiliary slot. The remaining kernels are regular in the unit variable. This verifies the lower field endpoint in (29) directly.

The same retained lift and the same \(k\)-chain now give, in the unary-first convention (14),
\[
\begin{aligned}
D\Sigma_d(W_c)
&=(dW_c,0)-\Sigma_d(V_c^\omega)-\Sigma_d(M_C-A_C),\\
D\mathcal K_1(V_c^\omega)
&=d\,u_1(V_c^\omega)+\mathcal K_1(M_c-A_c),\\
D\mathcal K_1(W_c)
&=d\,u_1(W_c)+\mathcal K_1(V_c^\omega)
+\mathcal K_1(M_C-A_C).
\end{aligned}
\tag{30}
\]
Every chain in (30) uses the actual state and kernel already specified. In particular its two-field \(k\)-source is
\[
-\frac d2\bigl((1-D_\rho)F\bigr)[d_1],
\tag{31}
\]
with the \(C\)-label retained on \(W_c\).

The companion [native unary source rotation](native-unary-source-rotation.md) totals field degree, then unary degree, then coefficient degree. The change from (14) multiplies a component of field degree \(r\) and unary degree \(p\) by \((-1)^{rp}\). In that convention, put \(B_1=(d/2)k_1\) on one-field chains and \(B_2=-(d/2)k_1\) on two-field chains. The identical literal overlap reads
\[
\begin{aligned}
\partial u_1(V_c^\omega)&=u_1(M_c)-u_1(A_c),\\
\partial(-u_1W_c)&=u_1(V_c^\omega)-u_1(M_C-A_C),\\
\partial B_2(V_c^\omega)
&=d\,u_1(V_c^\omega)-B_1(M_c)+B_1(A_c),\\
\partial B_2(W_c)
&=d\,u_1(W_c)-B_1(M_C)+B_1(A_C)+B_2(V_c^\omega).
\end{aligned}
\tag{32}
\]
This constructs the first overlapping collision/root-marker/source cell, including (28), rather than assuming that two separately chosen fillers agree.

## Scope of the extension

Equations (16)–(23) propagate the \(d\)-scaled retained source diagram, and (29)–(32) supply its first actual overlap with the cyclic marker chart. The use of \(d/2\in R\) is confined to that displayed \(d\)-scaled bar filling. An unscaled rotation with a general ordinary \(\omega\) has no automatic factor \(d\): rotating \(J_\omega(1;\epsilon c_{\mathrm m})\) produces the free dual current with main ordinary coefficient \(\omega\), whose right-field endpoint is \(\epsilon\mathsf A(c)\). The scalar \(e=d\mathbf1\) rotation formula cannot replace it. A global cyclic/source map identifying all these presentations and all subsequent faces is still outside this finite calculation.

The existing repaired path \(D_w^\dagger=D_w+\alpha J_{\epsilon w}(1)\), with \(\alpha=Z(t/\rho)\), and its actual \(S_d^\dagger,S_h^\dagger,F^\dagger\) remain unchanged. In particular \(S_h^\dagger(Gw)=G S_h^\dagger(w)+(D_\rho G)S_d^\dagger(w)\) and the nonzero earlier stress/path fused returns remain. The paired-node correction \(\widetilde R=R+\alpha S\), \(\widetilde T=T+\alpha T_{\mathrm{flat}}\), and its extra cycle are not erased by (1) or (25).

Both the root Tor layer and the unary Tor layer, the total-direction relation, the original \(\partial c=du-z\), and all free integrated labels remain. The finite rational nodal calculation does not replace a regular plumbing pair \((Q^2L_{-2},-L_2)\) by its punctured-root counterpart or discard its positive sewing channel. It proves neither a primitive of \(\Omega\) nor absolute arithmetic vanishing in the full native complex.

The new local checks were fourteen rational expansion, root-source, and nested-residue identities. They concern only (3), (10), (19), (24), and (28); no unchanged certificate or family scan was rerun. The displayed derivation is an author calculation, without a separate independent review.
