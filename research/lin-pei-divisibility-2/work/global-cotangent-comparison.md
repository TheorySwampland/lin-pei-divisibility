# Global cotangent comparison

Status: an explicit integral elliptic two-variable collision chain now compares the actual quadratic vacuum relation with all of its main-point corrections. Its relative boundary is the quadratic cone cycle minus a retained scalar-current cycle. The selected conformal remainder is an explicit torsion descendant of the vacuum. Separately, the selected cyclic pairing divided by twelve is defined on its actual cyclic orbit carrier, including the even dyadic case, without imposing \(C/12\subseteq U\) on the whole module. A finite state-dependent correction has an exact annihilator criterion. These results supply genuine global higher residue relations; a native cyclic sewing comparison and vanishing of the retained endpoint remain unproved. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was reread in full. Retain

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\quad I=A\cap\nu^{-1}U,
\quad C=L\cap\nu^{-1}U,
\quad M=Q_\nu=U/C,
\quad A_I^\circ=R\mathbf1\oplus I_{>0}.
\tag{1}
\]

The selected premise is \(A_n\subseteq I_n\). The scalar is specialized to \(\nu=n/12\) only in the selected normalization calculation. Work over

\[
S=R[t,t^{-1},(t-1)^{-1}][[Q]],
\tag{2}
\]

or a specified finite sewing truncation. The previous [symmetric cyclic calculation](symmetric-cyclic-sewing.md) is used with its distinctions between the current cone, the actual local collision complex, and the native derived sewing object intact.

In particular, the universal induced vacuum kernel \(K\) is still reached from the first current-cone homology by a surjection with a separate Shapiro defect. Adding the explicit collision chain below is not an integral Shapiro theorem and is not a claim that the ordinary Chevalley complex already contains that chain.

## An actual global collision kernel

Let \(Z(z,Q)\) be the accepted integral Tate zeta function and put

\[
H_t(z)=Z(z/t,Q)-Z(z,Q),
\]
\[
\boxed{
K_t(z,w)=Z(z/w,Q)-Z(z,Q)+Z(w,Q)-Z(t,Q),
\qquad F_t(z,w)=K_t(z,w)H_t(w).
}
\tag{3}
\]

The quasiperiods cancel separately in both variables, and

\[
K_t(z,t)=H_t(z).
\tag{4}
\]

Thus the auxiliary product face uses the original Cauchy current, with no unrecorded constant shift. The only moving-point poles are \(z=w\), \(z=1\), \(w=1\), and \(w=t\).

The [elliptic product kernel](elliptic-product-kernel.md) gives the full integral coefficient formulas and node charts. In particular, on \(z_iw_i=Q\),

\[
Z(z_1/z_2,Q)
=\frac{z_1}{z_1-z_2}
-\sum_{r\ge1}\frac{(z_1w_2)^r-(z_2w_1)^r}{1-Q^r},
\]
\[
\frac{z_1}{z_1-z_2}=\frac{w_2}{w_2-w_1}.
\tag{5}
\]

These representatives control the simultaneous node chart away from the actual Tate diagonal. The nonconstant node jets are retained. On the normalization, their two branch contributions must be paired with the actual opposite-coordinate action and the full sewn coevaluation; they are not individually set to zero.

For homogeneous \(b\in I_h\), \(a\in I_k\), and a main state \(u\in U_m\), the kernel (3) defines an actual two-field collision chain \(\mathcal T_{b,a}(u)\). It has exactly one dual color, inherited from the main state. All its residues remain integral after passage to the compatible coefficient quotient \(M\).

## The full main-point comparison

Write \(J_c(f)=f(z)z^{\mathrm{wt}(c)-1}c\,dz\). Define the finite coefficient families

\[
\begin{aligned}
C_{h,j}(z)=[x^j](1+x)^{h-1}K_t(z(1+x),z),\\
&L_{h,r}(z)=[x^r](1+x)^{h-1}K_t(1+x,z),\\
&B_{k,r}(z)=[x^r](1+x)^{k-1}K_t(z,1+x)H_t(1+x).
\end{aligned}
\tag{6}
\]

The complete marked-point and diagonal differential is

\[
\begin{aligned}
d_{\rm coll}\mathcal T_{b,a}(u)
={}&[D_b;u\otimes a]
+\sum_r[J_b(B_{k,r});a_ru\otimes\mathbf1]\\
&-\sum_r[J_a(H_tL_{h,r});b_ru\otimes\mathbf1]\\
&-\sum_j[J_{b_ja}(H_tC_{h,j});u\otimes\mathbf1].
\end{aligned}
\tag{7}
\]

