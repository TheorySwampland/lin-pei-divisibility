# Native root cyclic source

Research date: 2026-10-27. The [entry](../ENTRY.md) was reread in full for batch 42 from synchronized commit 58fa43f, together with the latest next step. An actual scalar re-rooting has a simple Cauchy-kernel formula and a complete low-degree face table. Its moving vacuum exits \(I_0=dR\mathbf1\). Rotating the original old coefficient in the opposite direction produces a free logarithmic dual current.

The latter gives a precise source obstruction. The prescribed rotation of the old one-current chain would require a primitive of \(dJ_{\epsilon c}(1)\) for every \(c\in C\). At \(c=d\mathbf1\), an actual residue character detects \(d^2J_{\epsilon\mathbf1}(1)\) in the full old-current carrier with its original pole and node conditions. Thus that rotation does not descend through \(C\to U\) within this current carrier. A further genuine collision or auxiliary-source attachment is required. This is not a nonboundary theorem in the full moving-diagonal collision complex.

## Actual re-rooting of the two-field kernel

Retain \(e=d\mathbf1\), \(v=\epsilon\mathbf1\), the main module \(A\oplus\epsilon M\), \(M=U/C\), and the free integrated and auxiliary \(U\). At \(Q=0\), keep the main coordinate \(\rho\), the auxiliary mark \(t\), and moving coordinates \(x,y\). Put

\[
\begin{aligned}
H_{a,t}(s)&=Z(s/t)-Z(s/a),\\
L_\rho(x,y)&=
Z(x/y)-Z(x/t)+Z(y/\rho)-Z(t/\rho).
\end{aligned}
\]

The actual inversion identity gives

\[
\boxed{
L_\rho(x,y)=H_{y,t}(\rho)-H_{y,t}(x).
}
\tag{1}
\]

Consequently the scalar configuration

\[
(\mathbf1_\rho;\ e_x,v_y;\mathbf1_t),
\qquad F=L_\rho(x,y),
\tag{2}
\]

has the literal re-rooted state and kernel presentation

\[
\boxed{
(v_y;\ \mathbf1_\rho,e_x;\mathbf1_t),
\qquad
F=H_{y,t}(\rho)-H_{y,t}(x).
}
\tag{3}
\]

The coefficient at the new main root is resolved in \(C\to U\) before applying its quotient to \(M\). All states in (2)–(3) have weight zero, so there is no omitted positive-weight coordinate factor. The logarithmic forms are transported with the ordered field orientation.

Formula (3) retains the original rational differential after changing which point is the coefficient root. Replacing its kernel by \(L_y(\rho,x)\) would instead give a different section: that function has zero first-main face and would miss the old last-main face of (2).

The new moving ordinary state in (3) is the genuine \(\mathbf1\in A_0\). It is outside \(I_0=dR\mathbf1\). Thus (3) is an actual map of the indicated ambient state/kernel configurations, not a cyclic operator on the native input lattice.

## Every scalar face of this chart

Let \(\mathcal Q_\rho(v)\) denote (2). Let
\[
\mathsf E(v)=[E_d;\epsilon\bar{\mathbf1}],
\qquad
K_v=J_{\epsilon\mathbf1}(1)
=\epsilon\mathbf1\,ds/s
\]
denote respectively the original old current with its main dual coefficient and the free integrated dual logarithmic current on ordinary vacuum coefficients.

The nonzero faces of \(\mathcal Q_\rho(v)\) are

| Face | Actual output |
| --- | --- |
| First auxiliary action | \(+dK_v\) |
| Moving diagonal \(x=y\) | \(-dK_v\) |
| Last main action | \(+\mathsf E(v)\) |

The first main face is zero because \(L_\rho(\rho,y)=0\), and the last auxiliary face is zero because \(L_\rho(x,t)=0\). The two node branches retain their original paired representatives. Hence

\[
b\mathcal Q_\rho(v)=\mathsf E(v).
\tag{4}
\]

