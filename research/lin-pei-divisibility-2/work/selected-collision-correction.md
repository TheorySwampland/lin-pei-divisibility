# Selected collision correction

Status: the finite conformal product/collision diagram has an exact criterion for a state-dependent correction preserving its selected value. The criterion is expressed by a finite descendant lattice in the actual dual module. It requires neither integrality on the full cyclic state domain nor the stronger inclusion \(C/12\subseteq U\). For a locally invertible selected weight, no extra correction is needed. In the critical dyadic case, the possible loss is confined to a specified two-torsion kernel and is at most a factor of two in the selected tensor's order. This is a local finite cochain construction; the additional global current faces and their actual coordinate transports remain outside the proved comparison. Written 2026-10-23.

## The selected coefficient module

The [entry](../ENTRY.md) was read in full. Use

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad I=A\cap\nu^{-1}U,
\qquad C=L\cap\nu^{-1}U,
\qquad Q_\nu=U/C.
\tag{1}
\]

Take the selected normalization \(\nu=n/12\), with \(n>0\), and retain the original-row premise \(A_n\subseteq I_n\). Define finite \(R\)-modules

\[
P=A_n\otimes_R(Q_\nu)_n,
\qquad
e=\sum_i p_i\otimes\overline w_i\in P,
\tag{2}
\]

where \(p_i\in A_n\), \(w_i\in U_n\) are invariant dual bases. The tensor \(e\) is canonical. If \(A_n=0\), its selected value is zero and the correction problem is empty; the nontrivial discussion assumes \(A_n\ne0\).

There is a well-defined selected functional

\[
\boxed{
\beta(a\otimes\overline u)=\frac n{12}B(u,a)\bmod R,
\qquad
\beta(e)=\frac{nd_n}{12}\bmod R.
}
\tag{3}
\]

Indeed, changing \(u\) by \(c\in C_n\) changes its value by \(B(\nu c,a)\in R\). Thus this selected normalization uses \(\nu C\subseteq U\), even when \(n\) is not a local unit. It does not require \(C/12\subseteq U\).

The present argument concerns the chosen finite carrier. It does not extend (3) to arbitrary triples with a dual input. In particular, none of the full-domain integrality criteria in [symmetric cyclic sewing](symmetric-cyclic-sewing.md) is substituted for the finite condition below.

## The actual finite collision operator

At nodal sewing order put

\[
S_0=R[t,t^{-1},(t-1)^{-1}],\qquad\delta=t-1.
\tag{4}
\]

