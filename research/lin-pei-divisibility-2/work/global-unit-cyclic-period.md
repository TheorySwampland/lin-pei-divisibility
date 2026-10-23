# Global unit cyclic period

Status: the exact scalar-current endpoint now has a genuine global relative primitive after the dual color is allowed to move into an integrated field. The primitive keeps the label \(d\mathbf1\), uses the already integral selected dual state, and introduces no division by \(d\). There is also an explicit family of actual \(H_I\)-valued corrections compatible with every binary main-point face. Its remaining current and colored-collision periods are computable, rather than supplied by an assumed ordinary invariant. Moving-mark and ternary collision relations give further exact transgressions, but retain their collision periods and other faces. Extension of the normalized selected pairing through the colored primitive, and comparison with native cyclic sewing, remain unproved. Written 2026-10-23.

## Scope and the endpoint

The [entry](../ENTRY.md) was reread in full. Keep

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\quad I=A\cap\nu^{-1}U,
\quad C=L\cap\nu^{-1}U,
\quad M=U/C,
\quad I_0=dR\mathbf1.
\tag{1}
\]

The nontrivial arithmetic normalization is \(\nu=n/12\), with \(A_n\subseteq I_n\). The selected conformal label must satisfy \(\lambda\omega\in I\). Write

\[
q_n=T^{(n-2)}\omega=L_{-n}\mathbf1,
\qquad
v_n(t,Q)=\frac{\lambda f_{2,n+1}(t,Q)}d q_n\in U\otimes S
\quad(n\ge2).
\tag{2}
\]

The integrality of (2) is already proved by the scalar-product dual-basis sum. Its class satisfies \(d\bar v_n=0\). For \(n=1\), the endpoint is zero because \(L_{-1}\mathbf1=0\).

The preceding [global product homotopy](global-product-cone-homotopy.md) gives

\[
\partial H_n=\kappa_n-\sigma_n,
\qquad
\sigma_n=([D_{d\mathbf1};\bar v_n\otimes\mathbf1],0),
\tag{3}
\]

where \(H_n\) includes all three old-current correction families. No replacement of the current label \(d\mathbf1\) by \(\mathbf1\) is made.

## An actual colored global primitive

Use the genuine cotangent vertex algebra \(W=A\oplus\epsilon U\), with \(\epsilon^2=0\). Since \(C\) is an \(A\)-submodule, \(\epsilon C\) is a vertex ideal. The following are actual coefficient modules for the indicated integrated ideal:

\[
\boxed{
J=I\oplus\epsilon U,
\qquad W_{\rm main}=A\oplus\epsilon M,
\qquad W_{\rm aux}=A_I^\circ\oplus\epsilon U.
}
\tag{4}
\]

Take the component with exactly one dual color among fields and coefficient states. The old source remains the \(I\)-labelled complex on \(\epsilon M\); no old current with a dual label is required below. Allowing a dual label in a moving field is a specified enlargement of the fixed-color collision diagram.

Let

\[
H_t(z)=Z(z/t)-Z(z),
\quad
K_t(z,w)=Z(z/w)-Z(z)+Z(w)-Z(t),
\]
\[
\boxed{
\mathcal G_t(z,w)
=H_t(w)\bigl(Z(z/w)-Z(z/t)+Z(w)-Z(t)\bigr).
}
\tag{5}
\]

This is the difference of the already constructed global product kernel \(K_t(z,w)H_t(w)\) and the product \(H_t(z)H_t(w)\). It is integral and elliptic in both variables and has the controlled node charts of those two kernels.

For a homogeneous positive-weight lift \(v\in U_k\), form the genuine two-field collision chain \(\mathcal P(v)\) with labels \((d\mathbf1,\epsilon v)\), both marked coefficient states equal to the genuine \(A\)-vacuum, and coefficient (5). Put

\[
E_d=d\mathbf1\,\frac{dz}{z},
\qquad
\Omega(v)=-[E_d;\epsilon(T+k)\bar v].
\tag{6}
\]

The complete marked and collision residue calculation gives

\[
\boxed{
d_{\rm coll}\mathcal P(v)
=[D_{d\mathbf1};\epsilon\bar v\otimes\mathbf1]+i\Omega(v),
\qquad d\Omega(v)=0.
}
\tag{7}
\]

The auxiliary second-variable face vanishes because the bracket in (5) vanishes at \(w=t\). Its first-variable main face is regular. Its first-variable auxiliary face is \(+d[D_{\epsilon v};\mathbf1\otimes\mathbf1]\), and its diagonal face is the opposite term. Their cancellation uses the actual product \((d\mathbf1)_{-1}\epsilon v=d\epsilon v\). The remaining main face is exactly (7), including both \(Tv\) and \(kv\). The [colored unit-current primitive](colored-unit-current-primitive.md) supplies the full formula and its node scope.

