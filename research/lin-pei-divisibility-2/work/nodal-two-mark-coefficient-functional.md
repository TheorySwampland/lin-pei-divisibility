# Nodal two-mark coefficient functional

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full, together with the current next step, for batch 34 from `f44c147`. The actual cotangent sphere product supplies two integral coefficient functionals invariant under every allowed nodal two-mark current. The one-dual functional descends through the original main quotient modulo \(d\); the color-zero functional is integral without that quotient. The auxiliary coordinate requires a factor \(t^{L_0}\). Combining the first functional with the normalized ordinary scalar residue detects the retained old scalar cycle in the full new current module bar, including its integrated dual currents. This concerns the ordinary current bar and its ordinary unary relations, not the full state-product collision enlargement.

## The actual coordinate and coefficient module

Work at \(Q=0\) over

\[
S_0=R[t,t^{-1},(t-1)^{-1}].
\]

The normalization has main mark \(z=1\), auxiliary mark \(z=t\), and node branches \(0,\infty\). The marked coordinates are

\[
x=z-1,\qquad v=z/t-1.
\tag{1}
\]

Retain the actual cotangent vertex algebra and coefficient modules

\[
W=A\oplus\epsilon U,\qquad \epsilon^2=0,
\qquad C=L\cap\nu^{-1}U,
\qquad M=U/C,
\]
\[
I_0=C_0=dR\mathbf1,
\qquad A_I^\circ=R\mathbf1\oplus I_{>0},
\]
\[
\mathsf M_0=A\otimes A_I^\circ,
\qquad
\mathsf M_1=(\epsilon M\otimes A_I^\circ)
\oplus(A\otimes\epsilon U).
\tag{2}
\]