The mode ranges are respectively \(-2\le r\le k+m-1\), \(-1\le r\le h+m-1\), and \(-1\le j\le h+k-1\). They are finite. The first main-point family has the genuine double-pole coefficients

\[
B_{k,-2}=-1,\qquad B_{k,-1}=-k.
\tag{8}
\]

Thus its terms involving \(a_{-2}u\) and \(a_{-1}u\) are part of the global homotopy.

Let \(X_b\) and \(Y_b\) be the separate main and auxiliary actions of \(D_b\), and write

\[
Y_ba=c_0\mathbf1+c_+.
\tag{9}
\]

Equation (4) gives

\[
\sum_rL_{h,r}(t)b_ru=X_bu,
\qquad
\sum_jC_{h,j}(t)b_ja=Y_ba.
\tag{10}
\]

The following are explicit old-current chains:

\[
\begin{aligned}
\Omega_a&=\sum_r[J_b(B_{k,r});a_ru],\\
\Omega_b&=\sum_r[J_a(H_t(L_{h,r}-L_{h,r}(t)));b_ru],\\
\Omega_f&=\sum_j[J_{b_ja}(H_t(C_{h,j}-C_{h,j}(t)));u],\\
\Omega_{b,a}&=\Omega_a-\Omega_b-\Omega_f.
\end{aligned}
\tag{11}
\]

For the last two families the subtracted coefficient vanishes at \(t\), cancelling the simple auxiliary pole of \(H_t\). The first family has no auxiliary pole to begin with. All remain regular at the original node.

Let \(\kappa_{b,a}(u)\) be the actual quadratic cone cycle from the preceding batch, and put

\[
\sigma(c_0,u)=([D_{c_0\mathbf1};u\otimes\mathbf1],0).
\tag{12}
\]

The scalar current has individual actions \((-c_0,+c_0)\), so (12) is a genuine cycle. Equations (7)–(11) now give the higher relation

\[
\boxed{
d\Omega_{b,a}=(X_aX_b+X_{c_+}-c_0)u,
\qquad
\partial(\mathcal T_{b,a}(u),-\Omega_{b,a})
=\kappa_{b,a}(u)-\sigma(c_0,u).
}
\tag{13}
\]

This is a relation in the explicit global integral collision enlargement. The identity \(d_{\rm glob}d_{\rm coll}=0\) follows by nested-residue Jacobi and the actual forward pairing of node branches. It holds on the free \(A,U\) model and then on its compatible torsion quotient. A bare ordinary Chevalley degree-two primitive is not asserted.

The full derivation, including the coordinate restoration, is in [the global product cone homotopy](global-product-cone-homotopy.md). With \(\delta=t-1\), the auxiliary and main positive-coordinate operators are

\[
\mathcal A_t=(t/\delta)^{L_0}e^{-(t/\delta)L_1},
\qquad
\mathcal B_t=(-1/\delta)^{L_0}e^{\delta^{-1}L_1}.
\tag{14}
\]

Their adjoint product is the previously computed fusion transport. Formula (13) therefore includes the actual main-point comparison which the unchanged-state local collision formula did not supply.

## The selected unit-current endpoint

Suppose \(b=\lambda\omega\in I\), and choose dual bases \(p_i\in A_n\), \(w_i\in U_n\). Let \(I_0=dR\mathbf1\), and put \(q_n=L_{-n}\mathbf1\). The scalar coefficient of the conformal Cauchy action gives

\[
\boxed{
\sum_i\sigma(c_{i,0},w_i)
=\left(
[D_{d\mathbf1};v_n\otimes\mathbf1],0
\right),
\qquad
v_n=\frac{\lambda f_{2,n+1}(t,Q)}d\,q_n\pmod C.
}
\tag{15}
\]

This coefficient belongs to \(U/C\): the scalar products \(c_{i,0}\) lie in \(dR\), so their divided dual-basis sum is integral in \(U\). For \(n\ge2\), \(q_n=T^{(n-2)}\omega\), and \(d v_n\) lies in \(I\subseteq C\). Thus the endpoint is killed by \(d\). For \(n=1\), \(q_1=0\).

One cannot replace the current in (15) by \(D_{\mathbf1}\) unless that label is allowed. The undivided sum \(\lambda f_{2,n+1}q_n\) belongs to \(A_n\subseteq C_n\), but its divided coefficient \(v_n\) need not belong to \(C_n\). Nor does a nonzero coefficient class by itself prove that the scalar-current cycle survives current or collision homology. Formula (15) retains the exact endpoint that a further cyclic or unit-degeneracy comparison would have to treat.

The condition \(\lambda\omega\in I\) also remains. The local cyclic conformal tensor allows \(\omega\in A\), but using it in this restricted \(I\)-current homotopy requires an allowed multiple. Enlarging the old currents to all \(A\)-currents changes the original invariant problem; cancelling a nonunit \(\lambda\) is not part of (13).