Now let \(\mathcal V_y(v)\) denote (3). Its genuine faces are

| Face in the new root chart | Actual output |
| --- | --- |
| First main, \(\rho=y\) | \(+[E_d;\epsilon\bar{\mathbf1}_y]\) |
| First auxiliary, \(\rho=t\) | \(-[E_d;\epsilon\bar{\mathbf1}_y]\) |
| Second main, \(x=y\) | \(+[J_{\mathbf1}(1);\epsilon d\bar{\mathbf1}_y\otimes\mathbf1_t]\) |
| Second auxiliary, \(x=t\) | \(-[J_{\mathbf1}(1);\epsilon\bar{\mathbf1}_y\otimes e_t]\) |
| Moving diagonal \(\rho=x\) | \(0\) |

The first-main output is precisely the old last-main output of (2). The zero diagonal follows from the vanishing of \(H_{y,t}(\rho)-H_{y,t}(x)\) on \(\rho=x\), not from suppressing the unit state product. The two final scalar actions retain their coefficient placements. Their images agree in the actual tensor coefficient module, and both are zero on the scalar main quotient. In the free resolution their equality uses scalar multiplication by \(d\), with its \(C\)-term retained.

The node values of the scalar Cauchy factors are zero; the remaining constant terms have opposite branch actions. Thus the full boundary of (3) is zero. This does not contradict (4): cyclic face identities are not the assertion \(b\tau=\tau b\), and the additional auxiliary face in the table is essential.

The three main/diagonal state products match the cyclic re-rooting of (2), with the inherited orientation signs. The auxiliary faces exhibit the additional source/endpoint data that a full cyclic comparison must carry. The slot change in (3) is kept in the native-to-ambient unit comparison of [the half-unit construction](derived-native-unit-position.md): its elementary position defect is \(R/dR\), and its \(K/L\) unary attachment retains the relative class \(\Xi\). No identification of the moving unit with an allowed \(e\)-current is made.

## The old one-current rotation has a free lift defect

The original old source has moving labels in \(I\), main coefficient \(\epsilon M\), and its genuine auxiliary vacuum. Consider its scalar one-current term

\[
[E_d;\epsilon\bar w],
\qquad w\in U_0=R\mathbf1.
\]

Rotating its two state positions sends the free lift to the literal configuration

\[
(\epsilon w\text{ moving};\ e\text{ at the new main root}),
\]

with constant kernel. Thus its degree-zero lift map is forced to be

\[
\boxed{
\operatorname{rot}_0(w)=dK_w,
\qquad K_w=J_{\epsilon w}(1).
}
\tag{5}
\]

The moving dual input is allowed in the native target and remains free in \(U\). It is not an input of the original ordinary \(I\)-current source.

Changing \(w\) by \(c\in C\) changes (5) by the actual integrated current

\[
\boxed{\operatorname{rot}_0(w+c)-\operatorname{rot}_0(w)=dK_c.}
\tag{6}
\]

Consequently a map on the literal resolved old coefficient \(Q_M=(C\xrightarrow{\iota}U)\), tensored with \(E_d\), must supply an actual degree-two target chain \(L_c\) such that

\[
\boxed{\partial L_c=dJ_{\epsilon\iota c}(1).}
\tag{7}
\]

This is an incoming coefficient-resolution equation. It is not solved by choosing a different lift or by declaring an integrated \(C\)-state zero. At the scalar relation \(c=d\mathbf1\), its right side is

\[
d^2K_v.
\tag{8}
\]

The following detector proves that (7) cannot be supplied within the actual old-current carrier specified next.

## The precise old-current carrier

Work over the nodal separated-mark ring \(S=R_t\), at a fixed main mark. The same argument can be made over
\(B=R_t[\rho^{\pm1},(t-\rho)^{-1}]\) while treating \(\rho\) as a parameter for the current differential.

