# Global product cone homotopy

Status: the actual elliptic two-variable product kernel gives an explicit degree-two collision homotopy for the ordered relative product class. Every correction is an explicit old-current chain. The remaining class is a specified scalar current, with an explicitly computable torsion coefficient in the selected conformal channel. This is a relation in the constructed global collision diagram and its forward-sewn realization, not a claim that the ordinary current Chevalley complex already contains that homotopy or that its Shapiro defect vanishes. Written 2026-10-23.

## Scope and coordinate restoration

The [entry](../ENTRY.md) was reread in full. Retain \(M=Q_\nu\), \(A_I^\circ=R\mathbf1\oplus I_{>0}\), the old and two-mark current complexes \(C,D\), and the cycle \(\kappa_{b,a}(u)\) from [the derived vacuum calculation](derived-vacuum-relative-class.md). Work over the separated-mark ring at any fixed sewing truncation. Write \(D_c=J_c(H_t)\), where

\[
H_t(z)=Z(z/t,Q)-Z(z,Q),
\qquad
J_c(f)=f(z)z^{\mathrm{wt}(c)-1}c\,dz.
\tag{1}
\]

The notation \(D_c\) extends linearly to all \(c\in I\), including scalar states in \(I_0\). Those scalar currents are retained in the compatible paired-operator presentation.

The local three-input product homotopy in [the cotangent calculation](cotangent-cyclic-tensor.md) used the sphere coordinate

\[
s=\frac{z-t}{z-1}.
\]

For \(\delta=t-1\), its fixed-mark coordinate maps are

\[
s=\frac{tv}{\delta+tv},\qquad v=z/t-1,
\qquad
s^{-1}=\frac{x}{x-\delta},\qquad x=z-1.
\tag{2}
\]

The corresponding integral positive-coordinate state operators are

\[
\boxed{
A_t=\left(\frac t\delta\right)^{L_0}e^{-(t/\delta)L_1},
\qquad
B_t=\left(-\frac1\delta\right)^{L_0}e^{\delta^{-1}L_1}.
}
\tag{3}
\]

They transport the auxiliary and main states, respectively. Their adjoint product is exactly the previously computed pairing transport:

\[
\boxed{
B_t^\dagger A_t
=e^{\delta^{-1}T}e^{\delta L_1}
\left(-\frac t{\delta^2}\right)^{L_0}
=R_t.
}
\tag{4}
\]

For example, move the common scaling \((-t/\delta^2)^{L_0}\) across \(e^{-(t/\delta)L_1}\) to obtain \(e^{\delta L_1}\). All divided-positive-coordinate sums are finite on the input. Equation (4) shows why the original states cannot be inserted unchanged in both standard sphere coordinates. The global construction below is already expressed in the original marks \(1,t\), so it retains these transports rather than imposing an unchanged-coordinate pairing.

## The global collision chain

Use the normalized elliptic kernel

\[
\boxed{
K_t(z_1,z_2)
=Z(z_1/z_2,Q)-Z(z_1,Q)+Z(z_2,Q)-Z(t,Q),
\qquad F_t=K_tH_t(z_2).
}
\tag{5}
\]

It is elliptic in each moving variable and satisfies \(K_t(z,t)=H_t(z)\). Its full marked-point face formula and node-chart representatives are established in [the elliptic product kernel calculation](elliptic-product-kernel.md). In particular, the correction \(Z(z_2)-Z(t)\) is necessary: it cancels the second-variable quasiperiod while preserving the original Cauchy action at \(z_2=t\).

For homogeneous \(b\in I_h\), \(a\in I_k\), and \(u\in M_m\), denote by \(\mathcal T_{b,a}(u)\) the actual two-field collision chain with scalar coefficient (5), logarithmic weight factors \(z_1^{h-1}z_2^{k-1}\), main coefficient \(u\), and auxiliary vacuum. Define