Thus the cone has an actual integral primitive

\[
\boxed{
\partial\bigl(\mathcal P(v),-\Omega(v)\bigr)
=([D_{d\mathbf1};\epsilon\bar v\otimes\mathbf1],0).
}
\tag{8}
\]

Applying (8) to the already integral state (2) kills the relative endpoint in this colored collision enlargement. Combining it with (3) gives a specified primitive of the image of \(\kappa_n\) there. Neither source in this calculation is silently replaced by an ordinary Chevalley degree-two chain. The original Shapiro comparison defect and the identification with the full native derived complex remain separate.

The assertion is relative: in the absolute two-mark complex, the endpoint is identified with \(-i\Omega(v)\). The old coefficient has the exact zero-mode identity

\[
o((T+k)v)=0,
\tag{9}
\]

so an ordinary sewn zero-mode trace kills it. Equation (9) does not construct the required fractional higher pairing on \(\mathcal P(v)\).

## The cost of moving the color

No scalar-current lattice has been saturated in (8). The additional operation is the actual dual field \(D_{\epsilon v}\), with its color allowed to move between the main module, the auxiliary module, and a moving field. It is distinct from replacing \(dR D_{\mathbf1}\) by \(R D_{\mathbf1}\), whose [nonflat scalar-current comparison](scalar-current-saturation.md) retains a torsion cone class.

If \(v\) is changed by \(c\in C_k\), the two primitives differ by the explicit degree-two cycle

\[
\boxed{\bigl(\mathcal P(c),0\bigr).}
\tag{10}
\]

The relative boundary and its vanishing are therefore lift independent. A higher pairing on the primitive still needs compatible periods on (10). One can instead use the quotient vertex algebra \(A\oplus\epsilon M\) for the dual labels and auxiliary states as well; this makes the primitive linear directly in \(\bar v\). That quotient does not automatically inherit the perfect integral cotangent pairing or the selected fractional pairing on every new chain.

In particular, the selected `/12` descent already proved on the conformal cyclic carrier does not imply descent on all the new dual-color faces. The selected theorem and its even dyadic scope are retained; its domain is not enlarged without a separate check.

## A functional on all binary faces

The [global face correction calculation](global-face-correction-period.md) constructs an explicit candidate that handles every binary main-point correction without assuming an ordinary Ward-invariant extension. For an allowed current \(J\), an auxiliary state \(a\in A_I^\circ\), and a linking correction \(h\in H_I\), put

\[
\tau_J(a)=\frac{\operatorname{pr}_0(Y_Ja)}d\in S,
\]
\[
\boxed{
\Psi_h([J;u\otimes a])
=\tau_J(a)B(u,h)\pmod R.
}
\tag{11}
\]

The division is an integral operation on the scalar ideal \(I_0=dR\): every auxiliary scalar output of an \(I\)-current lies in that ideal. The pairing with \(u\in U/C\) is the actual linking duality.

An old current kills the auxiliary vacuum, so (11) vanishes on every old \(\Omega_a,\Omega_b,\Omega_f\) face. For \(Y_ba=c_0\mathbf1+c_+\), it gives

\[
\boxed{
\Psi_h(\kappa_{b,a}(u))
=\Psi_h(\sigma(c_0,u))
=\frac{c_0}{d}B(u,h)\pmod R.
}
\tag{12}
\]

Consequently it respects all the displayed binary product homotopies, including their scalar endpoints.

It is not automatically closed on the current differential. With the ordered Chevalley sign convention, its exact degree-two defect is

\[
\boxed{
\Psi_h d_2([J,K;u\otimes a])
=\tau_J(a)B(X_Ku,h)
-\tau_K(a)B(X_Ju,h)\pmod R.
}
\tag{13}
\]

The auxiliary terms cancel by the actual current commutator identity. Formula (13) is a concrete cup/Bockstein obstruction. It is not set to zero by positing a full ordinary invariant correction; that premise is unavailable in the obstructed quarter-Ward situation.

For the selected endpoint, put \(v_0=(\lambda/d)q_n\) and \(\mu=\lambda nd_n/12\). The finite perfect linking supplies \(h_0\in H_{I,n}=E_n\) with

\[
B(v_0,h_0)=\mu
\tag{14}
\]

exactly when \(\operatorname{Ann}_R(v_0)\mu=0\) in \(F/R\). Its nodal coefficient makes \(f_{2,n+1}\) a unit in the separated-mark sewing ring, so set \(h_t=f_{2,n+1}^{-1}h_0\). Then (11) assigns the same selected value \(\mu\) to \(\kappa_n\) and \(\sigma_n\).

The associated correction on a selected label \(p\) is

\[
\boxed{
\lambda\nu p-\frac{c_0(p)}d h_t\in H_{I,n}.
}
\tag{15}
\]