Let \(\mathfrak l_{\mathrm{old}}^{\mathrm{col}}\) be the actual old current algebra with labels
\[
I\oplus\epsilon U,
\]
with the following geometric conditions:

* Its only marked pole is the old main mark \(\rho\).
* Every component is regular in both nodal branch frames at \(0,\infty\).
* The two branch values satisfy the original gluing with \(\gamma=e^{L_1}(-1)^{L_0}\).
* The auxiliary mark has the original vacuum and no current pole.

Use the actual main coefficient module \(A\oplus\epsilon M\), with \(\epsilon M\) resolved by \(C\to U\). Include the original ordinary Spencer unary relations. The current module bar uses the enveloping algebra of this actual current algebra; no PBW or coefficient-flatness assertion is needed.

The current algebra retains the actual global current, or equivalently its specified pair of node actions together with its marked action. It is not replaced by its operator image on the main marked module. In particular \(E_d\) and \(K_v\) have zero main residue but nonzero individual node actions and logarithmic current classes.

This is an enlargement of the unrestricted original old \(I\)-current source by its genuine free dual currents and ordinary coefficient states. It still has old-current kernels. It does not contain arbitrary moving-diagonal state-product sections or arbitrary nonvacuum auxiliary coefficients.

The adjective “unrestricted” here concerns all old labels and all old kernels with the stated pole and node conditions. It does not remove those geometric conditions.

## An actual coefficient projection and free residue character

Let
\[
\pi_{\mathrm{ord}}:A\oplus\epsilon M\longrightarrow S
\]
be ordinary vacuum projection: it sends \(\mathbf1\) to one and kills positive ordinary weight and every dual coefficient.

This is a module map to the trivial old-current module. For a homogeneous positive ordinary current of weight \(k\), write its nodal frame as
\[
a\,z^{k-1}f(z)\,dz,
\]
where \(f\) is regular at the two nodes and has a pole only at \(\rho\). As in [the original old-source mode bound](nodal-old-scalar-period.md), its actual main expansion has modes
\[
j\le k-1.
\tag{9}
\]
Such a mode cannot lower a positive coefficient of weight \(h\) to weight zero, since \(k+h-j-1\ge h\). Its action on the ordinary vacuum has no scalar creation term.

For an ordinary scalar current, the scalar node values agree. Indeed, scalar projection is preserved by \(\gamma\); the possible positive-weight contribution to vacuum projection vanishes by the invariant vacuum pairing and \(T\mathbf1=0\). The two scalar branch residues are therefore opposite. The residue theorem, with no other marked pole, gives zero main scalar residue. Its scalar identity action on the coefficient is zero.

Every dual-current action has dual output and is killed by \(\pi_{\mathrm{ord}}\). These observations prove

\[
\boxed{
\pi_{\mathrm{ord}}
(\mathfrak l_{\mathrm{old}}^{\mathrm{col}}\cdot
 (A\oplus\epsilon M))=0.
}
\tag{10}
\]

Define the free dual scalar residue

\[
\boxed{
\lambda(J)=
\operatorname{Res}_{z=0}
\operatorname{pr}_{\epsilon\mathbf1}(J)\in S.
}
\tag{11}
\]

There is no division by \(d\). Its normalization is
\[
\lambda(K_v)=1.
\tag{12}
\]

The actual current bracket satisfies
\[
\lambda([J_1,J_2])=0.
\tag{13}
\]
Only a mixed ordinary/dual pair can contribute a dual scalar. If both weights \(k,l\) are positive, that output has product index \(k+l-1\). Its coefficient has the form
\[
\partial_z^{[k+l-1]}(z^{k-1}f(z))\,
z^{l-1}g(z)\,dz.
\tag{14}
\]
Both functions are regular at zero. The Hasse derivative kills every monomial below its order, and any surviving monomial in (14) has nonnegative exponent. It cannot contribute a residue. If one input is scalar, its nonnegative products vanish. Dual/dual products are zero. This proves (13) using the actual products, including their central terms.