\[
C_j(z)=[v^j](1+v)^{h-1}K_t(z(1+v),z),
\]
\[
L_r(z)=[x^r](1+x)^{h-1}K_t(1+x,z),
\]
\[
B_r(z)=[x^r](1+x)^{k-1}K_t(z,1+x)H_t(1+x).
\tag{6}
\]

The actual auxiliary and main actions are

\[
c=Y_ba=\sum_{j=-1}^{h+k-1}C_j(t)b_ja
=c_0\mathbf1+c_+,
\]
\[
X_bu=\sum_{r=-1}^{h+m-1}L_r(t)b_ru.
\tag{7}
\]

The full collision boundary has the four nonzero faces

\[
\begin{aligned}
d_{\mathrm{coll}}\mathcal T_{b,a}(u)
={}&[D_b;u\otimes a]
+\sum_{r=-2}^{k+m-1}[J_b(B_r);a_ru\otimes\mathbf1]\\
&-\sum_{r=-1}^{h+m-1}[J_a(H_tL_r);b_ru\otimes\mathbf1]\\
&-\sum_{j=-1}^{h+k-1}[J_{b_ja}(H_tC_j);u\otimes\mathbf1].
\end{aligned}
\tag{8}
\]

The omitted moving-\(b\)-to-auxiliary face is zero by the vacuum creation identity. The second line of (8) is the main-\(b\) face; the second term of the first line is the main-\(a\) face, whose coefficient has a genuine double pole before the main residue is taken.

## Three explicit old-current corrections

Define the following chains in the old current complex \(C_1\):

\[
\boxed{
\Omega_a(u)=\sum_{r=-2}^{k+m-1}[J_b(B_r);a_ru],
}
\tag{9}
\]

\[
\boxed{
\Omega_b(u)
=\sum_{r=-1}^{h+m-1}
[J_a(H_t(L_r-L_r(t)));b_ru],
}
\tag{10}
\]

\[
\boxed{
\Omega_f(u)
=\sum_{j=-1}^{h+k-1}
[J_{b_ja}(H_t(C_j-C_j(t)));u].
}
\tag{11}
\]

These are genuinely old currents, not merely currents whose auxiliary vacuum action is zero.

* The coefficients \(B_r(z)\) have poles only at the old mark \(z=1\). They are regular at \(z=t\).
* Every \(L_r(z)-L_r(t)\) vanishes at \(z=t\); it cancels the simple pole of \(H_t(z)\) there.
* Every \(C_j(z)-C_j(t)\) has the same property. The fused face has only a simple auxiliary pole, so no uncomputed higher principal part remains.

Their node regularity follows from the explicit kernel and Hasse coefficient expansions cited above. All labels remain in \(I\), and all sums are finite on the indicated states. No saturation, PBW, or flatness assertion is used here.

For an explicit view of the first main face, its two lowest coefficients are

\[
B_{-2}=-1,\qquad B_{-1}=-k.
\tag{12}
\]

Thus \(\Omega_a\) begins with

\[
-[J_b(1);a_{-2}u]-k[J_b(1);a_{-1}u].
\tag{13}
\]

These terms cannot be removed merely because their weights do not contribute to a chosen scalar projection.

Set

\[
\boxed{\Omega_{b,a}(u)=\Omega_a(u)-\Omega_b(u)-\Omega_f(u).}
\tag{14}
\]

Substitution of (7) and (9)–(11) into (8) gives the exact chain identity

\[
\boxed{
\begin{aligned}
d_{\mathrm{coll}}\mathcal T_{b,a}(u)
={}&[D_b;u\otimes a]
-[D_a;X_bu\otimes\mathbf1]
-[D_{c_+};u\otimes\mathbf1]\\
&-[D_{c_0\mathbf1};u\otimes\mathbf1]
+i\Omega_{b,a}(u).
\end{aligned}
}
\tag{15}
\]

This is the requested global completion of the local ordered-minus-fused relation: the omitted main-point terms are exactly (9) and (10), and the change from the local fused section to the original Cauchy section is exactly (11).

## The cone homotopy and its retained scalar current

Write

