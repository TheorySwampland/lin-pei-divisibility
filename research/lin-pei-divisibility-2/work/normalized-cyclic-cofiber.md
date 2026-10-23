# Normalized cyclic cofiber

Status: the obstruction to a normalized degree-one scalar chain map has a canonical mapping-cone representative and an exact correction criterion. Preserving the raw cyclic pairing pointwise on its whole selected-grade carrier is stronger than preserving its coevaluation value and is generally impossible even when the desired numerical congruence holds. A minimal relative alternative retains that value as a degree-two cofiber period. The integral lift-change cycles remain in the same cofiber as a separate extension class. These constructions apply to the explicit collision diagrams already built; they do not identify those diagrams with native cyclic sewing. Written 2026-10-23.

## Actual correction quotient

The [entry](../ENTRY.md) was reread in full. Keep

\[
M=U/C,\qquad V_\nu=A/I\subseteq M,
\qquad W_\nu=M/V_\nu=U/(C+A).
\tag{1}
\]

The linking dual of \(W_\nu\) is the actual correction module \(H_I\). Since \(C+A\) is an \(A\)-submodule, the quotient

\[
\boxed{A\oplus\epsilon W_\nu}
\tag{2}
\]

is an actual quotient vertex algebra of the cotangent extension, with \(\epsilon^2=0\). Thus the unique dual color can be replaced by \(W_\nu\) in both the fixed-color and color-moving collision diagrams. Integrated labels \(I\oplus\epsilon W_\nu\) and auxiliary states \(A_I^\circ\oplus\epsilon W_\nu\) are stable under the actual products.

This gives a concrete domain for \(H_I\)-valued correction cochains: their pullbacks annihilate the corresponding \(V_\nu\)-colored subcomplex. It is not an enlargement to arbitrary fractional scalar corrections. Moreover,

\[
W_{\nu,0}=0,\qquad W_{\nu,n}=M_n
\tag{3}
\]

under the selected premise \(A_n\subseteq I_n\). Passing to (2) therefore preserves the vacuum reference and does not change the selected grade or its endpoint.

Below, \(X\) denotes the fixed-color relative collision diagram in this correction quotient, and \(Y\) its explicit color-moving enlargement. The same arguments can be made before this quotient if the cochains are required to annihilate \(V_\nu\). These are the constructed current/collision diagrams, with the old source already retained by the relative cone. They are not asserted to model the complete native derived chiral object.

## The selected map and its actual primitive

Let

\[
T=A_n\otimes_R M_n,
\qquad e=\sum_i p_i\otimes\bar w_i,
\qquad \mu=\lambda\frac{nd_n}{12}\pmod R.
\tag{4}
\]

The actual quadratic construction is a linear cycle assignment

\[
q:T[1]\longrightarrow X,
\qquad q(p\otimes\bar u)=\kappa_{\lambda\omega,p}(\bar u).
\tag{5}
\]

Here \(T[1]\) means the carrier placed in homological degree one with zero differential. Equation (5) is not being promoted to a chain map from a larger unspecified cyclic source. The previously established three-color cyclic orbit supplies the scalar functional on this carrier; its comparison with a full global cyclic differential remains additional data.

Write \(j:X\to Y\). The actual product homotopy and color-moving unit primitive provide, on integral lifts, a specified degree-two chain whose boundary is \(jq\). Put

\[
\widetilde T=A_n\otimes_RU_n,
\qquad N=A_n\otimes_RC_n,
\qquad T=\widetilde T/N.
\tag{6}
\]

There is an explicit linear map

\[
\boxed{
h:\widetilde T\longrightarrow Y_2,
\qquad d h=jq\pi,
}
\tag{7}
\]

where \(h\) is the sum of the global product primitive and the colored unit primitive, including their old-current corrections. On the selected lift of \(e\), this is exactly the primitive constructed in [global unit cyclic period](global-unit-cyclic-period.md).

When an input changes by an element of \(N\), the main coefficient vanishes in \(M\), but the integrated dual-label primitive need not vanish. Thus

