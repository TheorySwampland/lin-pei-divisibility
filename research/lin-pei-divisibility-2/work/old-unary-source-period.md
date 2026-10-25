# Old unary source period

Research date: 2026-10-25. The [entry](../ENTRY.md) and [next step](status.md#next-step) were read for batch 32 from `2e9d65c`. The actual ordinary Spencer image has an integral normalized right inverse compatible with the free inclusion \(C\hookrightarrow U\). Its scalar constant kernel is retained, and the corresponding source cone has an explicit scalar Moore summand. The normalization has a computable pole-stress equivariance defect. For the actual Tate kernels \(P,V\), that defect begins with \(8Q^2\); at three it can survive on the retained torsion source.

This complements the [global unary stress filler](global-unary-stress-filler.md), which constructs the actual geometric cells cancelling both null terms, and the [nonvacuum obstruction](nonvacuum-stress-transfer-obstruction.md), which detects the remaining coefficient cycle in the specified holomorphic-stress sector. The calculation below neither replaces the unary complex by its current quotient nor identifies a new degree-two class with the original \(\Gamma\) merely because the degrees agree.

## The actual ordinary unary source

Write \(\mathcal S\) for the standing marked coefficient ring with its accepted \(Q\)-adic completion. For \(L=U,C\), use the actual old raw sections

\[
\mathscr K_L=
\bigl(\mathscr S_L^0\xrightarrow{\ \nabla_z\ }\mathscr S_L^1\bigr),
\tag{1}
\]

in internal degrees one and zero. The old marked poles and full node extension are the ones in the global unary construction. All sections have coefficientwise finite conformal support. In the logarithmic state frame,

\[
\nabla_z(Fv)=\bigl((DF)v+F(T+L_0)v\bigr)\frac{dz}{z},
\qquad D=z\partial_z.
\tag{2}
\]

The ordinary-coordinate formula is \(d+T\,dz\). It is the order-one Spencer connection, with no division or Hasse saturation.

The actual constant kernel is

\[
\boxed{
\ker\nabla_z|_{\mathscr S_U^0}
=\mathcal S\epsilon\mathbf1,
\qquad
\ker\nabla_z|_{\mathscr S_C^0}
=d\mathcal S\epsilon\mathbf1.
}
\tag{3}
\]

The proof in the global unary note uses the highest positive state weight in each finite-support coefficient and injectivity of \(T\) there. The remaining scalar coefficient has zero derivative and is constant along the curve. The second identity uses the actual degree-zero lattice \(C_0=dR\mathbf1\). In particular a primitive of a connection-image current is not unique before a normalization is specified.

## An integral normalization on the actual image

In the fixed Tate frame, let \(\operatorname{pr}_0\) extract the vacuum-state component, and let \(\operatorname{CT}_z\) take its constant Laurent coefficient on the accepted Tate annulus. Define

\[
\boxed{
\pi_0(u)=\operatorname{CT}_z\operatorname{pr}_0(u).
}
\tag{4}
\]

This is an integral operation on the specified old sections. The theta expansions and their finite products have integral Laurent coefficients; at each sewing coefficient only the stated finite conformal support is used. Neither the Laurent constant term nor the vacuum projection introduces a denominator. The scalar vacuum component of a \(C\)-section lies in \(d\mathcal S\).

The map (4) restricts to the identity on the scalar constant kernel. Therefore

\[
\boxed{
H(\nabla_z u)=u-\pi_0(u)\epsilon\mathbf1
}
\tag{5}
\]

is a well-defined \(\mathcal S\)-linear right inverse on the **actual image** of \(\nabla_z\). If another primitive is \(u+a\epsilon\mathbf1\), its normalized value in (5) is the same. Moreover

\[
\nabla_zH(N)=N,\qquad
\pi_0H(N)=0,
\qquad
H_U\circ\iota=\iota\circ H_C
\quad\text{on }\operatorname{im}\nabla_z|_C.
\tag{6}
\]

Thus the displayed unary homotopies can be chosen integrally and linearly on the original free coefficient resolution. This is not a claim that \(\operatorname{im}\nabla_z\) is a saturated summand of the current module, or that the whole current quotient has an integral contraction.

For the actual stress primitives, (5) is explicit. A positive conformal zero-form

\[
\mathsf u_c(h)=\epsilon c\,z^2h,
\qquad c\in U_2,
\]

has zero vacuum component in the logarithmic frame, so it is unchanged. The scalar primitive becomes

\[
\boxed{
H\bigl(J_{\epsilon m\mathbf1}(DG)\bigr)
=\epsilon m\mathbf1\bigl(G-\operatorname{CT}_zG\bigr).
}
\tag{7}
\]

This remains an actual old global zero-form, including at the node. If \(m\mathbf1\in C\), the normalized primitive stays in the free \(C\)-labelled source.

For the fixed Tate frame, (4) commutes with coefficient differentiation in the marked parameter and with the deck transition. On the node the branch substitution exchanges positive and negative Laurent exponents while preserving the constant term; the supplied \(\gamma=e^{L_1}(-1)^{L_0}\) fixes the vacuum and does not create a vacuum component from a positive-weight state. Thus the normalization retains the accepted node and deck comparison. This is fixed-root compatibility, not a permutation of the root state into the moving field list.

There is also a normalization requiring only evaluation at the separated auxiliary section. Let \(\pi_t(u)\) be the vacuum component of the old zero-form evaluated at \(z=t\), in its specified local frame. Old sections are regular there, and

\[
H_t(\nabla_z u)=u-\pi_t(u)\epsilon\mathbf1
\tag{8}
\]

has the same integral and \(C\hookrightarrow U\) properties. For a scalar primitive it is \(\epsilon m\mathbf1(G(z)-G(t))\). The two normalizations differ by the retained scalar constant

\[
\boxed{
H_t(N)-H(N)
=\bigl(\pi_0(u)-\pi_t(u)\bigr)\epsilon\mathbf1.
}
\tag{9}
\]

In particular evaluation normalization is not declared horizontal: its scalar derivative contains \(-m\partial_tG(t)\epsilon\mathbf1\). Formula (9) records exactly where that constant correction belongs.

## The constant kernel in the free source cone

Consider the actual inclusion of unary section complexes

\[
\iota:\mathscr K_C\longrightarrow\mathscr K_U.
\tag{10}
\]

Its cone has

\[
\operatorname{Cone}(\iota)_2=\mathscr S_C^0,
\quad
\operatorname{Cone}(\iota)_1
=\mathscr S_U^0\oplus\mathscr S_C^1,
\quad
\operatorname{Cone}(\iota)_0=\mathscr S_U^1,
\]

with

\[
d(v)=(\iota v,-\nabla_zv),
\qquad
d(u,J)=\nabla_zu+\iota J.
\tag{11}
\]

The scalar constant pair \((a\epsilon\mathbf1,0)\) is closed in degree one. It is a boundary exactly when \(a\in d\mathcal S\): the first component of a possible boundary forces its primitive to be the constant section \(a\epsilon\mathbf1\) in \(C\). Hence

\[
\boxed{
\mathcal S/d\mathcal S
\hookrightarrow H_1\operatorname{Cone}(\iota),
\qquad
\bar a\longmapsto[(a\epsilon\mathbf1,0)].
}
\tag{12}
\]

This is an exact calculation in actual global section modules. After the single integrated-field degree shift, (12) lies in total degree two.

The scalar current also gives a companion summand. On a one-form define

\[
\pi_1(J)=\operatorname{CT}_z
\operatorname{pr}_0\left(J/(dz/z)\right).
\]

The scalar component of \(\nabla_zu\) is a Laurent derivative, so \(\pi_1\nabla_zu=0\). The scalar inclusions

\[
a\longmapsto a\epsilon\mathbf1,
\qquad
b\longmapsto b\epsilon\mathbf1\,dz/z
\tag{13}
\]

and the projections \(\pi_0,\pi_1\) split the two scalar terms as chain complexes. Consequently (10) contains the two literal scalar Moore pairs

\[
d\mathcal S\longrightarrow\mathcal S
\quad\text{in degrees }(2,1),
\qquad
d\mathcal S\longrightarrow\mathcal S
\quad\text{in degrees }(1,0).
\tag{14}
\]

The associated scalar current class gives a copy of \(\mathcal S/d\mathcal S\) in degree zero of the unary cone. These splittings concern the unary differential. They are not asserted to be equivariant for all current actions; the next calculation gives their explicit stress defect.

Thus replacing the unary complex by only its degree-zero current quotient would remove the first Moore pair in (14). That operation cannot be called a contraction preserving the free source. Neither (12) nor (14) asserts that the displayed classes survive every further coefficient action or collision, or that (12) is the image of the original \(\Gamma\). Such identifications require an actual map preserving that source cycle and its normalization.

## The pole-stress equivariance defect

Let

\[
a_f=J_{a\omega}(f),\qquad a\omega\in I,
\qquad
v=\frac m{\kappa}\omega\in U_2,
\qquad \kappa=12n.
\tag{15}
\]

The actual geometric density-zero stress action, from the same coordinate action used in the Ward comparison, is

\[
\boxed{
G_f^{(0)}\mathsf u_v(h)
=a\,\mathsf u_v(2(Df)h-fDh)
+am\,\epsilon\mathbf1\,
\frac{(D^3-D)f}{6}\,h.
}
\tag{16}
\]

For completeness, in an ordinary coordinate the vector-field coefficient is \(zf\). Its density-zero action on \(v z^2h\) has weight-two term \(-zf\,\partial_z(z^2h)v+2(f+Df)z^2hv\), which is the first term of (16). The remaining term is \(\partial_z^{[3]}(zf)L_2v\cdot z^2h\), and \(L_2v=m\mathbf1\). This proves (16) on actual states and functions.

The apparent six in (16) is integral on Laurent coefficients:

\[
\frac{D^3-D}{6}=\binom{D+1}{3}.
\]

Define the integral scalar pairing

\[
\boxed{
\Lambda(f,h)
=\operatorname{CT}_z\left(
\frac{(D^3-D)f}{6}\,h\right).
}
\tag{17}
\]

Equation (16) gives

\[
\boxed{\pi_0(G_f^{(0)}\mathsf u_v(h))=am\Lambda(f,h).}
\tag{18}
\]

The density-one geometric action commutes with the actual Spencer connection. Scalar constants are fixed by the density-zero action. Therefore, for \(N=\nabla_z\mathsf u_v(h)\), the normalized right inverse has the exact defect

\[
\boxed{
H G_f^{(1)}N-G_f^{(0)}H N
=-am\Lambda(f,h)\epsilon\mathbf1.
}
\tag{19}
\]

This is a closed scalar zero-form, not another connection-image current. Thus the integral normalization (5) is not automatically a current-equivariant homotopy. Equation (19) identifies the actual kernel term that an equivariant or cyclic comparison must handle. It does not rule out a different normalization with additional state terms.

## The defect for the actual Tate stress pair

Use the accepted integral kernels

\[
P=-DZ,\qquad V=\binom D2Z-P,
\qquad DP=-P-2V.
\tag{20}
\]

Their Fourier coefficients on the fixed Tate annulus are, for \(k\ge1\),

\[
P_k=\frac{k}{1-Q^k},\qquad
P_{-k}=\frac{kQ^k}{1-Q^k},
\]
\[
V_k=-\frac{k(k+1)}{2(1-Q^k)},\qquad
V_{-k}=\frac{k(k-1)Q^k}{2(1-Q^k)}.
\tag{21}
\]

The halves in (21) are integral binomial coefficients. Taking the constant coefficient in (17) now gives the full formal-series identity

\[
\boxed{
\Lambda(P,V)
=\sum_{k\ge1}
\frac{k^4(k^2-1)}6
\frac{Q^k}{(1-Q^k)^2}
=8Q^2+108Q^3+656Q^4+\cdots.
}
\tag{22}
\]

The coefficient \(k^4(k^2-1)/6\) is an integer for every \(k\). Equation (22) follows directly by combining the \(k\) and \(-k\) Laurent terms; it is not a finite sewing extrapolation. It also agrees with the full Tate reduction: the scalar constant coefficient called \(\gamma\) there is \(30\Lambda(P,V)\).

At three, the leading coefficient eight is a unit. Thus if \(am\) is a local unit, (19) remains nonzero modulo \(3\) already in its \(Q^2\)-coefficient. For the actual free lift

\[
w=\frac{\lambda}{d}\omega\in U,
\qquad m_w=\frac{\lambda\kappa}{d},
\tag{23}
\]

the local-unit ternary case has \((d)=(3)\) and \(\kappa/d\in R^\times\). When the allowed \(a,\lambda\) are units, the defect therefore survives in the scalar \(\mathcal S/d\mathcal S\) source term. For nonunit labels the exact coefficient remains \(a\lambda\kappa/d\) as written; no division by those labels is made.

For this particular pair at two, every integer coefficient \(k^4(k^2-1)/6\) is divisible by four. If \(k\) is even, its fourth power supplies at least four factors of two before the division by six; if \(k\) is odd, \(k^2-1\) supplies at least three. Thus this pair's defect vanishes modulo four. This is only the value of (22), not an equivariance theorem for every pole-current pair at two.

For an actual \(C\)-state in (15), mode stability gives \(m\mathbf1\in C_0=dR\mathbf1\), so its defect remains in the free \(C\)-kernel. This is consistent with the strict source compatibility (6). Passing to the free lift (23) is precisely where a nonzero scalar class modulo \(d\) can appear.

## What remains in the action-cone problem

There is a useful exact restriction on the second action condition. Let \(\mathsf V_C^{\rm old}\) consist of actual old integrated dual-\(C\) currents, tensor main coefficient states in \(A\) and auxiliary vacuum. Then

\[
\boxed{\mu_{\rm act}|_{\mathsf V_C^{\rm old}}=0.}
\tag{24}
\]

The main action lands in \(\epsilon C=0\) in the quotient coefficient module, and the old current is regular on the auxiliary vacuum. This is a statement about this actual coefficient submodule; the same integrated current need not annihilate other auxiliary states. The nonvacuum coefficient cycle in the corrected stress relation still belongs to this submodule.

Consequently an ordinary-bar primary filler confined to this submodule automatically has \(\mu_{\rm act}y=0\), so the second action-cone equation is solved by \(x=0\). The genuine unary primitives similarly have zero marked action before their differential. They do not introduce a new nonzero marked-action correction. Their comparison with the ordinary current bar, however, remains additional: a geometric state zero-form is not silently replaced by an ordinary current word.

After the constructed unary corrections and the integral nodal scalar-period cancellation, the actual remaining boundary is

\[
-\lambda q_0(c)
+210\lambda A_2\!\left(
i_1((T+2)\omega);E_d,
J_{\epsilon c}\!\left(Px(6x^2-5)\right)
\right).
\tag{25}
\]

The fixed-root coefficient in (25) is not an integrated-field unary boundary. The companion detector proves that holomorphic stress transfer and all finite actual divided translates do not remove the indicated coefficient strategy's remainder. Pole-current or further coefficient relations are still possible, and (19) shows the scalar-kernel correction that a normalized unary comparison encounters when those pole actions are used.

The ordinary endpoint fillers constructed previously lie in the canonical Hopf section of the current bar. The [prescribed relative Connes calculation](prescribed-relative-connes-class.md) shows that they do not by themselves provide the additional kernel component required by a source-compatible cyclic extension preserving the retained degree-two period. The actual unary cells here have not been assigned such a cyclic comparison. The original \(\Gamma\), the full old source, free integrated and auxiliary \(U\), and root Tor remain part of that task.

The new results are the integral source-compatible normalization (5)–(7), the actual scalar source pairs (12)–(14), and the explicit pole-stress defect (19)–(22). Together with the genuine unary fillers, they distinguish the completed null-current homotopy from the remaining coefficient and cyclic-source problem.