\[
\mathcal O_{b,a}(u)
=(X_aX_b+X_{c_+}-c_0)u.
\tag{16}
\]

The original relative cycle is

\[
\kappa_{b,a}(u)
=\left(
[D_b;u\otimes a]
-[D_a;X_bu\otimes\mathbf1]
-[D_{c_+};u\otimes\mathbf1],
\mathcal O_{b,a}(u)
\right).
\tag{17}
\]

The scalar-current chain

\[
\boxed{
\sigma(c_0,u)
=\bigl([D_{c_0\mathbf1};u\otimes\mathbf1],0\bigr)
}
\tag{18}
\]

is closed: its separate main and auxiliary actions are \(-c_0\) and \(+c_0\). Their sum is zero, but the paired current itself is retained.

The global residue identity \(d_{\mathrm{glob}}d_{\mathrm{coll}}=0\), applied to (15), gives

\[
\boxed{d\Omega_{b,a}(u)=\mathcal O_{b,a}(u).}
\tag{19}
\]

Indeed, the differential of the first three terms in (15) is \(-i\mathcal O_{b,a}(u)\), the scalar term has zero differential, and vacuum insertion is injective on coefficient modules. Equation (19) supplies an explicit old primitive, rather than merely inferring that one exists from the ordinary coinvariant isomorphism.

Use the same cone convention \(\partial(y,x)=(dy+ix,-dx)\), now in the finite global collision enlargement containing the source \(\mathcal T\). Equations (15) and (19) give

\[
\boxed{
\partial\bigl(\mathcal T_{b,a}(u),-\Omega_{b,a}(u)\bigr)
=\kappa_{b,a}(u)-\sigma(c_0,u).
}
\tag{20}
\]

Thus the actual binary product class maps to a specified unit-current class under this collision comparison. It is not declared zero.