\[
\boxed{h(N)\subseteq Z_2(Y)}
\tag{8}
\]

is the actual lift-period map, represented by the color-moving chains on states in \(C\). A strict linear primitive on the torsion module \(T\) is not assumed.

## Pointwise normalization is too strong

The original selected-grade cyclic functional is

\[
\ell(p\otimes\bar u)=\lambda\nu B(u,p)\pmod R,
\qquad \nu=n/12.
\tag{9}
\]

Its value on \(e\) is \(\mu\). Every element \(jq(t)\) is a boundary by (7), independently of whether the primitives can be chosen linearly on \(T\). Hence every degree-one cocycle \(F:Y_1\to F/R\) satisfies

\[
\boxed{Fjq=0.}
\tag{10}
\]

Therefore a scalar chain map preserving (9) pointwise can exist only if \(\ell=0\) on all of \(T\). A single invariant dual pair gives

\[
\ell(p_i\otimes\bar w_i)=\lambda\nu\pmod R.
\tag{11}
\]

If \(\lambda\nu\notin R\), this rules out pointwise preservation even when the coevaluation sum \(\mu\) happens to vanish. The failure is not repaired by proving the desired divisibility for \(d_n\).

The viable normalization requirement is consequently weaker: allow an actual state-dependent \(H_I\)-correction on \(T\), but require its value on \(e\) to be zero. On the selected grade every such linear correction is represented by the actual dual module \(H_{I,n}=M_n^\vee\). This is the normalization used by the explicit correction in [the full-face calculation](global-face-correction-period.md), not pointwise preservation of (9).

Let

\[
L=Re\subseteq T,
\qquad \ell_L(re)=r\mu.
\tag{12}
\]

The pair \((L,\ell_L)\) records exactly the selected value that is to be preserved. Replacing it by all of \((T,\ell)\) imposes the impossible extra requirement above.

## A necessary and sufficient cochain correction criterion

For a fixed coefficient calculation, take \(J=F/R\); with the separated-mark parameters retained, take \(J=(F/R)\otimes_R S\) and regard it as an \(R\)-module. It is divisible and therefore injective over the DVR. No injectivity as an \(S\)-module is asserted. The canonical cone formulas below are also \(S\)-linear after scalar extension; when corrections are required to be \(S\)-linear, use \(\operatorname{Hom}_S\) in their criterion and retain that requirement rather than appealing to \(R\)-injectivity.

Suppose a linear degree-one cochain \(\phi\) on the chosen correction diagram has already been normalized on \(q(L)\). The actual family \(\Psi_h\), when its endpoint normalization exists, is such a cochain after a specified extension to the additional color placements. Define the complex of normalization-preserving corrections by

\[
\mathcal K^1
=\{\alpha\in\operatorname{Hom}_R(Y_1,J):\alpha jq(L)=0\},
\]
\[
\mathcal K^r=\operatorname{Hom}_R(Y_r,J)\quad(r\ne1).
\tag{13}
\]

This is a cochain complex because \(jq(L)\) consists of cycles. If further known face values must stay fixed, replace the condition in (13) by vanishing on their specified subcomplex as well. Using the quotient (2) makes the cochains actual \(H_I\)-corrections.

The defect \(d\phi=\phi d_2\) lies in \(Z^2(\mathcal K)\). Its class is independent of the chosen normalized extension \(\phi\), and

\[
\boxed{
\text{there is }\alpha\in\mathcal K^1
\text{ with }d(\phi-\alpha)=0
\quad\Longleftrightarrow\quad
[d\phi]=0\text{ in }H^2(\mathcal K).
}
\tag{14}
\]

This is the exact correction criterion, including the values that are required to remain fixed. It does not posit an ordinary Ward invariant or suppress the known cup defect of \(\Psi_h\).

Choose the actual selected primitive \(H_e=h(\widetilde e)\), so \(dH_e=jq(e)\). Every allowed correction \(\alpha\) in (13) has

\[
(d\alpha)(H_e)=\alpha jq(e)=0,
\]

whereas