## Integral exchange and cyclic kernel identity

The [Tate cyclic kernel calculation](tate-cyclic-kernel.md) gives further exact global relations. Put \(P(z)=-z\partial_zZ(z,Q)\) and \(S_1=\sum_{r\ge1}rQ^r/(1-Q^r)\). Then

\[
\boxed{
F_t(z,w)+F_t(w,z)
=H_t(z)H_t(w)-P(z)-P(w)+R_t,
}
\]
\[
R_t=-2\sum_{r\ge1}
\frac{Q^r(t^r+t^{-r}-2)}{(1-Q^r)^2}.
\tag{16}
\]

The remainder is explicitly even and has zero nodal coefficient. The other correction terms have only old-main poles. No integral averaging has been used.

The orientation sign matters: interchanging the two field variables and labels negates a degree-two collision chain. Therefore (16) compares \(\mathcal T_{b,a}-\mathcal T_{a,b}\), recovering the current commutator and old-current terms. It is not a proof that the symmetric sum of product classes vanishes.

For the unnormalized triangle kernel \(K(z,w)=Z(z/w)-Z(z)+Z(w)\), the sum of the three cyclic products and their three reversed orientations is

\[
\boxed{1-2(P(z)+P(w)+P(t))+12S_1.}
\tag{17}
\]

This gives a genuine factor twelve in the positive-sewing scalar correction. The constant and old-main pole terms are present and prevent interpreting (17) as selected vanishing.

## The selected cyclic denominator is smaller than the full one

Now take \(\nu=n/12\). The conformal vector is primitive in the integral lattice \(A_2\). Indeed, if \(\omega=g a\) with \(a\in A_2\), then \(a_1=L_0/g\) preserves every \(A_h\), so \(g\) divides each nonzero conformal grade. Both grades two and three occur: \(\omega\ne0\), and \(T\omega\ne0\) because \(L_1T\omega=4\omega\). Hence \(g\) divides two and three and is a unit. Over the DVR, \(R\omega\) is therefore a direct summand of \(A_2\).

The [cotangent cyclic tensor](cotangent-cyclic-tensor.md) supplies the actual integral correlator

\[
\mathcal C(x,y,z)=B_W(z,Y_W(x,1)y),
\qquad W=A\oplus\epsilon U,
\]

and the integral order-three coordinate rotation \(\mathfrak r\). On the original grade-\(n\) carrier,

\[
\boxed{
\frac1{12}\mathcal C(\omega,p,\epsilon u)
=\frac n{12}B(u,p)=\nu B(u,p).
}
\tag{18}
\]

Changing \(u\) by \(c\in C_n\) changes (18) by \(B(\nu c,p)\in R\). Primitivity of \(\omega\) ensures that this carrier embeds after the coefficient quotient; no additional tensor kernel is introduced by the conformal line. Thus \(\mathcal C/12\bmod R\) is well-defined on

\[
R\omega\otimes A_n\otimes\epsilon(U_n/C_n)
\tag{19}
\]

and, by actual cyclicity, on its complete three-color coordinate orbit. The three orbit summands have distinct dual-color placements, so the cyclic norm has its integral inverse without averaging at three.

The selected cyclic class represented by the coevaluation has value

\[
\boxed{\frac{nd_n}{12}\bmod R.}
\tag{20}
\]

This selected-carrier construction works also when \(v_2(n)=1\). The stronger condition \(C/12\subseteq U\) is not needed for (18)–(20); it would concern a larger state domain whose output no longer carries the factor \(n\). The actual global faces must be examined separately before enlarging (19).

## A correction on the actual conformal collision carrier

The finite correction argument in [selected collision correction](selected-collision-correction.md) avoids demanding an integral functional on the entire dual-state domain. It can be applied directly in the original marked coordinates.

At nodal order the unscaled conformal Cauchy action on \(p\in A_n\) is

\[
Y_\omega p
=L_{-2}p+\frac{t-2}{\delta}Tp+\frac n{\delta^2}p
+\sum_{j=1}^{n}\frac{(-1)^jt^j}{\delta^{j+2}}L_jp.
\tag{21}
\]

Different summands have different output grades. The displayed coefficients are units or primitive polynomial multiples of units. Hence the kernel of this face on

\[
P_n=A_n\otimes_RQ_{\nu,n}
\]

is the scalar extension of the kernel of the finite \(R\)-linear operator

\[
\mathcal F_n=(L_{-2},T,n\operatorname{id},L_1,\ldots,L_n)\otimes1.
\tag{22}
\]