Its selected coevaluation is zero by (14). This gives an actual state-dependent correction preserving the selected value and compatible with every old binary face. The remaining obstruction is (13) and extension through new collision chains, not an unspecified adjustment of the earlier finite face map.

## The period imposed by the new primitive

Any ordinary degree-one cocycle on the larger collision complex must vanish on the boundary (8). Therefore an ordinary extension retaining the values (12) must satisfy

\[
\boxed{B(v_n,h_t)=0\pmod R.}
\tag{16}
\]

If it has been normalized as in (14), this value is exactly \(\mu\). Thus the colored primitive is now explicit, while the obstruction to extending that normalized cochain across it is the selected period itself. This does not prove \(\mu=0\): the existence of the required normalized extension has not been established. A total cyclic cochain with higher components has a different equation: once an actual Connes operator exists, \(\phi_0(bP)=-\phi_1(BP)\). The [mixed endpoint calculation](mixed-cyclic-endpoint-period.md) makes that distinction precise; no such operator on the present chiral primitive is inferred here.

There is a useful relation already within the original \(I\)-labelled collision diagram. A finite global jet interpolation constructs an allowed current whose main action on weight \(m\) is \(\lambda L_0\) and whose auxiliary vacuum creation lies in \(I\). Combine its central-current two-field relation with the actual unit-product collision homotopy. The result is

\[
\boxed{\lambda m\,[\sigma(u)]=0}
\tag{17}
\]

in that relative collision homology. Its old corrections are again scalar-labelled chains and are retained. The interpolation matches the scalar logarithmic-frame jet \((z-1)/z\); the actual current coefficient then has main action \(\lambda L_0\). It can be lifted through a fixed sewing truncation using the same integral auxiliary-pole interpolation as before.

The finite interpolant and its inverse jet matrix through any fixed sewing order are given in [the full-face calculation](global-face-correction-period.md). If \(\lambda m\) is a local unit, (17) contracts the endpoint without the extra dual-color channel. In the critical even dyadic case it does not permit cancellation of the even factor. Evaluating (17) on the normalized family (11) gives the explicit period \(\lambda n\mu\), a necessary condition for closing its current defect. Relation (8) supplies the stronger condition (16) after the actual color-moving enlargement. Neither condition is assumed automatically.

## Moving the mark retains a boundary period

The [moving-mark transgression](moving-mark-transgression.md) treats every face of (3) with the strict connection

\[
\nabla_t=\partial_t+t^{-1}(T+L_0)_{\rm aux}.
\tag{18}
\]

For \(m=n+1\), the scalar endpoint coefficient has an explicit integral numerator \(G_m\) satisfying

\[
\partial_tG_m=m f_{2,m}.
\tag{19}
\]

A parameter primitive in the retained unit-current coefficient carrier exists exactly when

\[
\boxed{
\lambda q_n\in d(n+1)U_n+dC_n.
}
\tag{20}
\]

This is automatic for critical even dyadic \(n\), since \(n+1\) is then a unit. When it holds, the global quadratic relation times \(dt\) has a genuine parameter de Rham transgression. In a labelled presentation the derivative of \(D_{d\mathbf1}\) retains its explicit translation-null and old-current terms.

The parameter primitive does not erase the selected period. The ordered conformal coefficient satisfies

\[
f_{2,1}=\partial_t\bigl[t(1-2S_1-Z(t,Q))\bigr],
\]
\[
\operatorname{Res}_{t=1}t(1-2S_1-Z(t,Q))\,dt=-1.
\tag{21}
\]

Thus its normalized primitive retains \(-\lambda nd_n/12\) at the collision boundary. Similarly,

\[
\operatorname{Res}_{t=1}(G_m/m)\,dt=(-1)^m,
\tag{22}
\]

retaining the scalar-current endpoint in its own primitive. These are boundary periods of the primitives, not residues of their exact derivatives. Parameter exactness and a normalization-preserving relative cyclic extension remain different assertions.

## The next actual collision relation

The [ternary collision kernel](ternary-collision-kernel.md) constructs the genuine global degree-three chain with kernel

\[
K_t(x,y)K_t(y,z)H_t(z).
\tag{23}
\]

Its differential retains the two adjacent OPE faces, the regular nonadjacent OPE face, and all main-point faces, including their double poles. For conformal outer labels \(\lambda\omega,\eta\omega\in I\), the nonadjacent face contains

\[
\lambda\eta\bigl(T\omega,\ 2\omega,\ 12n\mathbf1\bigr)
\tag{24}
\]

with explicit integral Hasse kernels. The central term's coefficient relative to the allowed label \(d\mathbf1\) is

\[
\boxed{12n\lambda\eta/d.}
\tag{25}
\]

It can be a unit when \(n,\lambda,\eta\) are local units. In the critical even dyadic case it is divisible by the square of the selected scalar-current denominator, and does not improve the endpoint's known annihilation. The other terms in (24), adjacent-face corrections, and main-point faces cannot be discarded in either case.

