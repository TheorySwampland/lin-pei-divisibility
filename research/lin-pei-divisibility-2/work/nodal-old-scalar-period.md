# Nodal old scalar period

Research date: 2026-10-25. The [entry](../ENTRY.md) and [next step](status.md#next-step) were read for batch 33 from `ad4ed3f`. The scalar old-current cycle with coefficient \(\epsilon\bar{\mathbf1}\) has an explicit nodal detector for the full allowed \(I\)-current source. Its annihilator among constant scalars is exactly \(dR\), also before specializing the full Tate complex. The detector is compatible with the ordinary unary connection images and the free coefficient resolution. It is not asserted to extend to arbitrary old state-product collision chains.

This supplies the old connecting period needed to assess the actual scalar root cycle. The [pole-return calculation](old-pole-vacuum-return.md) gives a separate sharp positive-sewing relation, and [the full coefficient action](full-tate-coefficient-action.md) retains its nonvacuum outputs. Those relations do not contradict the nodal detector or supply the missing lift-period filler.

## The original old source

Retain the actual lattices

\[
I\subseteq A\subseteq U,
\qquad C=L\cap\nu^{-1}U,
\qquad M=U/C,
\qquad I\subseteq C,
\]
\[
I_0=C_0=dR\mathbf1,
\qquad U_0=R\mathbf1,
\qquad M_0=(R/dR)\bar{\mathbf1}.
\tag{1}
\]

The original old source has integrated labels in \(I\) and coefficient \(\epsilon M\). Its inclusion in the two-mark complex inserts the genuine auxiliary vacuum. No integrated \(\epsilon U\)-label is added to that old source here.

Let \(\mathcal S_0\) be the standing separated-mark base specialized at \(Q=0\). The node normalization is the rational curve with main mark \(z=1\) and node branches \(z=0,\infty\). The accepted logarithmic state frames and the full transition \(\gamma=e^{L_1}(-1)^{L_0}\) are retained. Only the allowed old marked pole occurs away from the node.

For the labelled old current algebra or its compatible integral presentation, write \(\mathfrak l_{\rm old,0}\). The argument uses actual current actions and brackets. It does not assume a PBW theorem for a torsion current quotient.

## An old current cannot lower a positive coefficient to weight zero

In the logarithmic state frame, a nodal old current is a finite sum of terms

\[
a\,z^{k-1}f(z)\,dz,
\qquad a\in I_k,
\tag{2}
\]

with the scalar coefficient regular at both node branches and allowed a pole only at the old main mark. For a general section the branch gluing can mix state components by \(\gamma\); it still gives regularity of every component in the branch frames. The following bound uses that regularity, not a claim that every component has equal scalar branch values.

For a positive-weight label, \(k\ge1\), the function \(f\) is rational and regular at \(0\) and \(\infty\), with possible pole only at \(1\). Hence \(z^{k-1}f(z)\) is regular at \(0\) and has polynomial part of degree at most \(k-1\). In the main coordinate \(s=z-1\), its Laurent expansion has no term \(s^j\) with \(j>k-1\). Its negative-power principal part is finite. Thus every actual main mode of a positive-weight label in (2) has index

\[
\boxed{j\le k-1.}
\tag{3}
\]

For a coefficient of weight \(h>0\), that mode has output weight

\[
\mathrm{wt}(a_jv)=k+h-j-1\ge h>0.
\tag{4}
\]

For a scalar label the only nonzero mode is its scalar identity action, which preserves weight. Thus no allowed old current sends a positive-weight coefficient to the vacuum line at \(Q=0\). This applies to all actual \(I\)-labels, not only conformal states or stress currents.

On the coefficient \(\epsilon\bar{\mathbf1}\), every nonnegative mode is zero. A negative creation mode has output in the divided-translation closure of \(I\), hence in \(I\subseteq C\), and is zero in \(M\). It follows that the vacuum projection is an actual old-current module map

\[
\boxed{
\pi_{\rm vac}:\epsilon M\otimes_R\mathcal S_0
\longrightarrow\mathcal S_0/d\mathcal S_0,
\qquad
\pi_{\rm vac}(\epsilon\bar{\mathbf1})=1,
\quad \pi_{\rm vac}(\mathfrak l_{\rm old,0}\cdot\epsilon M)=0,
}
\tag{5}
\]

where the target has trivial current action. This is a coefficient-action statement on the original quotient, and is the point missing from a scalar residue calculation alone.

## The retained scalar residue is a Lie character

For an old current \(J\), take its scalar-state component at the node branch \(z=0\). Its residue lies in the actual scalar label lattice \(d\mathcal S_0\mathbf1\). Define

\[
\boxed{
\chi(J)=\frac1d
\operatorname{Res}_{z=0}\operatorname{pr}_{\mathbf1}(J).
}
\tag{6}
\]

This divides a coefficient already in the free line \(d\mathcal S_0\); it does not adjoin the forbidden state \(\mathbf1\) to the integrated \(I\)-lattice. For the retained current,

\[
E_d=d\mathbf1\,dz/z,
\qquad \chi(E_d)=1.
\tag{7}
\]

The map is a Lie character:

\[
\boxed{\chi([J_1,J_2])=0.}
\tag{8}
\]

One can see this from the actual regular node-branch action on the vacuum: it is scalar, so its commutator is zero. There is also a direct residue proof. For positive homogeneous labels of weights \(k,l\), a scalar state in their OPE can occur only at product index \(k+l-1\). Its coefficient is a multiple of

\[
\partial_z^{[k+l-1]}\bigl(z^{k-1}f(z)\bigr)
\,z^{l-1}g(z)\,dz.
\tag{9}
\]

Near \(z=0\), both \(f,g\) are regular. The Hasse derivative kills every Taylor monomial below its order; a surviving monomial has nonnegative exponent after differentiation. Multiplication by \(z^{l-1}g\) therefore cannot produce a residue. If either label is scalar, its nonnegative products are zero. This proves (8) on all homogeneous summands, including the actual OPE central terms.

An ordinary connection image also has zero character. Its scalar component is an exact scalar differential, and its other state components have positive weight. Thus

\[
\boxed{\chi(\nabla_z u)=0}
\tag{10}
\]

for every allowed old raw zero-form. The residue character is therefore compatible both with retaining those unary generators and with their usual current-quotient relation.

## An explicit bar detector

Put \(\mathsf A_0=U_{\mathcal S_0}(\mathfrak l_{\rm old,0})\). The universal property of the enveloping algebra extends (6) to an augmented algebra map

\[
\widehat\chi:\mathsf A_0\longrightarrow\mathcal S_0[e],
\qquad J\longmapsto\chi(J)e.
\tag{11}
\]

Let

\[
\tau(a)=[e^1]\widehat\chi(a).
\]

Then \(\tau(ab)=\varepsilon(a)\tau(b)+\tau(a)\varepsilon(b)\). On the actual module bar define

\[
\boxed{
\mathcal D\bigl(m[a]\bigr)
=\pi_{\rm vac}(m)\tau(a)
\in\mathcal S_0/d\mathcal S_0.
}
\tag{12}
\]

This kills every degree-two boundary. Indeed, using the established bar convention,

\[
\beta(m[a|b])
=\varepsilon(a)m[b]-m[ab]+bm[a],
\]

and (5) gives \(\pi_{\rm vac}(bm)=\varepsilon(b)\pi_{\rm vac}(m)\). Applying (12), the three terms cancel by the displayed identity for \(\tau\). This is a direct integral calculation, with no coefficient-flatness premise.

The scalar old cycle is detected exactly:

\[
\boxed{
\mathcal D\bigl(\epsilon\bar{\mathbf1}[E_d]\bigr)=1\pmod d.
}
\tag{13}
\]

Its coefficient is killed by \(d\) already as a chain. Therefore its annihilator over \(\mathcal S_0\) is exactly \(d\mathcal S_0\), and it is nonzero whenever \(d\) is a nonunit.

The corresponding current one-cycle uses the established sign of the current-to-bar map. Its image in the actual one-coefficient Hochschild bar has the same exact order, because the Hopf retraction returns (13). The accepted free-mixed retraction also shows that the Connes image of that Hopf-section class is nonzero: the first Connes obstruction retains the same nonzero module-bar class. Thus it is not a negative-cyclic leading term in that ordinary old one-coefficient bar without additional source data.

## Ordinary unary and free-source compatibility

Extend the detector by zero on the degree-two ordinary unary fields. Their degree-one boundary is a connection-image current, and (10) proves compatibility. In degree two the other relevant old generators are the actual two-current chains already handled by (12). Hence adjoining the ordinary Spencer unary chains does not fill the detected scalar one-cycle.

The statement also respects the literal free coefficient resolution \(C\hookrightarrow U\). The vacuum coefficient map is the actual quotient

\[
U_0=R\mathbf1\longrightarrow R/dR,
\qquad C_0=dR\mathbf1\longmapsto0.
\tag{14}
\]

Thus a free \(C\)-lift is killed by the detecting map only through the specified differential of the resolution. No integrated or auxiliary free color is identified with its main quotient, and the allowed scalar label remains the free generator of \(dR\mathbf1\).

These claims concern the original ordinary current source with its ordinary unary cells. A general state-product collision can have additional marked, diagonal and node faces. The detector has not been proved compatible with every such old collision chain. If that larger source is used, its compatibility is a separate question, rather than an automatic consequence of (12).

## What specialization proves over the full Tate base

Specialization at \(Q=0\) is a chain map from the actual completed old current complex to the nodal one. Composing it with (12) detects the full-Tate scalar old cycle. Consequently

\[
\boxed{
[E_d;\epsilon\bar{\mathbf1}]
\text{ is nonzero in the full ordinary old source,}
\quad
\operatorname{Ann}_R[E_d;\epsilon\bar{\mathbf1}]=dR.
}
\tag{15}
\]

The annihilator in (15) is among constant scalars. The detector kills positive powers of \(Q\); it does not prove that the class is \(Q\)-torsion-free or determine its full annihilator over \(R[[Q]]\). In particular a nonzero positive-sewing period such as \(Q^2\) times a unit is not detected by its constant coefficient.

This distinction is relevant to the new pole actions. For old stress currents, the companion pole-return theorem gives no positive-coefficient-to-vacuum return modulo \(Q^2\), and the kernel \(PV\) attains the exact return ideals

\[
\lambda\kappa Q^2R[[Q]]\quad\text{on }\omega,
\qquad
2\lambda\kappa Q^2R[[Q]]\quad\text{on }(T+2)\omega.
\tag{16}
\]

All their other coefficient and fused-current terms are retained. These are actual positive-sewing relations; neither (16) nor a scalar normalization pairing by itself supplies a pure boundary for the period in (15).

## The actual root cycle and its source relation

The existing [root correction](root-transport-resolution.md#the-correction-has-an-explicit-old-face) gives an actual two-field chain

\[
bQ(v)=i[E_d;\epsilon\bar v],
\tag{17}
\]

with integrated labels \((d\mathbf1,\epsilon v)\), vacuum coefficient states, and the full global kernel \(L_t(x,y)\). Its residue calculation also applies directly to \(v=\mathbf1\): the dual scalar field has only its \((-1)\)-product, the first auxiliary and diagonal faces cancel, and the second main simple pole leaves \([E_d;\epsilon\bar{\mathbf1}]\). The scalar node transition is the identity. It follows that

\[
\boxed{
\mathcal R_1=(Q(\mathbf1),-[E_d;\epsilon\bar{\mathbf1}])
}
\tag{18}
\]

is a degree-two cycle in the relative collision cone with the stated original ordinary old source. Its connecting image is the nonzero class (15), so \(\mathcal R_1\) is nonzero in that specified cone. This conclusion uses the actual old connecting class, not a proposed identification with a Hochschild retraction kernel.

Its free lift relation remains

\[
\boxed{d\mathcal R_1=(Q(d\mathbf1),0).}
\tag{19}
\]

The integrated dual label on the right is still the free label \(\epsilon d\mathbf1\). Equation (19) is not declared zero.

In particular the scalar constant class of the actual unary source cone cannot simply be assigned to (18) after quotienting by \(d\). Its degree-three free \(C\)-generator has differential \(d\) times the constant unary generator. A chain map taking that generator to \(\mathcal R_1\) must supply an actual degree-three chain with boundary \(Q(d\mathbf1)\). The known scalar value of a pole-stress defect supplies no such chain.

This is the precise source condition when using a positive-sewing unit pairing, including the new dyadic pair whose normalization defect is \(Q^2\) times a unit. Multiplication by a nonnegative power of \(Q\) and by the inverse of that unit can match a scalar coefficient. It does not identify the resulting geometric unary class with the original \(\Gamma\), or with the required Hochschild kernel component, unless (19) and the remaining old, root, and cyclic faces are mapped as well.

The new result is the full-\(I\) nodal detector (5)–(13), its exact constant-scalar order statement (15), and its consequence for the actual root cycle (18). The remaining positive-sewing lift relation, full state-product comparison, and prescribed cyclic kernel class are not resolved by this detector.
