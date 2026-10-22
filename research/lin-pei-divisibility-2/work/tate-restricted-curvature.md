# Restricted curvature of the Tate Ward connection

Research date: 2026-10-23. Status: the actual integral Tate Ward connection has zero restricted curvature modulo \(pR\), for \(p=2,3\), on its global Ward quotient. This includes ramified coefficient DVRs; reduction is modulo the rational prime, not merely the uniformizer. The proof lifts the curvature field to an original integral global current, so it does not enlarge the relation module after reduction. As a consequence, the fourfold ramified divided insertion agrees with the first-order insertion modulo four on the entire Ward quotient. No norm cancellation or Lin–Pei conclusion is asserted.

Continuation: [Ward linking comparison](ward-linking-comparison.md#an-explicit-lift-on-the-ward-presentation) now proves that the divided operators constructed below preserve the original relation module: \(\alpha_2=\alpha_3=0\). The explicit global-current chain lift resolves that descent question. It does not identify this zero obstruction with the separate colored-row linking class.

The [entry](../ENTRY.md) was reread in full. The accepted inputs are the [coordinate hull](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md), including its full positive and negative coordinate distributions, and the [proper Tate Ward construction](tate-global-euler-lift.md). Their unchanged proofs are not rechecked. The new work concerns the restricted operation, the lifting of its global current, and the resulting divided comparison.

## The integral relation module

Let \(R\) be the coefficient DVR at \(p=2\) or \(p=3\), put \(A=R[[Q]]\), and let \(M\) be the coordinate hull. Write

\[
\widehat E=M[[Q]]
\]

for the completion in which each coefficient has finite conformal support. Let \(I_R\) be the closed span of the residue actions of actual global regular currents on the proper one-pointed Tate curve, and put

\[
\mathcal H_R=\widehat E/I_R.
\tag{1}
\]

No flatness or torsion-freeness of \(\mathcal H_R\) is assumed.

Use the notation of the accepted Tate construction:

\[
\begin{aligned}
D&=Q\partial_Q,\\
Z(z,Q)&=\frac z{z-1}
-\sum_{s\ge1}\frac{Q^s}{1-Q^s}(z^s-z^{-s}),\\
v&=D-Zz\partial_z,\\
F(u,Q)&=(1+u)Z(1+u,Q),\qquad u=z-1,\\
\nabla&=D+\operatorname{Res}_{u=0}F(u,Q)Y(\omega,u)\,du.
\end{aligned}
\tag{2}
\]

The lift \(v\) is globally defined away from the identity and is logarithmically regular at the node. The operator \(\nabla\) preserves \(I_R\).

In what follows,

\[
S=R/pR
\tag{3}
\]

is allowed to be nonreduced. All characteristic-\(p\) assertions are made over this ring.

## The restricted coordinate action

For the Witt derivations \(e_m=u^{m+1}\partial_u\), the coordinate-action convention is \(e_m\mapsto-L_m\). The scalar Virasoro cocycle is

\[
2n(m^3-m)\delta_{m+r,0}.
\tag{4}
\]

It vanishes modulo \(pR\) for both \(p=2\) and \(p=3\). At three this uses the integer divisibility \(3\mid m^3-m\), not division by three in \(R\).

The full coordinate hull carries the integral positive and negative coordinate distributions, with the accepted Bott central extension. That extension splits on each pure coordinate subgroup. Each basis vector \(e_m\) belongs to one of these subgroups, including the scaling subgroup for \(m=0\). Differentiating the group action in characteristic \(p\) therefore gives

\[
\boxed{
L_m^p=
\begin{cases}
L_{pm},&p\mid m,\\
0,&p\nmid m
\end{cases}
\quad\text{on }M/pM.
}
\tag{5}
\]

Here the restricted power of \(e_m\) is its \(p\)-fold composition as a derivation. The scalar central part of its lift is zero because the relevant pure subgroup is split. Once (4) vanishes, the restricted-power identity on arbitrary finite linear combinations follows from the Jacobson sum formula. There is no extra mixed central term: the difference of two restricted lifts with the same bracket is Frobenius-linear and has already vanished on the basis.

This argument includes characteristic two directly. For comparison, the odd-characteristic restricted Virasoro convention appears in [Jiao–Li–Mu, equation (1.1)](https://arxiv.org/html/1711.00985#S1). That source's \(p>2\) hypothesis is not being extended to two; the coordinate-group proof gives the case needed here.

The familiar low negative-coordinate distributions give the checks

\[
L_{-2}^2=L_{-4}\pmod{2R},\qquad
L_{-2}^3=0\pmod{3R}.
\tag{6}
\]

These are identities of operators on the hull, not only identities after applying to the vacuum.

The restricted representation extends to the completed coefficient ring and the base derivation \(D\). Positive-mode sums are finite on a fixed state, and each fixed \(Q\)-coefficient has finite negative Laurent support. Also \(D^p=D\) on \(S[[Q]]\). The cross-relation between \(D\) and a coefficient is its ordinary derivative. Consequently the local action

\[
\Phi(D+g(u,Q)\partial_u)
=D-\operatorname{Res}g(u,Q)Y(\omega,u)\,du
\tag{7}
\]

respects restricted powers. In particular,

\[
\boxed{\nabla^p-\nabla=\Phi(v^p-v)\pmod{pR}.}
\tag{8}
\]

This is an identity on the external state module before taking coinvariants.

## The curvature field and its integral lift

Since \(v\) restricts to \(D\) on the base, the characteristic-\(p\) derivation

\[
\Delta=v^p-v
\tag{9}
\]

is relative over \(S[[Q]]\). It is globally regular off the identity. At the node \(zw=Q\), \(v\) preserves both ideals \((z)\) and \((w)\); so does \(\Delta\). Write

\[
\Delta z=az,\qquad \Delta w=bw.
\]

The identity \(\Delta(zw)=0\) gives \((a+b)zw=0\). The formal variable product \(zw\) is a nonzerodivisor over the possibly nonreduced ring \(S\), hence \(b=-a\). Thus

\[
\Delta=h\delta,\qquad
\delta=z\partial_z-w\partial_w
\tag{10}
\]

with \(h\) regular at the node. Away from the node, \(\delta=z\partial_z\) is the invariant relative vector field. These local coefficients patch to a global regular function \(h\) on the complement of the identity.

It remains to lift \(h\) through the original integral model. This step is necessary: membership in a larger characteristic-\(p\) current space would not suffice.

The affine complement of the identity in the Tate Weierstrass model is

\[
U=\operatorname{Spec}B,\qquad
B=A[x,y]/(y^2+xy-x^3-a_4(Q)x-a_6(Q)).
\tag{11}
\]

Its defining equation is monic in \(y\). The \(Q\)-adic completion \(\widehat B\) therefore has unique expressions

\[
\sum_{r\ge0}Q^r\bigl(P_r(x)+yR_r(x)\bigr),
\qquad P_r,R_r\in R[x],
\tag{12}
\]

with finite polynomials at each \(Q\)-order. Coefficientwise lifting \(R/pR\to R\) proves the surjectivity

\[
\widehat B\longrightarrow\widehat{B/pB}.
\tag{13}
\]

Choose a lift \(H\in\widehat B\) of \(h\). No cohomological flatness assertion about (1) enters this construction.

There is an actual integral Virasoro current associated with \(H\delta\). On the multiplicative chart it is

\[
J_H=H(z,Q)\,z\omega\,dz.
\tag{14}
\]

In the weighted node frame it is \(H\omega_{\log}\lambda\), where \(\lambda=dz/z=-dw/w\). Its two branch expressions are \(Hz\omega\,dz\) and \(-Hw\omega\,dw\). Since \(L_1\omega=0\) and the inversion transition fixes \(\omega\), this is in the regular node current lattice. Deck scaling, node inversion, and the external change \(u=z-1\) are Möbius transformations. Their Schwarzian terms vanish integrally, so (14) patches without an omitted scalar correction.

At the external point,

\[
\rho(J_H)\bmod p
=\operatorname{Res}_{u=0}
(1+u)h(u,Q)Y(\omega,u)\,du.
\tag{15}
\]

Equations (7)–(10) identify this with \(-(\nabla^p-\nabla)\) modulo \(p\). By definition, the image of the integral operator \(\rho(J_H)\) lies in \(I_R\). We have therefore proved

\[
\boxed{
(\nabla^p-\nabla)\widehat E
\subseteq I_R+p\widehat E,\qquad p=2,3.
}
\tag{16}
\]

Equivalently, the induced connection on \(\mathcal H_R/p\mathcal H_R\) has zero restricted curvature. This is proved modulo \(pR\) even when the ramification index exceeds one.

## The nodal vacuum value

The statement does not mean that the raw state operator in (8) is zero. At \(Q=0\), put

\[
A_0=L_{-2}+2L_{-1}+L_0.
\]

The base derivative contributes nothing to the constant \(Q\)-coefficient of an iterated vacuum insertion. Direct Virasoro commutation gives

\[
(A_0^2-A_0)\mathbf1
=L_{-2}^2\mathbf1+2L_{-3}\mathbf1+\omega.
\tag{17}
\]

By (6), its reduction modulo two is

\[
(L_{-4}-L_{-2})\mathbf1.
\tag{18}
\]

This is the reduction of the native divided-translation relation
\(T^{(2)}\omega-3\omega\).

At three, the full integral expression is

\[
\begin{aligned}
(A_0^3-A_0)\mathbf1={}&
L_{-2}^3\mathbf1+6L_{-3}L_{-2}\mathbf1
+4L_{-5}\mathbf1+6L_{-2}^2\mathbf1\\
&+8L_{-4}\mathbf1+10L_{-3}\mathbf1+3\omega.
\end{aligned}
\tag{19}
\]

Using (6), its reduction is

\[
(L_{-5}+2L_{-4}+L_{-3})\mathbf1.
\tag{20}
\]

This is a combination of the reductions of

\[
T\omega+2\omega,\qquad
T^{(2)}\omega-3\omega,\qquad
T^{(3)}\omega+4\omega.
\tag{21}
\]

Thus the explicit nodal value is compatible with the additional integral coordinate relations already retained in the native presentation. It is not a vanishing of the conformal state itself. Equations (17) and (19) were also evaluated by a finite PBW calculation using the Virasoro commutator; no target VOA or family was sampled.

## The selected ramified insertion

For an indeterminate \(X\), define

\[
B_3(X)=\binom{3X}{3},\qquad
B_4(X)=\binom{4X}{4}.
\tag{22}
\]

These are polynomials over \(\mathbb Z_{(3)}\) and \(\mathbb Z_{(2)}\), respectively. Their exact expressions give

\[
B_3(X)=X+\frac92(X^3-X^2),
\tag{23}
\]

and

\[
B_4(X)
=X+2(X^2-X)
+\frac{16}{3}X^2(2X-1)(X-1).
\tag{24}
\]

Substituting \(\nabla\) therefore gives integral operators preserving \(I_R\). Equation (23) already implies \(B_3(\nabla)\equiv\nabla\pmod{3}\). At two, equation (16) implies that \(2(\nabla^2-\nabla)\) has image in \(I_R+4\widehat E\). Consequently

\[
\boxed{
B_3(\nabla)=\nabla\text{ on }\mathcal H_R/3\mathcal H_R,
\qquad
B_4(\nabla)=\nabla\text{ on }\mathcal H_R/4\mathcal H_R.
}
\tag{25}
\]

The second equality is stronger than evaluating (24) on integer grade eigenvalues. It holds on the entire global Ward quotient without assuming that this quotient is free or that the connection is diagonal.

Under the accepted forward sewing map \(\mathsf S\), the first-order identity \(D\mathsf S=\mathsf S\nabla\) implies the same identity for the integral polynomials \(B_r\). In the cyclic deformation, the relation \(Q=u_r(\lambda)q^r\) makes \(B_r(D_Q)\) the genus part of the selected radial divided derivative. Equation (25) supplies its required primary normalization on the one-pointed Tate Ward object. The additional marked-point transports and cyclic compatibility are treated separately in [cyclic global transport](cyclic-global-transport.md); they cannot be omitted from the full \(K_4\) comparison.

## A canonical divided-current obstruction

The integral lift used above locates the descent obstruction explicitly. Its construction is retained here; the subsequent global-current chain lift proves its vanishing. Fix \(H\) as in (13)–(15). By (8) and (15), the numerator

\[
\nabla^p-\nabla+\rho(J_H)
\tag{26}
\]

sends \(\widehat E\) into \(p\widehat E\). The module \(\widehat E\) is \(R\)-torsion-free, so the formula

\[
\mathcal R_p
=\frac{\nabla^p-\nabla+\rho(J_H)}p
\tag{27}
\]

defines an actual integral \(R\)-linear operator on \(\widehat E\). Its integrality is proved by the restricted calculation; it is not an assumed division on the coinvariant quotient.

Changing \(H\) to another lift changes it by \(pK\), and changes \(\mathcal R_p\) by \(\rho(J_K)\). The latter has image in \(I_R\). Therefore

\[
\widehat E\longrightarrow\mathcal H_R,\qquad
v\longmapsto[\mathcal R_pv]
\tag{28}
\]

is independent of the chosen lift.

For \(i\in I_R\), both \((\nabla^p-\nabla)i\) and \(\rho(J_H)i\) lie in \(I_R\). Hence

\[
\boxed{
\alpha_p:I_R\longrightarrow\mathcal H_R[p],
\qquad i\longmapsto[\mathcal R_pi]
}
\tag{29}
\]

is a canonical obstruction to descent. It vanishes exactly when the operator (27) preserves \(I_R\), in which case (28) descends to \(\mathcal H_R\).

In fact, (29) is \(A\)-linear, although (27) is a higher differential operator. Since \([\nabla,a]=Da\), its coefficient commutator is

\[
[\mathcal R_p,a]
=\frac{D^pa-Da}{p}
+\sum_{j=1}^{p-1}\frac1p\binom pj
(D^ja)\nabla^{p-j}.
\tag{30}
\]

Every coefficient is integral. For the first term this follows coefficientwise from \(p\mid m^p-m\); for the other terms it follows from \(p\mid\binom pj\). Each term on the right preserves \(I_R\). Thus \([\mathcal R_p, a]i\) is zero in \(\mathcal H_R\), proving the claim.

One can choose the lift to expose its lowest vacuum state. At \(Q=0\), the Tate normalization has

\[
x=\frac z{(1-z)^2},\qquad
y=\frac{z^2}{(1-z)^3}.
\]

For \(p=2\), the coefficient \(h\) of (10) is the reduction of \(x+y\). Choose the constant \(Q\)-coefficient of \(H\) to be exactly \(x+y\). Then the external coefficient of \(J_H\) at \(Q=0\) is

\[
z(x+y)
=-\bigl(u^{-3}+2u^{-2}+u^{-1}\bigr).
\]

Together with (17), this gives the actual integral state

\[
\left.\mathcal R_2\mathbf1\right|_{Q=0}
=\frac{L_{-2}^2-L_{-4}}2\mathbf1=u_2.
\tag{31}
\]

For \(p=3\), choose the constant coefficient \(H_0=-x^2-y-x\), which lifts the corresponding \(h\). Since \(zH_0=-(u^{-4}+2u^{-3}+u^{-2})\), equation (19) gives

\[
\begin{aligned}
\left.\mathcal R_3\mathbf1\right|_{Q=0}
={}&u_3+2L_{-3}L_{-2}\mathbf1+L_{-5}\mathbf1
+2L_{-2}^2\mathbf1\\
&+2L_{-4}\mathbf1+3L_{-3}\mathbf1+\omega,
\qquad u_3=\tfrac13L_{-2}^3\mathbf1.
\end{aligned}
\tag{32}
\]

Both \(u_2\) and \(u_3\) are actual states of the accepted coordinate hull. Equations (31)–(32) connect the divided global curvature construction with its previously constructed negative-coordinate states.

The forward scalar sewing block does not by itself kill (29). Since it annihilates \(I_R\) and has torsion-free target, the first-order comparison implies

\[
\ell\mathsf S\,\mathcal R_p
=\frac{D_Q^p-D_Q}{p}\,\ell\mathsf S.
\tag{33}
\]

This is an integral coefficientwise identity, with eigenvalue \((h^p-h)/p\) on \(Q^h\). Its scalar value does not detect the torsion class \(\alpha_p\). The subsequent proof of \(\alpha_p=0\) supplies the missing relation through an actual current primitive, independently of this scalar identity. A comparison with the selected colored linking remains additional information.

## Scope of the vanishing

Restricted curvature and the selected norm class are different invariants. A logarithmic rank-one connection \(D-a\), for an integer \(a\), has zero \(p\)-curvature modulo \(p\), while its boundary character still records \(a\bmod p\). Thus (16) or (25) does not trivialize the determinant on the doubled fixed divisor, nor the threefold or fourfold smoothing residue.

Nor does (16) by itself construct a full integral divided Tate connection. The corrected operator (27) has descent obstruction (29), now proved zero by the subsequent chain lift. Thus the second divided operator at two and third binomial operator at three exist on the original quotient. A fourth binomial operator at two or a full divided connection is not inferred. The finite selected operators in (25) are already integral polynomials and require no such division.

The new theorem removes a definite obstacle in the global divided comparison. The holomorphic relation forcing the selected critical class to be a norm remains unproved.