An ordinary Spencer image has zero scalar residue, so
\[
\lambda(\nabla_z a)=0.
\tag{15}
\]
The coefficient-resolution differential also has zero \(\pi_{\mathrm{ord}}\)-value: both its source and output are dual. Thus the free \(C\to U\) resolution remains present.

Both node residues of the tested current are explicit:
\[
\operatorname{Res}_{0}K_v=+v,\qquad
\operatorname{Res}_{\infty}K_v=-v.
\tag{16}
\]
The character chooses the original retained branch. Their opposite values verify gluing; they are not a relation making the logarithmic current zero.

## A current-bar detector excludes the required source primitive

Let \(\mathscr A=U_S(\mathfrak l_{\mathrm{old}}^{\mathrm{col}})\). The Lie character (11) gives an augmented algebra map
\[
\widehat\lambda:\mathscr A\longrightarrow S[s],
\qquad J\longmapsto\lambda(J)s.
\]
Put \(\tau(a)=[s]\widehat\lambda(a)\). It satisfies the augmentation derivation law. Define on a one-bar

\[
\boxed{
\mathcal D_{\mathrm{loop}}(m[a])
=\pi_{\mathrm{ord}}(m)\tau(a).
}
\tag{17}
\]

For the actual bar convention
\[
\beta(m[a|b])
=\varepsilon(a)m[b]-m[ab]+bm[a],
\]
equation (10) and the derivation law give
\[
\mathcal D_{\mathrm{loop}}\beta=0.
\]
Equations (15) and the coefficient-resolution observation extend the detector across the ordinary unary and coefficient-resolution terms.

It follows directly that

\[
\boxed{
\mathcal D_{\mathrm{loop}}(K_v)=1,\qquad
\mathcal D_{\mathrm{loop}}(d^2K_v)=d^2\ne0.
}
\tag{18}
\]

Thus no \(L_{d\mathbf1}\) satisfying (7) exists in this old-current carrier. Equivalently, there is no chain map on the original scalar coefficient resolution whose degree-one rotation is (5) and whose target is this carrier. This is a native current calculation; no identification with the separate scalar associative loop model is used.

This obstruction also survives the actual inclusion of the unrestricted original ordinary old source. Write \(j:O_{\mathrm{old}}\to O_{\mathrm{col}}\) for that inclusion. Its moving labels remain ordinary and its main coefficient remains dual; resolved coefficient terms have the same color. Hence \(\mathcal D_{\mathrm{loop}}\) vanishes on its entire degree-one image. The actual relative cone therefore has the cocycle
\[
\mathcal D_{\mathrm{rel}}(y,o)=\mathcal D_{\mathrm{loop}}(y),
\qquad
\mathcal D_{\mathrm{rel}}(d^2K_v,0)=d^2\ne0.
\]
Thus ordinary old-source terms cannot supply (7) in this relative current carrier either. This uses the original current inclusion, not an identical-source double-cone retraction or the finite detector for \(\Omega\).

The original old class \([E_d;\epsilon\bar{\mathbf1}]\) has exact order \(d\) in its original source. Formula (5) would send it to the detected free class \(d[K_v]\). The required resolution equation (7) is the chain-level form of that incompatibility.

The detector is not asserted on arbitrary collision chains with moving-diagonal poles, auxiliary poles, or additional root-node incoming faces. In the already prescribed ordinary-to-second-distribution comparison there is a concrete existing source lift. The actual ordinary-unary zero-bar chain \(K_c\) is closed. With cone convention \(\partial(y,x)=(\partial_Dy+ix,-\partial_Px)\),
\[
\boxed{\partial(0,dK_c)=(dK_c,0).}
\]
Under the field-first total convention, the equivalent source representative carries the corresponding Koszul sign. This uses the prescribed comparison cone and retains its shifted ordinary-source entry; it neither changes that cone nor contradicts the detector on the current-only target or its original-\(I\)-source relative cone. The remaining question is whether this source lift is compatible with the actual root, cyclic and collision faces and the original \(z\)-term.