\[
\boxed{(d\phi)(H_e)=\mu.}
\tag{15}
\]

Thus evaluation on \(H_e\) is a concrete obstruction period of (14). Its value is unchanged by normalization-preserving corrections. Vanishing of this one period is not, in general, sufficient when other face values have been fixed: the complete class in (14) must vanish.

## The relative obstruction of the color-moving sector

There is a universal formulation that does not begin with an arbitrary scalar extension. Suppose \(f_X\) is a genuine closed degree-one cochain on the fixed-color diagram. This hypothesis requires the current defect to have been filled; it is not supplied by the binary product identities alone.

Use

\[
\operatorname{Cone}(j)_r=Y_r\oplus X_{r-1},
\qquad d(y,x)=(dy+jx,-dx).
\]

Then

\[
\boxed{
\eta_{f_X}(y_2,x_1)=f_X(x_1)
}
\tag{16}
\]

is a canonical degree-two cocycle on \(\operatorname{Cone}(j)\). It represents the connecting obstruction to extending \([f_X]\) across the color-moving sector:

\[
\boxed{
[\eta_{f_X}]=0
\quad\Longleftrightarrow\quad
\text{a closed }f_Y\text{ restricts to }f_X
\text{ up to a cochain homotopy.}
}
\tag{17}
\]

Indeed, a degree-one cochain on the cone is a pair \((f_Y,g_X)\). Its differential equals (16) exactly when \(f_Yd=0\) and \(f_Yj-dg_X=f_X\). Such a homotopy does not alter evaluation on selected cycles. Over the DVR, injectivity of \(J\) permits a strict restriction when the underlying diagram inclusion is degreewise injective. The homotopy-compatible criterion (17) needs neither that additional choice nor a native comparison theorem.

For an endpoint primitive \(dP(v)=j\sigma(v)\), the pair

\[
\gamma_v=(-P(v),\sigma(v))
\]

is a degree-two cone cycle, and

\[
\boxed{\eta_{f_X}(\gamma_v)=f_X(\sigma(v)).}
\tag{18}
\]

Thus the old endpoint period becomes the evaluation of a canonical relative cohomology class. It need not be discarded merely because the endpoint becomes an absolute boundary in \(Y\).

## A cofiber retaining the selected value and lift period

There is a strict relative construction even when a normalized closed \(f_X\) is unavailable. Resolve the selected carrier by the actual free lattices

\[
P_2=N\xrightarrow{\ \mathrm{incl}\ }P_1=\widetilde T,
\qquad H_1(P)=T.
\tag{19}
\]

Define a chain map \(f:P\to Y\) by

\[
f_1=jq\pi,\qquad f_2=0.
\tag{20}
\]

