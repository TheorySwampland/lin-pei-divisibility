# The vacuum image and the invariant-form line

Research date: 2026-10-23. This author calculation continues batch 20 from `be338b4`; the [entry](../ENTRY.md) was reread in full. It uses the critical conformal structure and the accepted genus-two calculation in [holomorphic vacuum regularity](holomorphic-vacuum-regularity.md). It does not assume CFT type. The result explains why rank-one conformal-block bundles, variation of moduli and changes of sewing channel do not by themselves turn the vanished vacuum amplitude into a contradiction.

## Hypothesis

Let \(H\) be simple, regular, self-contragredient, nonnegatively graded and holomorphic in the broad sense used in the preceding note. At the critical conformal vector there is a grading-preserving derivation \(D\) such that

\[
D1=0,\qquad [D,L_n]=0,\qquad
\beta(Dx,y)+\beta(x,Dy)=-\beta(x,y).
\tag{1}
\]

Write \(\lambda(a)=\beta(a,1)\). Then \(\lambda D=-\lambda\). All assertions below concern the actual state-valued blocks or their coinvariant quotients; an abstract one-dimensional vector space is not identified with evaluation at the vacuum.

## The line retained by the tensor category

Set

\[
\mathcal L=\operatorname{Hom}_{H}(H,H').
\tag{2}
\]

This is the one-dimensional invariant-form line. The natural dualizing object of a VOA module category is \(H'\), rather than a chosen identification of \(H'\) with \(H\). This is the content of [Allen–Lentner–Schweigert–Wood, Theorem 2.12](https://arxiv.org/html/2107.05718#S2.SS2); their Proposition 2.3 explains transport of the dualizing object under monoidal equivalence.

Because the module category here is semisimple with only the unit as a simple object, the equivalence

\[
E(M)=\operatorname{Hom}_{H}(H,M)
\tag{3}
\]

identifies it with finite-dimensional vector spaces. Retaining its actual values gives

\[
E(H)=\mathbb C,\qquad E(H')=\mathcal L,\qquad
E(M')\simeq E(M)^*\otimes\mathcal L.
\tag{4}
\]

Thus the categorical statement that the unit is self-dual does not select a nonzero element of \(\mathcal L\), let alone an automorphism-invariant one.

There is a direct source formula for the resulting higher-genus line. [Gui–Zhang III, equations (0.20)–(0.21)](https://arxiv.org/html/2503.23995v3#S0.SS6) express marked genus-\(g\) conformal blocks as

\[
\operatorname{Hom}_{H}
\bigl(\mathbb L^{\boxtimes g}\boxtimes X_1\boxtimes\cdots\boxtimes X_N,H'\bigr),
\tag{5}
\]

where \(\mathbb L\) is the handle object obtained from the contragredient end. Keep at least one external mark in this use of their result.

The following evaluation of (5) is an author calculation. Under (3), the end over finite-dimensional vector spaces of \(X\otimes X^*\otimes\mathcal L\) is \(\mathcal L\). Therefore \(E(\mathbb L)=\mathcal L\). When every external module is \(H\), (5) becomes

\[
\boxed{\mathscr B_{g,N}\simeq
\operatorname{Hom}_{\mathbb C}(\mathcal L^{\otimes g},\mathcal L)
\simeq\mathcal L^{\otimes(1-g)}.}
\tag{6}
\]

This identifies the dependence on the invariant-form line in a sewing trivialization. It does not remove the usual central-charge line or monodromy over moduli.

Changing the chosen invariant form by \(\beta\mapsto a\beta\) changes the canonical sewn generator by \(a^{1-g}\). Equivalently, a connected graph of sphere blocks contributes one factor \(a\) for each vertex and \(a^{-1}\) for each edge; its exponent is \(V-E=1-g\). The fusion-unit morphism \(H\boxtimes H\to H\) remains the ordinary unit morphism. Its existence does not trivialize (2).

The underlying state \(1\in H\) must also be distinguished from the identity morphism \(\operatorname{id}_H\). The forgetful functor to underlying state spaces sends the fusion unit to the whole space \(H\), not to \(\mathbb C\). A module isomorphism \(H\to H'\) can consequently have \(\beta(1,1)=0\). The categorical unit axiom supplies no equality between that matrix coefficient and \(\operatorname{id}_H\).

## Sewing preserves the genus charge

An \(N\)-point sphere block built from \(\lambda\), vertex operators and coordinate transports obeys

\[
F_0\circ D_{\mathrm{tot}}=-F_0,
\tag{7}
\]

because \(D\) is a derivation, commutes with every coordinate transport and kills the vacuum. For each finite-grade inverse Gram tensor \(C_r\), (1) gives

\[
(D\otimes1+1\otimes D)C_r=-C_r.
\tag{8}
\]

More generally, take a connected sewing graph with vertex genera \(g_v\), \(V\) vertices and \(E\) edges. Suppose the vertex blocks have charge \(g_v-1\). Applying their Ward identities before contracting, each internal edge contributes \(-1\) through (8). Hence the sewn block satisfies

\[
G_g\circ D_{\mathrm{external}}
=\left(\sum_v(g_v-1)+E\right)G_g
=(g-1)G_g,
\qquad
g=\sum_vg_v+E-V+1.
\tag{9}
\]

This holds coefficientwise in the sewing parameters. It is unchanged by a new pants decomposition or a handle slide: both preserve the final genus. Coordinate changes and analytic continuation preserve it because they commute with \(D\). In the holomorphic rank-one case a nonzero sewn block spans the local block line, so the identity applies to that entire line.

## The exact image under the moduli connection

Let \(Q_g\) be the one-point coinvariant line bundle on a smooth marked family and

\[
p:H\otimes\mathscr O\longrightarrow Q_g
\tag{10}
\]

its quotient map in a local coordinate trivialization. Since conformal blocks are \(Q_g^\vee\), equation (9) means precisely

\[
\boxed{p\circ(D-(g-1))=0.}
\tag{11}
\]

Thus \(D\) acts by \(g-1\) on the coinvariant quotient. With the standard contragredient action it acts by \(1-g\) on the dual block line; writing a functional as a row, the equivalent convention is \(G_g\circ D=(g-1)G_g\). This distinguishes the quotient action from the precomposition convention.

In particular, the state map factors through

\[
H/(D-(g-1))H.
\tag{12}
\]

The Virasoro construction of the moduli connection uses local \(L_n\), differentiation of coefficients and a scalar central-charge term. Each commutes with \(D\). Consequently \(D\) is parallel, and the entire module generated from the vacuum by coordinate operations and covariant differentiation stays in \(\ker D\). For \(g\ne1\), its image in (12), and hence in \(Q_g\), is zero:

\[
p\bigl(\mathscr D_{\mathrm{moduli}}\cdot1\bigr)=0.
\tag{13}
\]

The formula concerns the Virasoro/moduli operations just described; it does not endow the state space with an unspecified action of every differential operator. A rank-one target does not make the zero image in (13) a generator.

VOA state cyclicity does not change this conclusion. For \(Da=\alpha a\), the mode commutator gives

\[
a_n(D-\gamma)=(D-\gamma-\alpha)a_n.
\tag{14}
\]

Thus \((D-\gamma)H\) is not generally stable under charged local modes. Nor does an arbitrary local mode preserve the global Ward-relation subspace defining a fixed coinvariant quotient. The identity \(a=a_{-1}1\) therefore cannot be applied as an operator identity on \(Q_g\) to infer \([a]=0\) from \([1]=0\). OPE insertions introduce extra state data; they are not obtained by differentiating the vacuum amplitude in moduli.

## An empty-curve object and its vacuum map

The distinction can be realized without leaving a marked point in the final notation. Fix a smooth proper curve \(C\) of genus \(g\ge2\). For nonempty finite auxiliary mark sets \(S\), choose compatible coordinates and let

\[
K_S=H^{\otimes S}/J_S,\qquad
K_{\varnothing}^{\mathrm{aux}}=\varinjlim_{S\ne\varnothing}K_S,
\tag{15}
\]

where refinement sends \([a]\) to \([a\otimes1]\). Nonempty propagation makes these maps isomorphisms. This is the auxiliary-point construction in [Griffin, Theorem 8.2 and Remark 8.3, equation (8.1)](https://arxiv.org/html/2609.38376#S8.SS2): the auxiliary complement is required to be affine. In particular the empty mark set is not an indexing object. Only this construction and its refinement maps are used here, not an identification with a naive empty-tensor-product cokernel.

The compatible pure-vacuum classes define a separate map

\[
\eta:\mathbb C\longrightarrow K_{\varnothing}^{\mathrm{aux}}.
\tag{16}
\]

The target remains a nonzero line, but (11) makes its \(D\)-weight \(g-1\). The source has weight zero, and \(\eta\) is equivariant because \(D1=0\). Thus \(\eta=0\). Nonvanishing of an empty-curve coinvariant object consequently does not, by itself, imply nonvanishing of the scalar vacuum map into it.

## A forced spectrum

There is a genuine constraint left by the nonzero marked block. Each \(H_n\) is finite-dimensional and \(D\)-stable. If \(Q_g\ne0\), (12) implies that \(D\) has eigenvalue \(g-1\) on some \(H_n\). No semisimplicity of \(D\) is needed: on all other generalized eigenspaces \(D-(g-1)\) is invertible.

Equation (1) and nondegeneracy on \(H_n\) pair generalized eigenvalue \(\alpha\) with generalized eigenvalue \(-1-\alpha\). Therefore the same grade also contains eigenvalue \(-g\). Since (6) gives nonzero marked lines for every genus, the hypothetical completion must satisfy

\[
\boxed{\{g-1,-g\}\subseteq\operatorname{Spec}(D|_{H_{n(g)}})
\quad\text{for some }n(g),\quad g\ge0.}
\tag{17}
\]

This forces unbounded positive and negative charges as the conformal weight varies. It does not make \(D\) semisimple or establish the rational semisimple current lift needed by the separate spectral-flow route.

The missing global input is now precise: it must either exclude the nontrivial invariant-form character, prove a suitable nonzero vacuum-generation map despite (11), or use charged OPE data beyond the Virasoro/moduli orbit of the vacuum. Rank one, categorical self-duality and a change of sewing channel alone supply none of these assertions.