On the normalization before sewing, the kernel has nonzero node jets. The paired branch-current faces determined by those jets must be retained in (15)–(20); in the accepted forward-sewn realization they cancel through the full opposite-coordinate action and \(Q\)-weighted coevaluation. Neither branch is set to zero individually, and critical-grade projection before that pairing is not used. See [the node and sewing scope of the kernel construction](elliptic-product-kernel.md#sewing-scope-and-comparison).

The source \(\mathcal T\) is a degree-two collision chain with an actual diagonal OPE pole. It is not an ordinary Chevalley wedge of two independent global currents. Consequently (20) does not prove vanishing in the unextended current cone. It also does not identify that finite integral collision enlargement with the complete native derived chiral pushforward. In particular, the Shapiro defect in

\[
\operatorname{Cone}(j)\longrightarrow\operatorname{Cone}(i)
\longrightarrow C_\bullet(\mathfrak g_2,M\otimes K)[1]
\]

remains part of the comparison. Under its existing first-homology quotient, (20) compares the actual relation
\((D_bD_a-D_{c_+}-c_0)v\) with the scalar relation \((D_{c_0\mathbf1}-c_0)v\); it does not justify replacing the entire native complex by that quotient.

## Orientation and symmetric relation

Repeat (20) with \(a,b\) exchanged. The symmetric sum maps to

\[
\sigma\!\left(\operatorname{pr}_0(Y_ba+Y_ab),u\right),
\tag{21}
\]

with the corresponding explicit sum of old primitives. This statement requires no division by two and retains its unit-current remainder.

The orientation sign is essential when using a Fay identity. For the two moving inputs,

\[
\mathcal T_{a,b}(F(z_1,z_2))
=-\mathcal T_{b,a}(F(z_2,z_1)).
\tag{22}
\]

Accordingly, an identity for \(F(z_1,z_2)+F(z_2,z_1)\) controls the difference of the two oriented product homotopies, hence the antisymmetric current relation. It does not by itself make the symmetric class in (21) zero. The ordinary product of two Cauchy kernels on that side of the Fay relation supplies the familiar Chevalley commutator chain; its old-pole correction terms remain old chains.

## The selected conformal remainder

Let \(b=\lambda\omega\in I\), \(a=p_i\in A_n\subseteq I\), and \(u=w_i\in U_n\), with dual bases as before. Write \(f_{2,j}(t,Q)\) for the auxiliary coefficient of the conformal Cauchy current. Then

\[
c_{i,0}=\lambda f_{2,n+1}(t,Q)L_np_i.
\tag{23}
\]

For \(n\ge2\), let

\[
q_n=L_{-n}\mathbf1=T^{(n-2)}\omega\in A_n.
\tag{24}
\]

Invariant duality gives the exact vector identity

\[
\sum_i(L_np_i)w_i=q_n.
\tag{25}
\]

Write \(\nu=u_0/d\), where \(u_0\in R^\times\), so \(I_0=dR\mathbf1\). Each scalar in (23) belongs to \(dR\), and the selected sum of (18) is therefore

\[
\boxed{
\sum_i\sigma(c_{i,0},w_i)
=\left(
[D_{d\mathbf1};v_n\otimes\mathbf1],0
\right),
\qquad
v_n=\frac{\lambda f_{2,n+1}}d\,q_n\pmod C.
}
\tag{26}
\]

The coefficient is integral in \(U\): the condition \(\lambda\omega\in I\) gives \((\lambda/d)\omega\in U\), and divided translation preserves \(U\). It is killed by \(d\), since \(\lambda q_n\in I_n\subseteq C_n\). For \(n=1\), the same contraction is zero because \(L_{-1}\mathbf1=0\).

One cannot move the factor \(d\) out of the current label and replace \(D_{d\mathbf1}\) by the forbidden \(D_{\mathbf1}\). Equation (26), rather than the unfactored identity \(\sum_i c_{i,0}w_i\in A_n\), is the correct tensor over the allowed scalar-current lattice.

There is also a concrete linking test for the coefficient. For \(e=\nu a+l+A\in E_n\),

\[
\boxed{
B(v_n,e)
=\frac{\lambda f_{2,n+1}}d
\bigl(\nu B(q_n,a)+B(q_n,l)\bigr)\pmod R.
}
\tag{27}
\]

In particular,

\[
B(q_n,q_n)=12n\binom{n+1}{3}
\tag{28}
\]

by the \(\mathfrak{sl}_2\) divided-translation identity for the quasiprimary conformal vector. Pairing (26) with \(e=\nu q_n+A\) yields

\[
\boxed{
B(v_n,\nu q_n+A)
=\lambda f_{2,n+1}\frac\nu d\,
12n\binom{n+1}{3}\pmod R.
}
\tag{29}
\]

This can show that \(v_n\) itself is nonzero in \(Q_\nu\). For example, conditionally at residue characteristic three with \(n=2\), \(\nu=1/6\), \(d=3\), and \(\lambda\) a unit satisfying \(\lambda\omega\in I\), the value is \((4\lambda/3)f_{2,3}\); its nodal coefficient is nonintegral because \(f_{2,3}(t,0)=t^2/(t-1)^4\) is a geometric unit. This is a lattice calculation under the stated premises, not a construction of a target family or a claim about the homology class of (26).

The displayed linking functional has not been shown current-invariant. Thus nonzero \(v_n\) does not prove that its scalar-current cycle survives the full collision or native complex. Killing that cycle still requires an actual allowed unit degeneracy, an \(I\)-current primitive, or an additional comparison preserving the selected normalization. The global homotopy (20) identifies this remaining task explicitly; it does not perform it by discarding the scalar-current lattice.

The subsequent [global unit cyclic period](global-unit-cyclic-period.md) constructs an actual relative primitive after allowing the dual color to move into an integrated field. It uses \(d\mathbf1\) and the integral lift \(v_n\), without adjoining \(D_{\mathbf1}\) or dividing by \(d\). The endpoint is therefore contracted in that specified colored collision enlargement. A normalized relative cochain compatible with the selected ordered cyclic value is still missing: its computed period on the new primitive is the selected value itself. This does not erase the original fixed-color Shapiro defect or identify the enlargement with native cyclic sewing.