For any functional \(\ell':T\to J\), including a state-corrected one preserving only its value on \(e\), the formula

\[
\boxed{
\widehat\ell':\operatorname{Cone}(f)\longrightarrow J[2],
\qquad
\widehat\ell'_2(y_2,\widetilde t)=\ell'(\pi\widetilde t)
}
\tag{21}
\]

is an actual chain map. It is zero on every \(Y\)-chain component. Its degree-three compatibility is exactly \(\pi N=0\), so no invariant extension or averaging is needed.

It is also the exact obstruction class for the rigid extension problem:

\[
\boxed{
[\widehat\ell']=0\text{ in }H^2\operatorname{Hom}(\operatorname{Cone}(f),J)
\quad\Longleftrightarrow\quad
\exists F\in Z^1(Y;J)\text{ with }Fjq=\ell'.
}
\tag{21a}
\]

A degree-one cochain on this cone is just a degree-one cochain on \(Y\). Its differential equals (21) precisely when it is closed on \(Y_2\) and has the prescribed value on \(f_1(\widetilde T)\). Thus (21a) is a direct chain calculation and requires no universal-coefficient or projectivity shortcut.

The actual primitive gives a cycle

\[
\Gamma_{\widetilde t}=(-h(\widetilde t),\widetilde t)
\in Z_2\operatorname{Cone}(f),
\]

and

\[
\boxed{\widehat\ell'(\Gamma_{\widetilde t})=\ell'(\pi\widetilde t).}
\tag{22}
\]

In particular its selected value is \(\mu\). Changing the integral lift changes \(\Gamma\) by the actual degree-two lift-period class from \(Y\), which (21) annihilates. The value in (22) is therefore lift independent without declaring those lift-period classes zero.

The same cofiber retains the classes themselves. There is an exact sequence

\[
\boxed{
0\longrightarrow H_2(Y)
\longrightarrow H_2\operatorname{Cone}(f)
\longrightarrow T\longrightarrow0,
}
\tag{23}
\]

with the concrete presentation

\[
\boxed{
H_2\operatorname{Cone}(f)
\cong
\frac{H_2(Y)\oplus\widetilde T}
{\langle([h(n)],n):n\in N\rangle}.
}
\tag{24}
\]

The extension class is controlled by the lift-period map \(N\to H_2(Y)\). It vanishes precisely when that map extends to \(\widetilde T\), equivalently when the map (20) is nullhomotopic on its free carrier resolution. Strict descent of a primitive all the way to \(T\to Y_2\) is stronger: it uses the analogous class in \(\operatorname{Ext}^1_R(T,Z_2(Y))\), before quotienting cycles by boundaries. The complementary [lift-period extension](lift-period-extension.md) proves both criteria and the presentation (24).

Scalar duality does not detect all of this distinction. A scalar pushforward of an extension in (23) splits because \(J\) is injective over the DVR. Thus compatible scalar lift periods do not prove that the actual chain primitive descends or that its \(H_2(Y)\)-valued extension splits.

## The selected line gives the smallest source cofiber

If only the coevaluation normalization is to be retained, replace \(T\) in (19)–(24) by \(L=Re\). Let

\[
\mathfrak a_n=\operatorname{Ann}_R(e)
=\{r\in R:rU_n\subseteq C_n\},
\]

and choose a generator \(a_n\) of that ideal. The equality follows by writing \(e\) in an \(A_n\)-basis: its coefficients are the complete dual basis of \(U_n/C_n\). Thus

\[
L\cong R/a_nR,
\qquad
a_nR\longrightarrow R
\tag{25}
\]

is the canonical one-generator free resolution of the normalization line. The actual chosen primitive \(H_e\) gives

\[
a_nH_e\in Z_2(Y),
\]

and its derived lift obstruction is the explicit class

\[
\boxed{[a_nH_e]\pmod{a_nH_2(Y)}\in H_2(Y)/a_nH_2(Y).}
\tag{26}
\]

The line cofiber has the degree-two functional

\[
\widehat\mu_2(y_2,r)=r\mu.
\tag{27}
\]

It is closed because \(a_n\mu=0\), already required for the selected functional to be defined on \(L\). It evaluates \((-H_e,1)\) to \(\mu\) and kills all pure \(Y\)-classes. This is the minimal source-relative alternative preserving exactly the requested normalization, rather than the stronger and generally impossible pointwise pairing (9).

## What a larger scalar target can and cannot change

Adding higher components to a putative map into \(J[1]\) cannot repair (10): that target has no degree-two group in which the primitive can land. More generally, if a chain target \(E\) contains the scalar value through \(\iota:J[1]\to E\), any chain map sending \(jq(e)\) to \(\iota(\mu)\) must satisfy

\[
\iota(\mu)=d_EF_2(H_e).
\tag{28}
\]

Thus \(\mu\) can survive only as a boundary value or a relative period in such a target; it cannot simultaneously remain a nonzero absolute degree-one homology value. The cofiber (27) records it honestly in the next degree while keeping the lift obstruction (26).

This construction is distinct from a scalar geometric cyclic comparison or a Connes operator. It is the universal cofiber of the actual selected collision map and its actual integral lift carrier. A native cyclic sewing theorem would still have to supply the missing equivariant chain comparison and identify the relevant cofiber or obstruction class. No such theorem, no vanishing of \(\mu\), and no erasure of the original Shapiro defect are inferred here.