The [cotangent collision construction](cotangent-cyclic-tensor.md#the-conformal-cauchy-current-gives-a-finite-kernel) gives the actual operator

\[
\boxed{
C_G(a)=\frac1{\delta^2}\left(
t^2L_{-2}a-2t(t+1)Ta
+(t^2+4t+1)L_0a
-2(t+1)L_1a+L_2a
\right).
}
\tag{5}
\]

It is the collision state for the finite conformal kernel

\[
G_\omega(s)=\frac{(t-s)^2(1-s)^2}{\delta^2s}.
\]

The five output grades in (5) are respectively \(n+2,n+1,n,n-1,n-2\). Each is retained in the chain, including the scalar output when \(n=2\). Negative grades mean zero.

Define the actual collision-face map

\[
F_G=C_G\otimes1:
P\otimes_RS_0
\longrightarrow
\left(\bigoplus_{j=-2}^{2}A_{n+j}\otimes_R(Q_\nu)_n\right)\otimes_RS_0.
\tag{6}
\]

The fractional correlator on its presented inputs is

\[
\frac1{12}B(u,C_G(a))
=\alpha(t)\frac n{12}B(u,a),
\qquad
\alpha(t)=\frac{t^2+4t+1}{\delta^2}
=1+\frac6\delta+\frac6{\delta^2}.
\tag{7}
\]

Weight orthogonality proves (7) only after the full state (5) has been retained. The off-grade terms still control the kernel of the actual face map. The coefficient of \(\delta^0\) in \(\alpha\) is one, so extracting this finite coefficient retains \(nd_n/12\) without an arithmetic division.

## The exact extra kernel

Work first over \(R\), with the finite operator

\[
\boxed{
F_R=(L_{-2},\,2T,\,n,\,2L_1,\,L_2)\otimes1
}
\tag{8}
\]

from \(P\) to the corresponding direct sum of five output modules. Then

\[
\boxed{\ker F_G=(\ker F_R)\otimes_RS_0.}
\tag{9}
\]

To see this, separate the output grades in (5). The factors \(t\) and \(\delta\) are units. Multiplication by \(t+1\) and by \(t^2+4t+1\) is injective on the polynomial extension of every \(R\)-module: each polynomial is monic. Localization preserves these injections. Flatness of \(S_0\) over \(R\) then gives (9).

Thus the precise new kernel is

\[
\begin{aligned}
K_F=\ker F_R={}&\ker(L_{-2}\otimes1)
\cap\ker(2T\otimes1)
\cap\ker(n:P\to P)\\
&\cap\ker(2L_1\otimes1)
\cap\ker(L_2\otimes1).
\end{aligned}
\tag{10}
\]

The presented functional (7) descends without correction to the actual image of (6) if and only if

\[
\boxed{\beta(K_F)=0.}
\tag{11}
\]

The scalar \(\alpha(t)\) does not weaken (11), since its numerator acts injectively on \((F/R)\otimes_RS_0\) as well.

If \(n\in R^\times\), then \(K_F=0\). In the nontrivial dyadic case \(n=2u\), \(u\in R^\times\), (10) simplifies exactly to

\[
\boxed{
K_F=P[2]\cap\ker(L_{-2}\otimes1)\cap\ker(L_2\otimes1).
}
\tag{12}
\]

The two terms carrying \(2T\) and \(2L_1\) automatically vanish on \(P[2]\). Formula (12) identifies the extra dyadic ambiguity that can appear when the product presentation is replaced by its collision-state image. It is not discarded by observing that (3) was defined on the original selected carrier.

## A value-preserving state-dependent correction

There is more freedom on the selected row than on the entire state domain. The accepted linking duality gives

\[
(Q_\nu)_n^\vee=E_n,
\qquad
E/H_I\cong A/I.
\]

Since \(A_n\subseteq I_n\),

\[
\boxed{E_n=(H_I)_n.}
\tag{13}
\]

Consequently every \(R\)-linear functional \(h:P\to F/R\) is an actual allowed state-dependent linking correction: it is represented by an \(R\)-linear map \(A_n\to(H_I)_n\). This statement is restricted to the selected row, where (13) holds.

Consider the requirements

\[
h(e)=0,
\qquad
(\beta-h)(K_F)=0.
\tag{14}
\]

The first preserves the selected value, and the second makes the corrected functional descend to the collision image. They have the exact finite criterion

\[
\boxed{
\text{A correction satisfying (14) exists}
\quad\Longleftrightarrow\quad
\beta(K_F\cap Re)=0.
}
\tag{15}
\]

For necessity, evaluate (14) on the intersection. For sufficiency, prescribe \(h=\beta\) on \(K_F\) and \(h=0\) on \(Re\). These prescriptions agree precisely when the right side of (15) holds. They define a functional on \(K_F+Re\), which extends to \(P\) because \(F/R\) is an injective \(R\)-module over a DVR. Equation (13) realizes the extension by actual selected-row correction classes.

This is an \(R\)-linear extension argument. After choosing it, extend \(h\) to \(S_0\) by tensoring. No injectivity assertion about \((F/R)\otimes_RS_0\) as an \(S_0\)-module is used.

The correction is indexed by the presented selected state, not necessarily by its fused image alone. A correction that itself factored through \(F_R\) would vanish on \(K_F\) and could not repair a failure of (11). The corrected functional \(\beta-h\), rather than its two separate terms, is what descends.

## A finite descendant-lattice criterion

The criterion (15) can be read directly from actual finite lattices. Define

\[
\boxed{
\mathcal D_n=
L_2U_{n+2}+2L_1U_{n+1}+nU_n
+2T U_{n-1}+L_{-2}U_{n-2}
\subseteq U_n.
}
\tag{16}
\]

Let

\[
\mathfrak a_G=\{r\in R:r\mathcal D_n\subseteq C_n\}.
\tag{17}
\]

Then

\[
\boxed{
\mathfrak a_G=\operatorname{Ann}_R(F_R(e)).
}
\tag{18}
\]

Indeed, coevaluation identifies \((f\otimes1)e\in A_m\otimes U_n\) with the adjoint map \(f^\dagger:U_m\to U_n\). Its image after quotienting the second factor by \(C_n\) is zero exactly when \(f^\dagger(U_m)\subseteq C_n\). The invariant adjoints \(L_j^\dagger=L_{-j}\) applied to the five components of (8) give exactly (16).

Since \(re\in K_F\) if and only if \(rF_R(e)=0\), (15) becomes

\[
\boxed{
\mathfrak a_G\,\frac{nd_n}{12}\subseteq R.
}
\tag{19}
\]

This is a finite cochain-integrality criterion involving only weights \(n-2\) through \(n+2\), the actual Virasoro maps, and the actual quotient lattice \(C_n\). It is strictly a selected-carrier test. It does not demand \(I/12\subseteq A\) or \(C/12\subseteq U\).

Computationally, finite presentations of these five maps and of \(C_n\subset U_n\) determine \(\mathfrak a_G\) by DVR linear algebra. Equivalently, the order of the image tensor \(F_R(e)\) must be large enough to support the torsion scalar \(nd_n/12\). The proof of (15) also gives a finite congruence problem for a correction: impose \(h=\beta\) on kernel generators and \(h(e)=0\).

The original selected tensor has annihilator

\[
\mathfrak a_0=\operatorname{Ann}_R(e)
=\{r:rU_n\subseteq C_n\}.
\tag{20}
\]

If \(n\) is a local unit, (16) contains \(U_n\), so \(\mathcal D_n=U_n\) and \(\mathfrak a_G=\mathfrak a_0\). Criterion (19) is then automatic from (3).

In the critical dyadic case, \(\nu\) is a unit times \(1/2\). Hence

\[
C_n\subseteq2U_n,
\qquad 2U_n\subseteq\mathcal D_n\subseteq U_n,
\]

and therefore

\[
\boxed{
\mathfrak a_0\subseteq\mathfrak a_G
\subseteq(\mathfrak a_0:2).
}
\tag{21}
\]

The collision can lose at most one factor of two in the selected tensor's order. This formulation is valid over ramified DVRs as well: it is an ideal quotient by \(2\), not a claim that the loss is one uniformizer power. The remaining test is exactly (19), or equivalently the restriction in (15).

## The finite cyclic cochain

The local product/collision homotopy supplies the presented two-face diagram

\[
P\otimes S_0
\xrightarrow{\ x\mapsto(x,-F_Gx)\ }
(P\otimes S_0)\oplus\operatorname{im}F_G.
\tag{22}
\]

The first target summand retains the ordered product presentation; the second is its actual collision-state image. This is the selected part of the integral residue identity, with the exactly-one-dual-color spectator retained.

If (19) holds, choose \(h\) as in (14). Put \(\lambda_O=\alpha(t)(\beta-h)\) on the ordered summand, and define

\[
\lambda_C(F_Gx)=\alpha(t)(\beta-h)(x).
\tag{23}
\]

The kernel condition makes (23) well-defined, and \((\lambda_O,\lambda_C)\) annihilates (22). Its selected ordered value is \(\alpha(t)nd_n/12\); extracting \(\delta^0\) retains \(nd_n/12\).

The exactly-one-dual-color cyclic operation transports this diagram to its other two color placements. Extending (23) by that operation gives a cyclic cochain on their finite direct sum. The color placements are disjoint and cyclically permuted, so this uses no averaging by three. All marked-state coordinate operators belonging to that cyclic operation are retained.

This is a finite cyclic coefficient diagram with the displayed local residue homotopies. It does not assert that these copies already form the desired cyclic enhancement of the complete global chiral complex.

One may lift these finite torsion-valued cochains to fractional cochains on the free presented state lattices. Their values on the presentation relations are integral, which is the cochain-integrality assertion. An integral adjustment can make a chosen lift of \(h\) have selected value exactly zero, since the original coevaluation is primitive in \(A_n\otimes U_n\). This does not assert integrality of the selected fractional value itself.

The collision endpoint is retained. If it is killed by passing to a relative quotient, a closed cochain must also vanish on \(\operatorname{im}F_G\). Equation (22) then forces its ordered selected value to vanish as well. Thus the local correction cannot simultaneously erase that endpoint and preserve a nonintegral target value; the corresponding relative period is precisely \(nd_n/12\).

## The original-coordinate Cauchy carrier

There is a stronger finite carrier before changing the selected states to standard Möbius coordinates. The actual nodal auxiliary action computed in [conformal product pairing](conformal-product-pairing.md#the-actual-conformal-product) is

\[
\boxed{
Y_\omega a=L_{-2}a+\frac{t-2}{\delta}Ta
+\frac n{\delta^2}a
+\sum_{j=1}^{n}\frac{(-1)^jt^j}{\delta^{j+2}}L_ja,
\qquad a\in A_n.
}
\tag{24}
\]

Its whole finite Virasoro tail is retained. The normalized presented pairing is \(\delta^{-2}\beta\). Since \(t-2\) is monic and the other displayed geometric factors are units, the exact kernel is the scalar extension of

\[
\boxed{
\ker F_R^{\rm act},\qquad
F_R^{\rm act}=(L_{-2},T,n,L_1,\ldots,L_n)\otimes1.
}
\tag{25}
\]

Thus every correction argument above applies to the actual original-coordinate product face, replacing \(F_R\) by (25) and \(\alpha\) by \(\delta^{-2}\). Its exact descendant lattice is

\[
\boxed{
\mathcal D_n^{\rm act}
=L_2U_{n+2}+L_1U_{n+1}+nU_n
+\sum_{j=1}^{n}L_{-j}U_{n-j},
}
\tag{26}
\]

and the selected correction criterion is

\[
\boxed{
\left\{r\in R:r\mathcal D_n^{\rm act}\subseteq C_n\right\}
\frac{nd_n}{12}\subseteq R.
}
\tag{27}
\]

The lattice (26) contains (16), so its possible selected ambiguity is smaller. At critical dyadic weight the exact kernel is now

\[
P[2]\cap\ker(L_{-2}\otimes1)\cap\ker(T\otimes1)
\cap\bigcap_{j=1}^{n}\ker(L_j\otimes1).
\tag{28}
\]

The ideal bound (21) remains valid. Formula (27) handles the actual product-to-creation-state face with the original selected states; it still does not include the additional main-point and old-current faces of the global cone.

## Scope of the remaining comparison

The operator (5) is written in the standard local coordinates of the finite cotangent collision diagram. It is not the complete global image of the symmetric cone class \(\zeta_n(s)\). That comparison must retain the other main-point action faces, their actual coordinate operators, old-current primitives, and the scalar-unit endpoint. If only \(s\omega\in I\) is permitted in the restricted current problem, the factor \(s\) must also remain; no cancellation of it is supplied here.

Additional actual face maps can enlarge the finite relation and ambiguity modules. They must be inserted before applying the same correction test. In particular, a face whose normalized value no longer factors through (3) requires its own finite condition on \(C_n\); the general inclusion \(C/12\subseteq U\) has not been proved or silently used. The current Chevalley comparison still retains its Shapiro defect, and no Connes operator on that cone is introduced.

The result is the explicit finite criterion (19) and the corresponding selected cyclic cochain when it holds. It neither proves the global selected class is a boundary nor forces the Lin–Pei value to vanish.
