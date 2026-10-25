# Nodal three-point period of the actual residual

Research date: 2026-10-25. The [entry](../ENTRY.md) and current [next step](status.md#next-step) were read in full for batch 35 from `0cfd4ca`. An actual cotangent three-point vacuum matrix element defines a detector on the full ordinary diagonal coinvariants at the node. Its unary descent retains the equality of scalar primitive values at the two node branches. For the actual quadratic row, the detector is a specific rational differential whose nodal period is an explicit nonzero rational multiple of its raw top product.

Thus a nonzero raw top product obstructs the first ordinary residual equation already over the fraction field. The [companion row calculation](quadratic-row-nodal-detector.md) computes that coefficient and supplies actual source rows on which it is nonzero. This is an obstruction to the ordinary current-bar filler; it does not replace the native target retaining fused state multiplication.

## The actual nodal coefficient and current

Work at \(Q=0\) over the standing separated-mark ring \(S_0\), with \(t\) and \(1-t\) invertible. Let \(K\) be the fraction field of the dyadic coefficient DVR \(R\). Retain the actual cotangent vertex algebra and coefficient modules

\[
W=A\oplus\epsilon U,\qquad
\mathsf M_0=A\otimes A_I^\circ,\qquad
\mathsf V=\mathfrak k\otimes_{S_0}\mathsf M_0.
\tag{1}
\]

The dual current ideal \(\mathfrak k\) retains its free labels in \(\epsilon U\). In particular an integrated \(\epsilon C\)-label is not quotiented out. The coefficient in (1) is physically ordinary at both marks, so the following matrix element uses no main \(U/C\)-representative.

Use the actual normalized scalar node character \(\chi\) from the [nodal factor theorem](nodal-cauchy-residual-factor.md), and put

\[
\mathfrak h=\ker\chi,\qquad H=U_{S_0}(\mathfrak h).
\tag{2}
\]

Every current in \(\mathfrak h\) annihilates the two node vacuum lines in their supplied frames. This includes all allowed ordinary auxiliary-pole currents, not only old currents.

For \(m=a\otimes b\in\mathsf M_0\) and \(u\in U\), define the actual three-point vacuum matrix element

\[
\boxed{
C_{u;m}(z)=
\operatorname{pr}_{\epsilon\mathbf1}
Y_W(\epsilon u,z-t)
Y_W(a,1-t)t^{L_0}b.
}
\tag{3}
\]

The expression means its rational continuation from a valid iterated expansion. The factor \(t^{L_0}\) converts the actual auxiliary coordinate \(z/t-1\) to the ordinary sphere coordinate. It is the same conversion as in the [two-mark coefficient functional](nodal-two-mark-coefficient-functional.md). All mode coefficients in (3) are integral. The only finite possible poles in the insertion variable are \(z=1,t\).

For a raw integrated current \(k=\mathcal J(\epsilon u;g(z)\,dz)\), put

\[
\boxed{
\mathscr C(k\otimes m)=g(z)C_{u;m}(z)\,dz,
}
\tag{4}
\]

and extend linearly over all actual state components.

## The nodal differential target retains its primitive condition

Let \(\mathcal F_t\) be the scalar rational functions with possible poles at \(1,t\), regular at the two node branches \(0,\infty\), and with coefficients over \(S_0\). Define

\[
\boxed{
\mathcal F_{\rm nod}
=\{F\in\mathcal F_t:F(0)=F(\infty)\}.
}
\tag{5}
\]

These are the actual scalar functions after the two node branches are identified. Let \(\Omega_{\rm reg}\) be the scalar rational differentials with possible poles at \(1,t\), regular at \(0,\infty\), and set

\[
\Omega_{\rm nod}
=\Omega_{\rm reg}\oplus S_0\,\frac{dz}{z},
\qquad
\boxed{
\mathcal D_{\rm nod}
=\Omega_{\rm nod}/d\mathcal F_{\rm nod}.
}
\tag{6}
\]

Equivalently, the differentials in \(\Omega_{\rm nod}\) have at most simple node poles, with opposite residues. This is the scalar meromorphic de Rham target of the given nodal normalization; no new current relation is imposed.

The actual node extension ensures that (4) belongs to \(\Omega_{\rm nod}\). A positive-weight current component has a regular differential at both branches after taking the vacuum matrix element. A dual scalar component gives its scalar function times \(dz/z\), multiplied by the two-mark ordinary vacuum block. The scalar node gluing makes its two residues opposite.

The restriction in (5) matters. An exact rational differential \(dG\) with \(G(0)\ne G(\infty)\) is not zero in (6). Allowing every primitive in \(\mathcal F_t\) would forget its node period.

## Ordinary unary descent preserves the node condition

In an ordinary coordinate the actual unary relation is

\[
\nabla_z(uF)=\bigl((Tu)F+uF'\bigr)\,dz.
\]

Translation of the inserted field gives

\[
C_{Tu;m}(z)=\partial_zC_{u;m}(z).
\]

Therefore the scalar image of an actual unary relation is exactly

\[
\boxed{
\mathscr C(\nabla_z(uF)\otimes m)
=d\bigl(FC_{u;m}\bigr).
}
\tag{7}
\]

It remains to check that its primitive satisfies (5), rather than assuming this from rational exactness.

For a homogeneous positive-weight label \(u\in U_h\), an actual raw zero-form in the logarithmic node frame has ordinary-coordinate factor \(z^h f(z)\), with the prescribed regular branch data. At \(z=0\), the matrix element \(C_{u;m}\) is regular because neither smooth mark is zero. Thus

\[
z^hf(z)C_{u;m}(z)\longrightarrow0.
\tag{8}
\]

At infinity one must use the entire opposite-coordinate state

\[
e^{zL_1}(-z^{-2})^{L_0}u
=(-1)^h\sum_{r\ge0}z^{r-2h}L_1^{[r]}u.
\tag{9}
\]

Here \(U_1=0\), and \(L_1\) lowers weight. Consequently every nonzero term in (9) has \(r\le h-2\). After inversion, the remaining matrix elements are regular at the outgoing node: the other insertions are at \(1,1/t\). Hence

\[
C_{u;m}(z)=O(z^{-h-2}),
\qquad
z^hf(z)C_{u;m}(z)\longrightarrow0
\quad(z\to\infty).
\tag{10}
\]

For a general allowed section, this is applied in each supplied branch frame. It does not require discarding the positive-weight components mixed by the actual transition. Every divided \(L_1\)-term in (9) has been retained in the bound.

For a scalar dual label, \(Y_W(\epsilon\mathbf1,z)\) is scalar color multiplication. Its matrix element is independent of \(z\), equal to the ordinary two-mark vacuum block. The scalar zero-form values at \(0,\infty\) agree by the actual node gluing; the transition fixes \(\epsilon\mathbf1\). Its scalar primitive therefore has equal endpoint values as well.

It follows that every primitive in (7), including sums of state components, belongs to \(\mathcal F_{\rm nod}\). Thus (4) descends through the actual ordinary unary relations:

\[
\boxed{
\mathscr P:\mathsf V\longrightarrow\mathcal D_{\rm nod}.
}
\tag{11}
\]

If unary fields are retained as generators rather than quotiented out, the same computation says that this map kills their displayed boundaries. No divided unary saturation is used.

## The full fourth-field Ward identity

Take an arbitrary actual ordinary current \(h\in\mathfrak h\). Insert its state at a fourth variable \(x\) into (3), multiply by its actual current coefficient, and apply the residue theorem in \(x\).

The residues at \(x=1,t\) are exactly the actual smooth-mark action on \(m\). In particular the factor \(t^{L_0}\) in (3) gives the specified auxiliary action, with its original coordinate factors and sign.

For a raw component \(h=\mathcal J(v;f(x)\,dx)\), the residue at \(x=z\) is the complete OPE insertion

\[
\sum_{j\ge0}
(\partial_z^{[j]}f)(z)\,C_{v_j u;m}(z).
\tag{12}
\]

Multiplication by \(g(z)\,dz\) makes (12) exactly the image of the full raw current bracket

\[
[h,k]
=\sum_{j\ge0}
\mathcal J\!\left(\epsilon(v_j u);
(\partial_z^{[j]}f)g\,dz\right).
\tag{13}
\]

At the two node branches, the positive-weight ordinary components annihilate the vacuum in their actual frames. The scalar residues vanish because \(\chi(h)=0\). Thus there is no omitted node term. The residue identity is

\[
\boxed{
\mathscr C([h,k]\otimes m+k\otimes hm)=0
}
\tag{14}
\]

as a meromorphic differential for the complete raw bracket. If the current is rewritten using unary or geometric representative relations, (7) makes the same assertion in \(\mathcal D_{\rm nod}\).

This argument allows arbitrary free \(u\in U\), through the actual cotangent module Jacobi identity. The dual current remains the insertion in the \(z\)-variable; it is not assumed to annihilate a node vacuum or to have zero scalar residue. Its allowed logarithmic component remains in (6).

Since the diagonal action on \(\mathsf V\) is \(h(k\otimes m)=[h,k]\otimes m+k\otimes hm\), equation (14) proves

\[
\boxed{
\mathscr P(\mathfrak h\mathsf V)=0,\qquad
\mathscr P:
\mathsf V/\mathfrak h\mathsf V\longrightarrow\mathcal D_{\rm nod}.
}
\tag{15}
\]

It therefore kills every degree-one boundary in the actual bar over \(H\), including bars whose entries are longer enveloping words. This is a full-current coinvariant detector, not a projection defined only on a chosen stress subalgebra.

## The exact image of the original row

Retain the actual weight-\(n\) row

\[
c_X^\mu=\frac13\sum_i v_i\otimes w_i=4\mu t_X
\]

and put

\[
s_X^\mu=\frac13\sum_i O_{w_i}\otimes m_1(v_i).
\tag{16}
\]

The [actual nodal Cauchy relation](nodal-cauchy-residual-factor.md#the-cauchy-change-preserves-both-nodal-obstructions) gives

\[
\beta p_C=r_X^\mu-s_X^\mu,\qquad
\mu_{\rm act}p_C=0.
\tag{17}
\]

Every \(F_j^\mu\) and the free auxiliary face occurs in that relation. Applying the proved detector gives \(\mathscr P(r_X^\mu)=\mathscr P(s_X^\mu)\); no individual fused term has been projected away to obtain this equality.

Define the raw top coefficient \(A_X\in S_0\) by

\[
\boxed{
A_X\mathbf1
=\frac13\sum_i(w_i)_{2n-1}v_i
=\frac13\sum_i(v_i)_{2n-1}w_i
=F_{2n-1}^\mu(X).
}
\tag{18}
\]

The middle equality is the scalar-weight part of actual skew symmetry: every positive-translation term would start in negative state weight and is zero.

At the node, \(Z'(z,0)=-(z-1)^{-2}\). The auxiliary coefficient in (16) is the vacuum, and the two-field scalar matrix element is its literal top product. Thus

\[
\boxed{
\mathscr P(r_X^\mu)
=\left[
-A_X\,\frac{z^n}{(z-1)^{2n+2}}\,dz
\right]\in\mathcal D_{\rm nod}.
}
\tag{19}
\]

The coefficient in (18) is not replaced by the invariant pairing. The states need not be primary. The companion computes the exact operator converting this raw coefficient to invariant-pairing data, with all opposite-coordinate corrections.

## The rational node period is nonzero when the raw coefficient is nonzero

The normalization-exact part of (6) retains a free node component. On a differential \(dG\) with \(G\in\mathcal F_t\), define

\[
\Delta(dG)=G(\infty)-G(0).
\tag{20}
\]

It is unchanged by adding a constant to \(G\), and it kills \(d\mathcal F_{\rm nod}\). Conversely its kernel among these exact differentials is precisely \(d\mathcal F_{\rm nod}\). Since \(G=(z-1)^{-1}\) has endpoint difference one,

\[
\boxed{
d\mathcal F_t/d\mathcal F_{\rm nod}\cong S_0,
\qquad
\mathfrak n_{\rm node}
=\left[-\frac{dz}{(z-1)^2}\right]
\longmapsto1.
}
\tag{21}
\]

This is a submodule of \(\mathcal D_{\rm nod}\), not an assertion that every meromorphic differential has a chosen rational primitive. In particular no logarithm or path-dependent integration is needed.

Over \(K\otimes_R S_0\), an explicit primitive of the form in (19) is

\[
\boxed{
G_X(z)
=A_X\sum_{j=0}^{n}
\frac{\binom nj}{2n+1-j}
(z-1)^{j-2n-1}.
}
\tag{22}
\]

Differentiation verifies (22) term by term. Its value at infinity is zero. At zero, the finite alternating sum gives

\[
\begin{aligned}
G_X(\infty)-G_X(0)
&=A_X\sum_{j=0}^n
\frac{(-1)^j\binom nj}{2n+1-j}\\
&=(-1)^n\frac{(n!)^2}{(2n+1)!}\,A_X.
\end{aligned}
\tag{23}
\]

For the second equality, set \(k=n-j\) and expand the polynomial \(x^n(1-x)^n\); its integral from zero to one is \((n!)^2/(2n+1)!\). This is an identity of rational numbers used only to evaluate the finite sum.

Consequently the complete rationalized image is

\[
\boxed{
\mathscr P(r_X^\mu)\otimes K
=(-1)^n\frac{(n!)^2}{(2n+1)!}\,
A_X\,\mathfrak n_{\rm node}.
}
\tag{24}
\]

The orientation is fixed by (20). In particular the sign is negative for the odd \(n\) under consideration.

If \(A_X\ne0\), equation (24) is nonzero. Therefore the original integral coinvariant class is nonzero and has nonzero rational image. It cannot be killed by a nonzero constant from \(R\). The rational primitive (22) does not contradict this conclusion: its unequal endpoint values are exactly why it is not an allowed unary primitive.

The denominators in (22)–(24) occur in the detecting fraction-field calculation. They do not adjoin a divided current label, divide a free \(C\)-relation, or introduce a negative sewing power.

## The resulting obstruction and its scope

The exact nodal residual equations are

\[
\beta p=-r_X^\mu,\qquad
\beta q=-\mu_{\rm act}p
\quad\text{over }H.
\tag{25}
\]

If \(A_X\ne0\), the first equation contradicts (15) and (24). Thus no finite ordinary primitive \(p\), and hence no compatible pair \((p,q)\), exists for that actual row. The same conclusion applies to the exchanged equations with \(r'_X\) and its necessary auxiliary correction \(w_X\), because their explicit comparison preserves the original first obstruction. This does not reuse the already filled free \(C\)-valued return.

If \(A_X=0\), the differential in (19) is zero and this detector makes no assertion about either equation in (25). In particular it does not infer that a zero raw top coefficient supplies a primitive.

The construction is linear in the original tensor row. It retains \(4\mu t_X\), applies to actual coevaluation and remainder rows when they belong to the given source, and does not discard \(s_T\) because its selected scalar period is zero. The companion row arithmetic proves nonzero detection on an actual positive-weight coevaluation row without a normalized-unimodularity assumption, and records the resulting restriction on the combined selected row and \(4s_T\). No claim that the selected row alone has nonzero raw top coefficient is needed here.

This result is specific to the ordinary current-bar target and the nodal specialization. It is compatible with the independently established root-collision obstruction to that target. An enlarged native target can include actual fused state-product boundaries not present in the ordinary bar; compatibility of this detector with those additional boundaries is not asserted. The original \(C\to U\) resolution, root Tor, old component, \(\kappa^2\) vacuum return, and the prescribed relation \(Z=[4\eta]\) remain part of that native problem. Likewise a positive-sewing source is not settled by this nodal detector.