This is the restored-coordinate carrier. Applying only the five Virasoro terms of the Möbius kernel to unchanged grade-\(n\) states gives a different finite map; the coordinate operators (14) cannot be omitted in comparing them.

Let \(e_n=\sum_i p_i\otimes\overline w_i\in P_n\), and define \(\beta_n(p\otimes\overline u)=\nu B(u,p)\bmod R\). Since \(I_n=A_n\), the actual allowed correction module in this grade is \(H_{I,n}=E_n=Q_{\nu,n}^\vee\). Thus every \(R\)-linear functional on \(P_n\) is an allowed state-dependent correction of the selected input.

There exists such a correction \(h\) with \(h(e_n)=0\), for which \(\beta_n-h\) descends to the actual image of (22), if and only if

\[
\boxed{
\operatorname{Ann}_R(\mathcal F_ne_n)\,\nu d_n\subseteq R.
}
\tag{23}
\]

For necessity, test \(\beta_n-h\) on \(\ker\mathcal F_n\cap Re_n\). For sufficiency, prescribe \(h=\beta_n\) on \(\ker\mathcal F_n\) and \(h=0\) on \(Re_n\); condition (23) makes the prescription consistent. Extend it to \(P_n\) using injectivity of \(F/R\) over the DVR. This is a finite \(R\)-module argument, followed by scalar extension. It does not assert injectivity of \((F/R)\otimes S\) as an \(S\)-module.

The annihilator in (23) is an actual lattice calculation. Define

\[
\boxed{
\mathcal D_n^{\rm Cau}
=L_2U_{n+2}+L_1U_{n+1}+nU_n
+\sum_{j=1}^{n}L_{-j}U_{n-j}.
}
\tag{24}
\]

Adjoint duality gives

\[
\boxed{
\operatorname{Ann}_R(\mathcal F_ne_n)
=\{r\in R:r\mathcal D_n^{\rm Cau}\subseteq C_n\}.
}
\tag{25}
\]

If \(n\) is a unit in \(R\), the identity component in (22) makes the map injective, so the original selected pairing already descends to that face. In the critical even dyadic case, \(\nu\) is a unit times \(1/2\), and

\[
C_n\subseteq2U_n,
\qquad 2U_n\subseteq\mathcal D_n^{\rm Cau}\subseteq U_n.
\]

Writing \(\mathfrak a_n=\{r:rU_n\subseteq C_n\}\), one gets the uniform ideal bound

\[
\boxed{
\mathfrak a_n
\subseteq\operatorname{Ann}_R(\mathcal F_ne_n)
\subseteq(\mathfrak a_n:2).
}
\tag{26}
\]

Thus the selected image can lose at most multiplication by two. Condition (23), not cancellation of that factor, is the exact remaining test. The statement is valid over ramified DVRs as well. If an allowed current requires \(\lambda\omega\) instead of \(\omega\), use \(\lambda\mathcal F_n\) and retain the corresponding scaled value; (23) is not a license to divide by \(\lambda\).

This constructs a value-preserving relative correction on the indicated finite ordered/collision carrier whenever (23) holds. Assigning the same corrected value to its two local collision faces respects the actual product homotopy, and the free cyclic color orbit extends it without averaging. It does not yet prescribe consistent values on every old-current face \(\Omega_a,\Omega_b,\Omega_f\) or on the unit-current endpoint (15). Those faces are precisely what the global relation (13) now makes explicit.

## Remaining global class

The global relation (13) advances the actual symmetric state-product comparison: its higher chain and all main-point corrections are specified, and it leaves the explicit unit-current torsion class (15). The selected cyclic denominator is controlled on its actual orbit carrier by (18), while the extension to a collision image has the computable criterion (23)–(25). No full-domain fractional cochain is required for those selected statements.

To complete the arithmetic argument, one still needs a compatible cyclic cochain on the complete displayed global relation carrier, or a native unit/cyclic homotopy treating (15), with the selected value and its normalization retained. The kernel identities (16)–(17) do not supply that vanishing: the orientation signs, old-main poles, and constant term remain. Nor has the explicit global residue diagram been identified with the full integral derived chiral pushforward or its specified sewing bimodule. The Shapiro defect and the conditional \(I\)-membership of the conformal label are retained throughout.

The subsequent [global unit cyclic period](global-unit-cyclic-period.md) supplies an actual colored collision primitive of the endpoint (15), retaining \(d\mathbf1\) and using the already integral dual state. It also constructs an \(H_I\)-valued candidate on every binary face and computes its remaining current and colored-collision periods. Even where \(d/12\) makes the ordinary cotangent sphere functional integral on the new primitive domain, that functional does not identify the selected ordered value with the normalized relative cochain. The original fixed-color Shapiro comparison and native cyclic identification remain separate.