## The actual node repair retains a logarithmic source term

The companion [paired-root attachment](paired-root-node-attachment.md) keeps both scalar root branches. For the root kernel \(F_\rho=K_\rho(x,y)L_\rho(y,z)\), its branch difference is
\[
F_0-F_\infty=-L_*(y,z),
\qquad
L_*(y,z)=Z(y/z)-Z(y/t).
\]
The corresponding actual parent is
\[
\mathcal S_\rho=(e,e,v;L_\rho(y,z)),
\]
independent of the first coordinate. It has the retained old boundary
\[
b\mathcal S_\rho=-T_{\mathrm{flat}},
\qquad
T_{\mathrm{flat}}=(e,e;1;\epsilon\bar{\mathbf1}_{\mathrm m}).
\tag{19}
\]

Put \(\alpha=Z(t/\rho)\). The genuine root repair is
\[
\widetilde{\mathscr R}
=\mathscr R+\alpha\mathcal S_\rho,\qquad
\widetilde T=T_K+\alpha T_{\mathrm{flat}},
\]
\[
\boxed{
b\widetilde{\mathscr R}=d\mathcal Q-\widetilde T.
}
\tag{20}
\]
The extra old term is part of the boundary, even though the corrected double-marked period of \(\mathcal S_\rho\) is zero.

The corresponding actual path repair is
\[
\boxed{
D_w^\dagger=D_w+\alpha K_w.
}
\tag{21}
\]
In particular, the auxiliary source map on a relation \(c\in C\) retains the additional integrated term \(\alpha K_c\). Its boundary is zero; it is not put to zero. Applying the old-current test to a scalar such loop reads its actual free residue. At the root annulus,
\[
\alpha=\frac{t}{t-\rho}=1+\rho/t+\rho^2/t^2+\cdots,
\]
so its constant term is one. Explicitly, \(\operatorname{CT}_\rho\mathcal D_{\mathrm{loop}}(\alpha K_v)=1\); for \(K_c\), the same test reads its free scalar coefficient. This is the node/old-current residue functional. The degree-four functional \(\Psi_{\mathrm{ann}}\) takes the moving marked residues first and can still give zero on a scalar-spectator copy of \(\alpha K_v\). The actual free-loop term is retained in either case.

The full root commutator corrections remain
\[
\begin{aligned}
S_{\mathsf d}^\dagger(w)
&=S_{\mathsf d}(w)+(D_\rho\alpha)K_w-\alpha K_{(T+L_0)w},\\
S_{\mathsf h}^\dagger(w)
&=S_{\mathsf h}(w)+(\delta_{2,\rho}\alpha)K_w
  -\alpha K_{H_{\mathrm{st}}w}.
\end{aligned}
\tag{22}
\]
They enter the same actual source-bar formula for \(p\ge1\), with \(F_0^\dagger=i_{\mathrm a}^\dagger\):
\[
F_p^\dagger(a[x_1|\cdots|x_p])
=i_{\mathrm a}^\dagger(a)[x_1|\cdots|x_p]
+(-1)^pS_{x_1}^\dagger(a)[x_2|\cdots|x_p],
\]
with its specified bar/internal convention. For nonhorizontal backgrounds \(G\), retain the additional \((D_\rho G)S_{\mathsf d}^\dagger\) in the second correction.

The non-scalar path tests are not erased by (21). Their retained fused map is
\[
\mathcal C_k(f)
=-\epsilon Tu_\omega\,\delta_2f
-6\epsilon u_\omega\,\mathscr Lf
-v\,\delta_2\mathscr Lf.
\]
Since \(\mathcal C_k(1)=0\), adding the constant-current term in (21) leaves the previous nonzero returns
\[
\mathcal C_k(-P(s/t)),\qquad
\mathcal C_k\!\left(-\frac{t^2s}{(s-t)^3}\right)
\tag{23}
\]
with their full background terms. The source-bar correction is therefore retained with its actual collision limit, rather than promoted to an unrestricted cyclic map.

