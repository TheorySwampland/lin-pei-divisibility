# The global fourth-order differential carrier

This note constructs the coordinate law of the finite differential carrier from [the logarithmic source construction](cofinite-logarithmic-operator.md). The fourth-order relation does globalize over the elliptic stack when expressed as a tensorial operator. Its globalization retains both the cusp torsion and the evaluated class \(n f_V\nu\). It does not make that class vanish.

The coordinate calculation, target connection, and strict algebroid construction below are complete author derivations awaiting independent review. They give an actual global derived source over the ordinary reduced current algebra, and an unconditional globalization of the selected degree-zero carrier. The comparison with the original integral derived reduction retains a possible higher Tor cone. None of the new operator relations is asserted to be an actual Ward boundary.

## The source and the phase

Let \(R\) be a characteristic-zero DVR above two or three. Put
\[
A=R[[q]],\qquad \Theta=q\partial_q,\qquad
\mathscr D_A=A[\delta;\Theta].
\]
The accepted integral seed \(S\) has unscaled conformal vector \(\omega\), full integral positive coordinate action, and full \(C_2\) quotient finite over \(R[\omega]\). The actual Tate current complex \(C_A(S)\) has an integral logarithmic Ward action \(\nabla_{\rm raw}\), with raw evaluation
\[
\mathsf Z:C_A(S)\longrightarrow A,\qquad
\mathsf Z(\nabla_{\rm raw}x)=\Theta\mathsf Z(x),\qquad
\mathsf Z(1)=P(q)=\sum_{m\geq0}d_mq^m.
\tag{1}
\]
The marked state is
\[
\omega=\nabla_{\rm raw}[1],\qquad
\mathsf Z(\omega)=\Theta P.
\tag{2}
\]
These equalities use the raw Tate phase. The character, Hodge, and normalized phases are, respectively,
\[
\nabla_{\rm raw}-n,\qquad
\nabla_{\rm raw}-24nS_1,\qquad
\nabla_{\rm raw}-\Theta P/P.
\tag{3}
\]
Changing phase conjugates or shifts the operator relation; the polynomial cannot be copied unchanged into a different phase.

The existing finite evaluated carrier uses
\[
G(T)=T(T-1)(T-2)(T-3),
\qquad
\mathsf Q_{12}
=\bigl[\mathscr D_A/(12,G(\delta))\bigr]
  \otimes_{\mathscr D_A}^{\mathbf L}C_A(S).
\tag{4}
\]
Its selected evaluation is still
\[
[q^n]\mathsf Z(\omega)=nD\bmod12,\qquad D=d_n.
\tag{5}
\]
The selected bounded dual module maps to this carrier through its actual inclusion \(E_e\hookrightarrow S/12S\), \(e=\omega/12\). This is the source of the mark, rather than an arbitrary distinguished vector in a differential module.

## A fourth-order symbol lift modulo twelve

Let \(X\) be a smooth relative curve, or a smooth Deligne–Mumford curve stack, over a ring flat over \(\mathbb Z/12\mathbb Z\). Let \(C\) be a relative reduced Cartier divisor, and write
\[
\mathcal T=\mathcal T_X^{\log}
=\mathcal T_X(-C),\qquad
\mathscr U=U_{\mathcal O_X}(\mathcal T)
\tag{6}
\]
for the ordinary Lie-algebroid enveloping algebra. Calculations are made on étale coordinate charts; no averaging over stabilizers is involved.

There is a canonical \(\mathcal O_X\)-linear map
\[
\boxed{\quad
\mathcal P_4:\mathcal T^{\otimes4}\longrightarrow\mathscr U,
\quad}
\tag{7}
\]
whose principal symbol is the identity. On an ordinary étale coordinate \(t\) away from \(C\), and a logarithmic parameter \(q\) along \(C\), it is given by
\[
\mathcal P_4((\partial_t)^{\otimes4})=(\partial_t)^4,
\qquad
\mathcal P_4((q\partial_q)^{\otimes4})
   =G(q\partial_q).
\tag{8}
\]
In the second formula the product is in the ordinary enveloping algebra, including its lower-order correction.