The integrated ideal is \(I\oplus\epsilon U\). The main dual color alone is quotiented by \(C\); the auxiliary and integrated dual colors remain free. The [actual cotangent construction](colored-unit-current-primitive.md#the-colored-coefficient-module) establishes that \(C\) is stable under the \(A\)-modes and the supplied coordinate operations. In particular \(\epsilon C\) is a vertex ideal in \(W\).

Let \(\operatorname{vac}_0\) and \(\operatorname{vac}_1\) extract respectively the \(\mathbf1\) and \(\epsilon\mathbf1\) coefficients in weight zero. For free inputs at the two marks, define

\[
\boxed{
\widetilde\Phi_i(a\otimes b)
=\operatorname{vac}_i
\left(Y_W(a,1-t)t^{L_0}b\right),
\qquad i=0,1.
}
\tag{3}
\]

The factor \(t^{L_0}\) is part of the actual marked-coordinate transport. The auxiliary additive coordinate is \(z-t=tv\). The identity

\[
Y_W(\alpha,tv)t^{L_0}
=t^{-h}t^{L_0}Y_W(\alpha,v),
\qquad \alpha\in W_h,
\tag{4}
\]

shows that the physical auxiliary state in additive coordinates is \(t^{L_0}b\). The factor \(t^h\) from \(z^{h-1}dz\) cancels the factor in (4), giving precisely the local auxiliary current action used in the existing two-mark presentation.

There is a direct consistency test. For homogeneous inputs of weights \(k,l\), scalar projection of a vertex product is homogeneous of degree \(-k-l\) in its coordinate. Translation gives

\[
\widetilde\Phi_i(Ta\otimes b)
+\widetilde\Phi_i(a\otimes Tb)
=-(k+l)\widetilde\Phi_i(a\otimes b).
\tag{5}
\]

Thus the old constant stress current, which acts by \(T+L_0\) at each marked coordinate, has zero total value. Omitting \(t^{L_0}\) would omit the factor \(t\) in the second translation term and would fail this test.

## Integrality and descent through the main lattice

For homogeneous inputs of weights \(k,l\), (3) is the finite expression

\[
\boxed{
\widetilde\Phi_i(a\otimes b)
=t^l(1-t)^{-k-l}
\operatorname{vac}_i(a_{k+l-1}b).
}
\tag{6}
\]

The mode coefficient is integral in the actual cotangent algebra. Both scalar factors belong to \(S_0\), and no arithmetic integer has been inverted. The same assertion for finite sums follows by linearity; there is no convergence choice in taking the vacuum component.

If the main dual input changes by \(\epsilon c\), \(c\in C\), the ideal property gives

\[
Y_W(\epsilon c,z)a\in\epsilon C((z))
\qquad(a\in A),
\]

and its vacuum coefficient belongs to \(C_0=dR\mathbf1\). Hence (3) descends to

\[
\boxed{
\Phi_1:\mathsf M_1\otimes S_0\longrightarrow S_0/dS_0.
}
\tag{7}
\]

The same divisibility follows from \(C\subseteq\nu^{-1}U\): writing \(\nu=u_0/d\) gives \(B(C,A)\subseteq dR\), and all coordinate adjoints used in the scalar product preserve the supplied lattices. The ideal argument already proves (7) without choosing a pairing extension.

The color-zero part gives the integral map

\[
\boxed{
\Phi_0:\mathsf M_0\otimes S_0\longrightarrow S_0.
}
\tag{8}
\]

Extend each functional by zero on the other physical color. Their normalizations are

\[
\Phi_0(\mathbf1\otimes\mathbf1)=1,
\qquad
\Phi_1(\epsilon\bar{\mathbf1}\otimes\mathbf1)
=\Phi_1(\mathbf1\otimes\epsilon\mathbf1)=1\pmod d.
\tag{9}
\]

On the old inclusion \(\epsilon M\to\mathsf M_1\), which inserts the auxiliary vacuum, \(\Phi_1\) is exactly the old vacuum coefficient projection modulo \(d\).

## Every allowed nodal current satisfies the Ward identity

Let \(\mathfrak g_0\) be the full compatible nodal two-mark current presentation, with ordinary labels in \(I\), integrated dual labels in \(\epsilon U\), allowed poles at both marked points, and the accepted regular node-branch extension. The following argument uses the actual sum of the two marked actions.

Insert an actual current into the genus-zero product defining (3). Its scalar vacuum coefficient is the usual rational sphere-current one-form. Locality and the vertex Jacobi identity identify its residues at \(1\) and \(t\) with the two marked actions on (3), with the transport (4) at the auxiliary mark. There are no poles away from these marks and the node branches.

The node residues are controlled directly. In a regular branch frame a positive-weight component has the form

\[
u\,z^{h-1}f(z)\,dz,
\qquad h>0,\quad f(z)\in S_0[[z]].
\tag{10}
\]

Its vacuum action uses only modes of index at least \(h-1\ge0\), and is zero. This applies both to an ordinary positive state acting on either vacuum and to a positive dual state acting on the ordinary vacuum. The same statement holds at the opposite branch in its own regular coordinate.

The accepted transition \(\gamma=e^{L_1}(-1)^{L_0}\) fixes both scalar vacuum states and does not turn a positive-weight state into a vacuum component. For example, its possible weight-zero term on a state of weight \(h>0\) pairs with the vacuum as \(B(u,T^{(h)}\mathbf1)=0\). This holds for both the ordinary and dual lattices. Consequently the scalar branch values agree after the actual gluing; equality of all positive-state component values is not needed.

An ordinary scalar current contributes the same multiple of the relevant sphere functional at the two branches, with opposite logarithmic residue signs. A dual scalar current, on color-zero inputs, contributes the same multiple of \(\Phi_0\) to the one-dual sphere coefficient at the two branches. These terms likewise cancel. On inputs already containing a dual color, the latter contribution is zero because \(\epsilon^2=0\).

The residue theorem therefore gives

\[
\boxed{
\Phi_1(gm)=0\quad(g\in\mathfrak g_0),
\qquad
\Phi_0(gm)=0\quad(g\in\mathfrak g_0).
}
\tag{11}
\]

For \(\Phi_1\), the nontrivial cases are an ordinary current on \(\mathsf M_1\), and a dual current on \(\mathsf M_0\). Both were included in the residue calculation. For \(\Phi_0\), a dual-current output has color one and is killed by definition. Thus (11) is invariance under the full new current algebra, rather than only under the original old currents or a stress subalgebra.

The argument is integral: the vertex operations and local residues are integral, and all geometric denominators lie in \(S_0^\times\). One may first verify the rational sphere identity over the fraction field and then use the integral expressions (6) and the actual integral actions to obtain (11), before reducing the first equation modulo \(d\).

## Both scalar node residues are Lie characters

At the branch \(z=0\), define

\[
\boxed{
\chi_{\rm ord}(g)
=\frac1d\operatorname{Res}_0\operatorname{pr}_{\mathbf1}g,
\qquad
\chi_{\rm dual}(g)
=\operatorname{Res}_0\operatorname{pr}_{\epsilon\mathbf1}g.
}
\tag{12}
\]

The first residue belongs to the actual line \(dS_0\); the second belongs to the free dual scalar line \(S_0\). Thus both are integral, with

\[
\chi_{\rm ord}(E_d)=1,
\qquad
\chi_{\rm dual}(K_{\mathbf1})=1,
\qquad K_{\mathbf1}=\epsilon\mathbf1\,dz/z.
\tag{13}
\]

The local node action preserves the two-dimensional vacuum space

\[
S_0\mathbf1\oplus S_0\epsilon\mathbf1.
\]

By (10), every positive-weight component acts by zero there. The remaining ordinary and dual scalar actions are multiplication by elements of the commutative algebra \(S_0[\epsilon]/\epsilon^2\). Their commutators vanish, proving

\[
\boxed{
\chi_{\rm ord}([g,h])=
\chi_{\rm dual}([g,h])=0.
}
\tag{14}
\]

This can also be checked directly on the actual OPE scalar terms. For positive weights \(k,l\), a scalar output requires product index \(k+l-1\); the corresponding Hasse derivative of the regular coefficient at the node cannot produce a residue. If either state is scalar, its nonnegative products vanish. Auxiliary poles do not change this local node calculation.

The scalar component of an ordinary Spencer image is an exact scalar differential. Therefore both characters kill the retained ordinary unary connection images. In particular they descend to the usual current quotient, while also remaining compatible with retaining those unary fields explicitly.

Their universal enveloping extension is the augmented algebra map

\[
\widehat\chi:U(\mathfrak g_0)\longrightarrow S_0[e,k],
\qquad
g\longmapsto\chi_{\rm ord}(g)e+\chi_{\rm dual}(g)k.
\tag{15}
\]

The variable \(k\) has physical dual color one; \(e\) has color zero. No actual scalar label has been divided or replaced by an identity operator in constructing (15).

## The old scalar cycle is detected in the full new module bar

Put \(\mathsf A_0=U(\mathfrak g_0)\), and let

\[
\tau(a)=[e^1k^0]\widehat\chi(a).
\]

Then

\[
\tau(ab)=\varepsilon(a)\tau(b)+\tau(a)\varepsilon(b).
\tag{16}
\]

On the actual full new current module bar, define

\[
\boxed{
\mathcal D_1(m[a])=\Phi_1(m)\tau(a)
\in S_0/dS_0.
}
\tag{17}
\]

It is closed on every two-boundary. Indeed,

\[
\beta(m[a|b])
=\varepsilon(a)m[b]-m[ab]+bm[a],
\]

and (11) implies \(\Phi_1(bm)=\varepsilon(b)\Phi_1(m)\). The three values of (17) cancel by (16). This proof includes the degree-two terms whose integrated dual current acts on a color-zero coefficient; those terms require the full two-mark Ward identity.

For the inserted old coefficient \(m_1=\epsilon\bar{\mathbf1}\otimes\mathbf1\),

\[
\boxed{\mathcal D_1(m_1[E_d])=1\pmod d.}
\tag{18}
\]

The established current-to-bar convention sends \([E_d;m_1]\) to \(-m_1[E_d]\), so its value is \(-1\); negating (17) gives value \(+1\) on that current convention. In either convention the cycle has exact annihilator \(dS_0\), since its coefficient is already killed by \(d\) as a chain.

Thus the old scalar cycle remains nonzero after inclusion into the full new ordinary current bar with all allowed integrated dual currents. Composing (17) with the actual Hochschild retraction \(\rho\) gives the corresponding detector in the one-coefficient associative bar. Compatibility with ordinary unary fields follows from the zero residue of their connection images.

For later use, (11) and (15) also give the actual bimodule map

\[
\boxed{
\mathsf M\otimes\mathsf A_0\longrightarrow S_0[e,k],
\qquad m\otimes a\longmapsto\Phi_0(m)\widehat\chi(a),
}
\tag{19}
\]

where the target is the regular polynomial bimodule. The Hopf diagonal left action respects (19) because \(\Phi_0(a m)=\varepsilon(a)\Phi_0(m)\); the right action is immediate. This construction uses the full new coefficient action. Its consequences for the integrated tail and native root comparison are developed separately.

## Scope of the nodal conclusion

The coefficient maps are explicit at \(Q=0\). A full-Tate ordinary-bar boundary for the constant old scalar cycle would specialize to a boundary contradicted by (18). This yields its nonvanishing and exact annihilator among constant scalars in that full ordinary-bar model. It does not construct a full-sewing sphere functional or prove that the class is free of \(Q\)-torsion.

A general collision chain has additional fused state-product and node faces. The functionals and residue characters above have not been extended over all such chains. In particular, the genuine collision identity \(bQ(\mathbf1)=i[E_d;\epsilon\bar{\mathbf1}]\) is not an ordinary-current relation licensed by (11). Comparing that identity with (18) is an obstruction to the proposed ordinary-bar attachment, not a reason to discard the collision face, the old source, or the free integrated \(C\)-lift.