The six-orientation Fay identity is also retained with its constant and pole terms. Without an auxiliary root it contributes an old chain; adding that root creates the genuine unit and main faces in (23). Hence the scalar factor twelve in the kernel identity is not by itself a cyclic primitive of \(\sigma_n\).

## Why local integrality does not identify the selected period

When \(n\) is a local unit, the chosen generator \(d\) of \(I_0\) satisfies \(d/12\in R\). Consequently the ordinary cotangent sphere correlator divided by twelve is indeed integral on the new state domain carrying the explicit label \(d\mathbf1\): its values have the form

\[
\frac d{12}B(v,a),\qquad v\in U,\ a\in A.
\tag{26}
\]

This applies to the primitive and lift-change state domains. There is no additional integrality obstruction to that ordinary sphere functional there. For the actual positive-weight primitive with its vacuum coefficient states, its scalar value is

\[
\frac1{12}\mathcal C(d\mathbf1,\epsilon v,\mathbf1)
=\frac d{12}B(v,\mathbf1)=0.
\tag{27}
\]

Its cyclic rotations have the same value. Thus this extension does not assign the selected value \(\mu\) to the scalar endpoint.

The functional that does assign \(\mu\) is the different full-face candidate (11). Its normalization first extracts the auxiliary scalar and divides by \(d\). On \(\sigma_n\), that operation cancels the factor protecting (26):

\[
\tau_{D_{d\mathbf1}}(\mathbf1)=1,
\qquad
\Psi_{h_t}(\sigma_n)=B(v_n,h_t)=\mu.
\tag{28}
\]

The fact that \(d/12\) is integral therefore says nothing about the current defect of \(\Psi_{h_t}\). The actual scalar/Euler test in (13) and (17) evaluates that defect to \(\lambda n\mu\). If \(\lambda n\) is a local unit, a nonzero \(\mu\) already prevents this normalized assignment from being a cocycle before the colored primitive is adjoined. After adjoining (8), its boundary period is the full \(\mu\).

The source of the desired number is the ordered selected tensor \(\sum_i\lambda\omega\otimes p_i\otimes\epsilon w_i\), whose sphere correlator is \(\mu\) after division by twelve. Sending its unrotated input to \(\kappa_n\) is a defined linear construction, but it is not yet a normalized cyclic chain map preserving that correlator. The actual global differential includes the main-point and fused faces as well as the ordered face; retaining only the latter's selected grade is not a chain operation. The candidate (11) assigns values to those faces, but its explicit defect (13) shows precisely where that assignment fails to provide the required chain comparison.

Ordinary sewing of the full cotangent algebra does not repair this mismatch. A full \(W\)-handle coevaluation contributes one dual color. With an additional external \(\epsilon v\), the resulting sphere contraction has two dual colors and vanishes because \(\epsilon^2=0\); it is not the original one-dual selected contraction. Equivalently, a dual-state field is off diagonal between the two colors and has zero full \(W\)-trace. Using instead an original-\(A\) sewn trace for that dual field requires its own colored row comparison. Local integrality of (26) does not establish that comparison or identify its grade extraction with (28).

Thus the ordinary cotangent sphere functional extends on the new primitive domain when \(d/12\in R\), but it is not the normalized relative cochain needed to carry the selected period through the global cone. The obstruction is the concrete normalization and chain-map mismatch (27)–(28), together with the computed current period, rather than a generic absence of local integrality.

## Remaining normalized comparison

The scalar endpoint has now been contracted by the explicit colored global collision chain (5), and its old correction is specified. The family (11) covers every old binary face and normalizes the endpoint when the finite linking condition (14) permits it. Equations (13), (16), and (17) state the resulting current and collision periods precisely. The parameter and degree-three constructions supply additional actual homotopies while retaining their boundary data.

What remains is a single normalized cyclic comparison assigning compatible values to all these chains and lift periods and identifying that assignment with the actual native sewn bimodule. It cannot be obtained by assuming a full ordinary quarter-invariant, by deleting the collision polar part of a parameter primitive, or by treating the color-moving enlargement as an already established native quasi-isomorphism. No Connes operator on the original current cone and no vanishing of \(nd_n/12\) are inferred from the explicit endpoint primitive alone.

The subsequent [scalar cyclic comparison](scalar-cyclic-comparison.md) constructs an actual integral logarithmic cyclic lift and its nodal homotopy, exhibits the exact torsion lost under scalar-unit normalization, and retains its period in a degree-two comparison cone. The [selected cofiber calculation](normalized-cyclic-cofiber.md) separately gives the minimal relative object for the actual selected collision map and its lift-period extension. These sharpen the missing comparison without assuming that the scalar cyclic model already is the native chiral one.