For ordinary coordinates \(s=f(t)\), put \(D=\partial_t\), \(a=(f')^{-1}\). Normal ordering gives
\[
\begin{aligned}
(aD)^4-a^4D^4={}&-6f''a^5D^3\\
&+\bigl(15(f'')^2a^6-4f'''a^5\bigr)D^2\\
&+\bigl(-15(f'')^3a^7+10f''f'''a^6-f''''a^5\bigr)D.
\end{aligned}
\tag{9}
\]
The integral Hasse identities
\[
f''=2f^{[2]},\qquad
f'''=6f^{[3]},\qquad
f''''=24f^{[4]}
\tag{10}
\]
show that every coefficient on the right of (9) is divisible by twelve. Consequently
\[
(\partial_s)^4=a^4(\partial_t)^4\pmod{12}.
\tag{11}
\]
This holds for étale coordinate algebras, because Hasse translation extends uniquely from the coordinate polynomial algebra.

At a logarithmic divisor the corresponding identity is
\[
G(\delta')=a^4G(\delta),\qquad
\delta=q\partial_q,\quad
\delta'=q'\partial_{q'}=a\delta.
\tag{12}
\]
Modulo four this is proved in [the companion coordinate calculation](four-primary-coordinate-operator.md#coordinate-change-calculation). Modulo three it follows from the restricted-power calculation below. On a chart where \(q\) is invertible,
\[
G(q\partial_q)=q^4(\partial_q)^4.
\tag{13}
\]
Equations (11)–(13), together with the decomposition into the three-primary and four-primary rings, prove (7). The tensorial law also proves the cocycle condition for the operator itself.

The resulting two-sided ideal
\[
\mathscr J_4
=\mathscr U\cdot\operatorname{im}(\mathcal P_4)\cdot\mathscr U
\tag{14}
\]
and quotient \(\mathscr U/\mathscr J_4\) are intrinsic. On a Tate logarithmic chart they recover the ideal and quotient in (4). The quotient is coherent over \(\mathcal O_X\), locally generated by four powers of a coordinate derivation. It need not have constant rank.

## The three-primary cusp layer

In characteristic three the restricted power \(v^{[3]}\) is the third iterate of a derivation. In the enveloping algebra put
\[
\Psi(v)=v^3-v^{[3]}.
\tag{15}
\]
It is central and Frobenius-linear:
\[
\Psi(av)=a^3\Psi(v).
\tag{16}
\]
These are the usual restricted-power identities underlying \(p\)-curvature; see Katz's [Nilpotent connections and the monodromy theorem](https://www.numdam.org/item/PMIHES_1970__39__175_0/). They are identities in the enveloping algebra and do not require local freeness of an acting module.

The tensorial operator in (7) is
\[
\boxed{\quad \mathcal P_4(v^{\otimes4})=v\Psi(v).\quad}
\tag{17}
\]
Indeed \(v(a^3)=0\), so \((av)\Psi(av)=a^4v\Psi(v)\). An ordinary coordinate derivation has restricted cube zero; an Euler derivation has restricted cube itself. Thus (17) gives both formulas in (8).

On the Tate chart write
\[
\psi=\delta^3-\delta,\qquad G(\delta)=\delta\psi.
\tag{18}
\]
The two-sided ideal generated by \(G\) also contains \(q\psi\):
\[
[\delta\psi,q]=q\psi.
\tag{19}
\]
It also implies \(\psi^2=0\), since \(\psi^2=(\delta^3-\delta)\psi\). As an \(A\)-module the actual algebra is
\[
\mathscr D_A/(G)
\cong A^{\oplus3}\oplus(A/qA)\psi.
\tag{20}
\]
Its exact multiplication and source interpretation are recorded in [the Azumaya carrier construction](azumaya-selected-carrier.md).

Away from the cusp, \(q\) is invertible and (19) kills \(\psi\). At the cusp it survives. Replacing \(\mathscr J_4\) globally by the full restricted ideal \((\Psi)\) therefore discards a genuine boundary term.

For the actual marked cyclic submodule generated by \(\omega=\delta[1]\),
\[
\psi\omega=0.
\tag{21}
\]
Nevertheless its zero-eigenvalue component is
\[
(1-\delta^2)\omega=-\psi[1].
\tag{22}
\]
The right side is annihilated by both \(q\) and \(\delta\) and evaluates to zero, but has not been shown to be a Ward boundary. This is the retained source term in comparing the regular cubic trace with the stress mark.

## The four-primary relation

Modulo four put \(\psi=\delta^2-\delta\). Then
\[
G(\delta)=\psi^2-2\psi.
\tag{23}
\]
For actual Euler-coordinate changes \(\delta'=a\delta\), the companion note proves
\[
G(\delta')=a^4G(\delta),\qquad
2(\delta'^2-\delta')=a^2\,2(\delta^2-\delta).
\tag{24}
\]
The quotient by \(G\) is locally free of rank four. The faithful ordinary differential-operator action on functions has the additional relation
\[
2\psi=0,\qquad
\operatorname{Ann}_{\mathscr U}(\mathcal O_X)=(G,2\psi)
\tag{25}
\]
on a flat coordinate chart. Its image is locally
\(\mathcal O_X^{\oplus2}\oplus(\mathcal O_X/2)^{\oplus2}\).

Equation (24) applies to coordinate Euler fields. For an arbitrary rescaling one must use \(\mathcal P_4\); the expression \(G(v)\) itself has the wrong lower-order terms. In particular, a Hodge-symbol rescaling need not change one Euler coordinate into another.

The distinction from a divided operator is essential:
\[
G(q\partial_q)=24q^4\partial_q^{[4]}.
\tag{26}
\]
The left side vanishes on scalar functions modulo twelve, while \(\partial_q^{[4]}\) generally does not. No division by \(24\) or vanishing of the full Hasse action follows.

## The canonical target connection

Let
\[
X=\overline{\mathcal M}_{1,1,R/12},\qquad L=\lambda^{12n},
\tag{27}
\]
with the cusp as logarithmic divisor. A frame \(\eta_i\) of \(\lambda\) gives the frame \(\eta_i^{12n}\) of \(L\). If \(\eta_j=g_{ij}\eta_i\), then
\[
d(g_{ij}^{12n})=0\pmod{12}.
\tag{28}
\]
Therefore the rules
\[
\nabla^0(f\,\eta_i^{12n})=df\otimes\eta_i^{12n}
\tag{29}
\]
glue to a canonical ordinary connection on \(L\). The specified twelfth-power root is part of the construction. Equation (28) holds on the entire étale groupoid, so this is stack descent without averaging.

The action of \(\mathscr U\) on \((L,\nabla^0)\) is annihilated by \(\mathscr J_4\). In a root frame it is the action on functions, and the fourth derivative is \(24\partial^{[4]}\). Thus the target of the finite selected carrier has an intrinsic global \(\mathscr U/\mathscr J_4\)-action.

In the standard Tate Hodge frame, (29) is \(\Theta\). The Hodge-normalized VOA vacuum section is
\[
f_V=\prod_{r\geq1}(1-q^r)^{24n}\,P(q).
\tag{30}
\]
Its source phase differs integrally from the raw phase by \(-24nS_1\), which is zero modulo twelve. Thus (29) is precisely the required phase after the actual Hodge normalization.

This ordinary connection does not make root frames horizontal for all Hasse operators. Already
\[
\partial_x^{[4]}(1+x)^{12}
=495(1+x)^8\not\equiv0\pmod4.
\tag{31}
\]
Full divided-coordinate descent is additional information.

## The retained Hodge obstruction

A second integral logarithmic connection on \(L\) makes \(\Delta^n\) horizontal. In a Tate Hodge frame it is
\[
\nabla^\Delta_\Theta=\Theta-nE_2.
\tag{32}
\]
Modulo twelve, \(E_2\equiv1\), so (32) differs from (29) by the global weight-two logarithmic differential with Tate value \(-n\).

Let \(\nu\in H^1(X_R,\lambda^2)\) be the integral logarithmic Atiyah class of \(\lambda\), normalized by the strict Weierstrass coordinate cocycle. Its annihilator is \(12\). The local divided stress primitives \(b_2/12\) have connecting class \(n\nu\); reversing the order of the connection comparison reverses that sign. Fix the stress-extension convention of the accepted modular note. After insertion of the actual vacuum section the retained class is
\[
\boxed{\quad n f_V\nu.\quad}
\tag{33}
\]
The accepted [modular stress calculation](modular-stress-extension.md) gives
\[
n f_V\nu=na_n\Delta^n\nu,\qquad a_n\equiv D\pmod{24}.
\tag{34}
\]
Its vanishing is the required congruence. The connection and operator constructions preserve this class.

In characteristic three, \((L,\nabla^0)\) is the Frobenius pullback connection on \(\lambda^{4n}\), so has zero \(p\)-curvature. Connection (32) also has zero logarithmic \(p\)-curvature: away from the cusp \(\Delta^n\) trivializes it, and its residue is the integer \(-n\), whose cube equals itself modulo three. Thus zero \(p\)-curvature of the target does not distinguish the two connections or force (33) to vanish.

There are scalar countermodels to such an implication. For example,
\[
f=c_4^{3n}+a\Delta^n
\tag{35}
\]
is an integral weight-\(12n\) modular form, has integral Tate expansion, and obeys the global target relation. Since \(c_4\nu=0\), its marked class is \(na\Delta^n\nu\), which can be nonzero modulo three or modulo four. These are modular-form countermodels to an operator-only implication, not claimed VOA characters.

## The strict current algebroid

Work first over the ordinary ring \(\bar R=R/12R\). Let \(\pi:E\to X\) be the universal pointed genus-one curve, with its logarithmic structure at a node and the cusp. The accepted coordinate model defines the actual outgoing full Hasse current algebra \(\mathfrak l_0\) and the insertion sheaf \(M_0\) on \(X\). The finite raw state and pole pieces are used before taking their filtered colimit and the full current relations.

Let \(\mathfrak h\) be the sheaf of meromorphic logarithmic vector fields on \(E\), allowing finite poles only at the mark, which project to a base logarithmic vector field. Let \(\mathfrak v\) be its vertical ideal. There is an exact sequence of Lie algebroids
\[
0\longrightarrow\mathfrak v\longrightarrow\mathfrak h
 \longrightarrow\mathcal T\longrightarrow0.
\tag{36a}
\]
Surjectivity is local on the base. Indeed, the vertical logarithmic tangent line is \(\omega_{\rm rel}^{-1}\). A sufficiently positive pole at the mark makes its fiberwise \(H^1\) vanish, so a base logarithmic vector field admits a meromorphic lift. This uses the smooth and nodal genus-one duality already used in the finite raw-current construction.

Modulo twelve the conformal vector is coordinate-primary, since its Schwarzian coefficient is \(12n\). For a vertical field \(V=f(z)\partial_z\), put
\[
j_V=-[\omega\otimes f(z)\,dz]\in\mathfrak l_0.
\tag{36b}
\]
The actual current identities are
\[
[j_V,j_W]=j_{[V,W]},\qquad
D_H(j_V)=j_{[H,V]},\qquad
D_V=\operatorname{ad}(j_V).
\tag{36c}
\]
The vertical action on \(M_0\) is literally \(\rho(j_V)\). These identities and their node signs are proved in [the strict vertical stress graph construction](smoothing-cartier-evaluation.md#a-strict-vertical-stress-graph-modulo-twelve). In particular, at \(xy=q\), a vertical logarithmic field \(V=f(x\partial_x-y\partial_y)\) has current \(-fE_\omega\), whose branches are \(-f\omega x\,dx\) and \(+f\omega y\,dy\). The opposite branch is retained.

All central terms in (36c) are \(12n\) times integral Hasse coefficients. They vanish in the ordinary quotient \(\bar R\). They are not discarded over \(R\).

The semidirect lift/current algebroid therefore has the strict Lie ideal
\[
\{(-j_V,V):V\in\mathfrak v\}
 \subset\mathfrak l_0\rtimes\mathfrak h.
\]
It acts by zero on \(M_0\). Form its quotient
\[
\mathfrak e
=\bigl(\mathfrak l_0\rtimes\mathfrak h\bigr)/
   \{(-j_V,V)\}.
\tag{36d}
\]
It fits into
\[
0\longrightarrow\mathfrak l_0\longrightarrow\mathfrak e
 \longrightarrow\mathcal T\longrightarrow0
\tag{36e}
\]
and acts on the original insertion sheaf. The local formula is coefficient differentiation plus the complete stress mode action. Full coordinate covariance glues it; all sums are finite on a fixed state after its finite pole bound is specified. The construction also applies to the actual bounded insertion modules \(L_e\) and \(E_e\) and intertwines their module maps.

This global quotient supplies the overlap and bracket coherence. It is stronger than choosing unrelated homotopies between local lifts.

## The global ordinary reduced source

Write \(\mathscr U_{\mathfrak e}=U(\mathfrak e)\) and \(U_0=U(\mathfrak l_0)\). Define
\[
\boxed{\quad
\mathsf C^0_X(M_0)
=\mathscr U\otimes_{\mathscr U_{\mathfrak e}}^{\mathbf L}M_0.
\quad}
\tag{36f}
\]
This is a genuine global derived \(\mathscr U\)-module.

Its underlying complex is the actual derived current coinvariant complex. To prove this without assuming flatness of \(\mathfrak l_0\), choose a local generator \(v\) of the rank-one tangent line and an \(\mathcal O_X\)-linear lift \(\widetilde v\) to \(\mathfrak e\). The universal relations give an exact Ore presentation
\[
\mathscr U_{\mathfrak e}
 \cong U_0[\widetilde v;D_{\widetilde v}].
\tag{36g}
\]
It is free as a left and as a right \(U_0\)-module on the powers of \(\widetilde v\). This relative normal form needs no PBW theorem for a nonprojective current algebra. The augmentation of \(U_0\) is preserved by the semilinear derivation. Hence
\[
\mathcal O_X\otimes_{U_0}^{\mathbf L}\mathscr U_{\mathfrak e}
 \cong\mathscr U,
\qquad
\mathsf C^0_X(M_0)
 \cong\mathcal O_X\otimes_{U_0}^{\mathbf L}M_0
\tag{36h}
\]
after forgetting the \(\mathscr U\)-action. Derived associativity proves the second identity. In particular, (36f) retains all higher current homology of the ordinary reduced source.

The accepted global primal evaluator is compatible with this action and the target connection (29). Locally this is the complete stress Ward identity. Its scalar phase is fixed by the Tate identity (1), after the Hodge normalization (30); the scalar difference between these phases is \(24nS_1=0\) modulo twelve. The ordinary root-frame transition, not an unproved Hasse-horizontal trivialization, is used.

Now define
\[
\boxed{\quad
\mathsf Q^0_X(M_0)
=\bigl(\mathscr U/\mathscr J_4\bigr)
 \otimes_{\mathscr U}^{\mathbf L}\mathsf C^0_X(M_0).
\quad}
\tag{36i}
\]
This gives an actual global evaluated source with map to \((L,\nabla^0)\). The selected module map \(E_e\to S/12S\) supplies its actual mark.

For the primal source, \(H_0\mathsf Q^0_X(S/12)\) is coherent. The local finite differential-generation proof uses the same state filtration as the Tate construction. Integral Kodaira–Spencer identifies the base log tangent line with \(\lambda^{-2}\); a local generator has a meromorphic lift with simple principal pole and unit coefficient. Its leading state operator is therefore a unit times \(L_{-2}\). The finite-over-\(R[\omega]\) \(C_2\) spanning set supplies finitely many differential generators, and the monic order-four relation bounds their derivative powers. This proves coherence on every étale chart; full \(R\)-finite \(C_2\) is not required.

## The retained derived base-change cone

One distinction is necessary. The integral source uses \(U_R=U(\mathfrak l_R)\). Its derived reduction is governed by
\[
U_{\rm der}=U_R\otimes_R^{\mathbf L}\bar R,
\qquad
U_0=U_R\otimes_R\bar R
    =U(\mathfrak l_R\otimes_R\bar R).
\tag{36j}
\]
The finite projective raw state sheaves do not prove \(R\)-flatness after taking the full Hasse current relations. No flatness of \(U_R\) is assumed.

For the primal insertion sheaf, whose grades are \(R\)-flat, the canonical DG-to-ordinary map gives
\[
\begin{aligned}
\mathsf C_{\rm der}
&=\mathcal O_X\otimes_{U_{\rm der}}^{\mathbf L}(S/12S)
\\
&\longrightarrow
\mathcal O_X\otimes_{U_0}^{\mathbf L}(S/12S)
 =\mathsf C^0_X(S/12S).
\end{aligned}
\tag{36k}
\]
The left side is the derived reduction of the original integral current source. The right side is the underlying complex in (36f). The comparison is an isomorphism on \(H_0\), because both degree-zero objects are the same actual current-action cokernel. Its possible higher Tor cone is retained.

On a Tate chart, (36k) is compatible with the existing logarithmic Ward operators. Applying the derived order-four quotient therefore gives a comparison from (4) to (36i), again an isomorphism on \(H_0\). Consequently
\[
\boxed{\quad
H_0\mathsf Q^0_X(S/12S)
\text{ globalizes the original selected finite carrier.}
\quad}
\tag{36l}
\]
The mark, its value \(nD\bmod12\), and the cusp curvature class are preserved.

No identification of all higher terms in the two carriers is asserted. A global ordinary \(\mathscr U\)-action on the retained integral Tor cone would additionally require an explicit coherent nullhomotopy of the divided central term in a DG model. Strict vanishing in the ordinary quotient is not that nullhomotopy. The underlying comparison and its cone exist, but this additional differential structure is left open.

Thus the selected degree-zero globalization and the ordinary reduced derived source are constructed. They do not supply a divided-stress lift or a nullhomotopy of (33). A further relation must involve the actual marked source, for example by identifying \(-\psi[1]\) or the integral overlap correction below as a literal Ward boundary.

## The explicit divided overlap row

The error in (9) has an integral quotient by twelve. Put \(u=f^{[2]}\), \(v=f^{[3]}\), \(w=f^{[4]}\). Then
\[
\begin{aligned}
\frac{(\partial_s)^4-a^4(\partial_t)^4}{12}
={}&-ua^5D^3\\
&+\bigl(5u^2a^6-2va^5\bigr)D^2\\
&+\bigl(-10u^3a^7+10uva^6-2wa^5\bigr)D.
\end{aligned}
\tag{37}
\]
Every term contains a derivative. Substitution of a chosen integral local Ward operator and application to its vacuum therefore gives an integral stress-generated expression. On the Tate chart all positive powers of \(\nabla_{\rm raw}\) applied to \(1\) lie in the actual ideal generated by \(\omega\).

Equation (37) supplies a concrete comparison row for a divided-operator construction. It is not claimed to vanish in current coinvariants. Subtracting its scalar evaluation leaves an actual evaluator-kernel class of the kind retained by the selected Bockstein construction. Proving this marked class is a boundary remains additional work.