## What the original old source does and does not contain

The two old terms in (20) have different geometric status. The constant product kernel \(T_{\mathrm{flat}}\) is built from two identical logarithmic currents. In the genuine alternating current comparison its exterior expression is
\[
E_d\wedge E_d=0.
\tag{24}
\]
Equivalently, the two ordered constant-current products cancel under antisymmetrization. This identifies the actual current comparison on that expression; it does not set the separate ordered chain \(T_{\mathrm{flat}}\) equal to zero.

By contrast,
\[
T_K=(e,e;K_\rho(x,y);\epsilon\bar{\mathbf1}_{\mathrm m})
\]
has a moving-diagonal pole and its scalar state-product face. It is not the image of an ordinary external product of two old currents merely because its state labels are \(e,e\). The [original source comparison](selected-lift-source-change.md) already keeps such old collision terms in the target until an actual source attachment is provided.

Thus (20) does not justify adjoining every old collision generator to the unrestricted original source. The actual source restriction or preimage used in the finite identical-source cone remains a restriction. In particular, its double-cone equivalence does not prove that \(\Omega\) survives an absolute cone on the unrestricted old source.

There is also a concrete distinction between (7) and a coefficient-position path. For \(c\in C\),
\[
\partial D_c=\operatorname{aux}(c).
\]
Adding the holomorphic spectator \(E_d\) gives the actual auxiliary-coefficient output
\[
\partial(E_d\boxtimes D_c)
=-E_d\boxtimes\operatorname{aux}(c),
\tag{25}
\]
with the usual total sign. Its kernel has no spectator diagonal, so no fusion term has been omitted. This output is not the integrated loop \(dK_c\) in (7). The root derivatives and the \(S^\dagger\)-corrections likewise retain their specified endpoint or free-loop terms.

## Retained source and next attachment

The original free root Tor \((c_0,-w_0)\), \(c_0=dw_0\), is retained before all coefficient quotients. Replacing \(D_w\) by (21) changes its auxiliary source representative by the corresponding \(D_{c_0}^\dagger\), including \(\alpha K_{c_0}\); the path homotopy uses \(D_{w_0}^\dagger\). Neither entry may be omitted. The independent unary relation \(\partial_{\mathrm u}\mathsf k=-2\mathsf u\) and its modulo-four representative \(2\mathsf k\) remain unchanged.

Before any diagonal reduction the total direction remains
\[
\mathsf u_0+\sum_i\mathsf u_i-\mathsf u_{\mathrm{tot}}
=-\partial_{\mathrm u}\mathsf t_q.
\]
The two nonzero root residues are retained as in (16) and the companion's root-node calculation. No summed numerical residue is used to delete a branch.

Finally, a cyclic comparison of the original selected source must still satisfy
\[
\boxed{\partial F(c)=dF(u)-F(z)}
\tag{26}
\]
for its original relation \(\partial c=du-z\). The test \(c_0=d\mathbf1\) in (7) is a coefficient-resolution test; it does not identify that scalar relation with the selected \(z\), replace the selected \(P\)-family by the root \(Q\)-family, or impose \(du=0\).

The new forward data are the actual re-root kernel (1), its complete scalar face table, and the source descent obstruction (7), (18) in the unrestricted old-current carrier with its stated geometry. The authorized ordinary-to-second-distribution cone already supplies the retained source primitive above. The next attachment must make that lift compatible with the actual root, cyclic and collision faces and the original \(z\), using the genuine kernels and every source entry. The current carrier alone cannot supply the primitive, but no inexistence claim is made in the prescribed comparison cone. No full native cyclic operator, full-collision nonvanishing theorem, or arithmetic phase cancellation is asserted.
