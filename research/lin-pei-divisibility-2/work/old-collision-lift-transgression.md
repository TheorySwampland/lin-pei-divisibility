# Old collision lift transgression

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full for batch 30 from `4863939`. The horizontal old-current homotopy extends across the actual coefficient resolution after multiplication by the retained scalar denominator. An explicit three-field collision gives that extension. Before multiplication, its lift-change cycle is represented by a two-scalar old collision on the translated coefficient. An all-degree family of actual old kernels places this relation in an explicit mapping cone and keeps the integral lift period.

The complementary [colored current action cone](colored-current-action-cone.md) gives an actual integral contraction of the one-physical-color module bar. The two constructions concern different differentials: the old kernels below retain their scalar state-product diagonals, while that contraction uses genuine current words and their coefficient actions. No comparison identifying those diagonals with ordinary bar products is assumed.

## The retained coefficient and old kernel

Use the physical colored modules from [the horizontal old-current construction](horizontal-old-current-primitive.md):

\[
W=A\oplus\epsilon U,
\quad W_{\mathrm{main}}=A\oplus\epsilon M,
\quad M=U/C,
\quad J=I\oplus\epsilon U,
\quad I_0=dR\mathbf1.
\tag{1}
\]

The auxiliary coefficient module is \(A_I^\circ\oplus\epsilon U\). The actual old source still has only \(I\)-labels and main coefficient \(\epsilon M\). All rings may be extended to the standing separated-mark base at a fixed sewing truncation, or treated coefficientwise over \(R[[Q]]\). The lattice \(U\) is torsion-free and \(d\ne0\).

For a homogeneous \(v\in U_k\), put

\[
E_d=d\mathbf1\,\frac{dz}{z},
\qquad
O_v(z)=z^kZ'(z,Q)\,\epsilon v\,dz,
\qquad K_0=T+L_0.
\tag{2}
\]

The actual marked actions on the vacuum pair \(\mathfrak v=\mathbf1\otimes\mathbf1\) are

\[
E_d\mathfrak v=0,
\qquad O_v\mathfrak v=-i_1(K_0\bar v),
\qquad i_1(w)=\epsilon w\otimes\mathbf1.
\tag{3}
\]

The old dual current is independent of the auxiliary mark and regular there. Its integrated label is in \(\epsilon U\), including when \(v\in C\). The known horizontal chain is

\[
C_0(v)=-[E_d,O_v;\mathfrak v],
\qquad bC_0(v)=[E_d;i_1(K_0\bar v)]=-i\Omega(v).
\tag{4}
\]

Use the following old two-variable kernel:

\[
\boxed{
K_{\mathrm{old}}(x,y)
=Z(x/y,Q)-Z(x,Q)+Z(y,Q).
}
\tag{5}
\]

It is elliptic in each variable: the constant deck increments cancel separately. Its only possible poles are at the old main mark and the moving diagonal. It differs from the established \(K_t\) by the scalar constant \(Z(t,Q)\), and its old-node representatives use the same integral theta functions. In particular it introduces no denominator or new node pole. Unlike \(K_t\), (5) is independent of the auxiliary parameter.

## The actual old scalar path

For \(n\ge1\) and \(w\in M\), let \(A_n(w)\) be the actual collision chain with \(n\) integrated labels \(d\mathbf1\), main coefficient \(\epsilon w\), auxiliary vacuum, and kernel

\[
K_{\mathrm{old}}(z_1,z_2)\cdots
K_{\mathrm{old}}(z_{n-1},z_n)
\prod_{j=1}^n\frac{dz_j}{z_j}.
\tag{6}
\]

At \(n=1\) the empty product is one, so

\[
A_1(w)=[E_d;i_1(w)].
\tag{7}
\]

These are ordered collision representatives, followed by the actual field-permutation relation. No averaging over the labels and no division by \(n!\) is used.

The complete residue calculation is the old version of [the unit-path calculation](cauchy-unit-path-comparison.md). The first-main face has residue \(-1\) and action sign \(-1\), hence contributes \(+dA_{n-1}\). The last-main face has residue \(+1\) and contributes \((-1)^ndA_{n-1}\). Adjacent collision \(i,i+1\) contributes \((-1)^idA_{n-1}\), because the actual fused state is

\[
(d\mathbf1)_{-1}(d\mathbf1)=d(d\mathbf1).
\tag{8}
\]

Interior-main faces vanish. To see the relevant coefficient directly, for \(y=1+s\),

\[
K_{\mathrm{old}}(x,y)=s^{-1}+1+O(s),
\qquad
K_{\mathrm{old}}(y,z)=-s^{-1}+O(s).
\]

Their product is \(-s^{-2}-s^{-1}+O(1)\), and multiplication by \(dy/y=(1-s+\cdots)ds\) cancels the residue. Nonadjacent scalar collisions have regular coefficients and vanishing nonnegative scalar products. Every auxiliary face is regular. The node faces are paired by the retained full forward sewing.

It follows that

\[
\boxed{
bA_n(w)=
\begin{cases}
dA_{n-1}(w),&n\ge2\text{ even},\\
0,&n\text{ odd}.
\end{cases}}
\tag{9}
\]

For example, the three faces of \(A_2\) are \(+d,+d,-d\), so

\[
bA_2(w)=d[E_d;i_1(w)].
\tag{10}
\]

For \(n\ge2\), these are genuine old collision chains with diagonal poles. Using them inside the original old source requires its specified collision enlargement; they are not already old Chevalley wedges.

## Append the actual old dual current

Let \(Q_n(v)\), of degree \(n+1\), have the first \(n\) scalar labels and path kernel from (6), followed by the independent integrated old dual current \(O_v(z)\). Both marked coefficient states are the genuine vacuum. Thus

\[
Q_1(v)=[E_d,O_v;\mathfrak v]=-C_0(v).
\tag{11}
\]

There is no moving-diagonal pole between the dual variable and a scalar variable. The corresponding regular collision would require a nonnegative product with the scalar state, and is zero. All scalar faces therefore give exactly the first term in (12) below. The only remaining marked face is the dual-main face: its action is \(-K_0\bar v\), and its ordered action sign is \((-1)^{n+1}\). The auxiliary dual action on the vacuum is zero. Hence

\[
\boxed{
bQ_n(v)=\varepsilon_n dQ_{n-1}(v)
+(-1)^nA_n(K_0\bar v),
\qquad
\varepsilon_n=
\begin{cases}1,&n\text{ even},\\0,&n\text{ odd}.
\end{cases}
}
\tag{12}
\]

The first term is absent at \(n=1\). This formula includes all marked, moving-diagonal, and sewn node faces. In particular the three scalar faces at \(n=2\) contribute \(d[E_d,O_v]\), and the dual-main face contributes \(+A_2(K_0\bar v)\).

Define

\[
B_n(v)=(-1)^nQ_n(v),\qquad B_1(v)=C_0(v).
\]

Then the uniform signed form is

\[
\boxed{bB_n(v)=A_n(K_0\bar v)-\varepsilon_n dB_{n-1}(v).}
\tag{13}
\]

These are actual integral kernel identities. The compatibility with \(b^2=0\) is visible: at even \(n\), the two copies of \(dA_{n-1}(K_0\bar v)\) cancel; at odd \(n\), the scalar-path differential is zero.

Every displayed kernel is independent of \(t\), and the auxiliary coefficient is the vacuum. Therefore the physical marked connection satisfies

\[
\nabla_t A_n(w)=A_n(\partial_tw),
\qquad
\nabla_t B_n(v)=B_n(\partial_tv).
\tag{14}
\]

The homotopies below are consequently strictly horizontal on constant coefficients.

## The degree-three lift relation

Put

\[
\boxed{R(v)=-B_2(v)=-Q_2(v).}
\tag{15}
\]

Equivalently, this is minus the ordered chain with labels \((d\mathbf1,d\mathbf1,\epsilon v)\), scalar factor \(K_{\mathrm{old}}(x,y)\), and independent old dual-current factor \(O_v(z)\). Equation (13) gives

\[
\boxed{bR(v)=dC_0(v)-A_2(K_0\bar v).}
\tag{16}
\]

For an actual integral lift change \(c\in C\), the coefficient \(K_0\bar c\) is zero. The retained integrated label need not be zero. Thus

\[
\boxed{bR(c)=dC_0(c).}
\tag{17}
\]

This is an actual collision filler for the \(d\)-multiple of the lift cycle, using the original scalar label \(d\mathbf1\). It does not divide that label by \(d\).

There is a more informative relation for a torsion coefficient. If \(d\bar v=0\), then \(c=dv\in C\), and (16) becomes

\[
\boxed{bR(v)=C_0(c)-A_2(K_0\bar v).}
\tag{18}
\]

Both terms on the right are closed. Consequently

\[
\boxed{[C_0(dv)]=[A_2(K_0\bar v)]}
\tag{19}
\]

in the specified collision enlargement. This is the secondary old state-product term left after trying to descend the fixed horizontal homotopy through \(C\hookrightarrow U\). The fact that \(K_0\bar v\) is an old-current action does not by itself fill its two-scalar collision: the actual chain implementing that action is precisely (16), which also retains \(C_0(dv)\).

## The whole coefficient resolution after multiplication by \(d\)

Place the actual two-term coefficient resolution in degrees two and one:

\[
L_2=C\xrightarrow{\ \iota\ }L_1=U.
\tag{20}
\]

The included old-face map is

\[
F_1(v)=i\Omega(v)=-A_1(K_0\bar v),
\qquad F_2(c)=0.
\tag{21}
\]

The original prescribed degree-one homotopy is \(-C_0(v)\). Extending it requires a degree-three filler of \(C_0(c)\), exactly as in the horizontal-current note.

Equations (4) and (17) now give an actual horizontal homotopy for the multiplied map on the entire two-term resolution:

\[
\boxed{
H^{(d)}_1(v)=-dC_0(v),\qquad
H^{(d)}_2(c)=R(c),\qquad
bH^{(d)}+H^{(d)}\partial_L=dF.
}
\tag{22}
\]

On degree two, the two terms are \(dC_0(c)\) and \(-dC_0(c)\). Thus (22) is not only a collection of pointwise torsion statements; it is an integral linear homotopy on the actual coefficient resolution. It is a collision homotopy. A cyclic extension still needs a genuine native cyclic operation or an ordinary-bar image of these diagonal chains.

## The actual kernel family has a mapping-cone presentation

For an \(R\)-module \(V\), let \(\mathcal K_d(V)\) be the complex in positive degrees with one copy of \(V\) in every degree and differential multiplication by \(d\) in even degrees, zero in odd degrees. The actual coefficient map

\[
f:U\longrightarrow M,\qquad f(v)=K_0\bar v
\tag{23}
\]

commutes with those differentials. Equations (9) and (13) define an explicit chain map

\[
\boxed{
\operatorname{Cone}\bigl(
\mathcal K_d(U)\xrightarrow{\ f\ }\mathcal K_d(M)
\bigr)
\longrightarrow Y_{\mathrm{coll}},
\quad w_n\longmapsto A_n(w),\quad v_n[1]\longmapsto B_n(v).
}
\tag{24}
\]

Here \(Y_{\mathrm{coll}}\) is the specified old/new colored collision enlargement containing the displayed kernels. This is a map defined by actual state-labelled sections and their computed faces. No claim that it is injective or a quasi-isomorphism is made: other physical collision chains can create additional relations.

The source in degree two has a particularly explicit homology presentation:

\[
\boxed{
H_2\operatorname{Cone}(f)
=
\frac{\{(w,v)\in M\oplus U:d w+K_0\bar v=0\}}
{\{(K_0\bar u,-du):u\in U\}}.
}
\tag{25}
\]

The class corresponding to \(C_0(c)\) is \((0,c)\). The relation for \(u=v\) identifies \((0,dv)\) with \((K_0\bar v,0)\), recovering (19) before mapping into the collision complex. Since \(U\) has no \(d\)-torsion, the long exact sequence is

\[
0\longrightarrow M[d]
\longrightarrow H_2\operatorname{Cone}(f)
\longrightarrow
\ker\bigl(U/dU\xrightarrow{\ K_0\ }M/dM\bigr)
\longrightarrow0.
\tag{26}
\]

Within this exact kernel presentation, \((0,c)\) vanishes precisely when

\[
\boxed{c=dv\text{ for some }v\in U,
\qquad K_0\bar v=0.}
\tag{27}
\]

If \(c\notin dU\), its nonzero class modulo \(dU\) is retained by the right-hand map of (26). If \(c=dv\), the remaining element is the actual coefficient \(K_0\bar v\in M[d]\). These are exact statements about the source of the actual kernel map (24), not a nonvanishing theorem after adjoining every physical collision. They locate the precise terms that a further contraction must handle.

## The ordinary bar must realize the diagonal relation

The current-to-bar map already sends \(C_0(c)\) to

\[
p_0(c)=n_0[E_d|O_c]-n_0[O_c|E_d].
\tag{28}
\]

An extension of that map over (17) must therefore supply an actual bar chain satisfying

\[
br_{d}(c)=d p_0(c).
\tag{29}
\]

The collision calculation proves (29) only after such an extension exists. Its scalar diagonal uses (8), whereas the ordinary enveloping-algebra bar multiplies current words. Those products have not been identified by replacing the scalar state with its label.

The new [action-cone contraction](colored-current-action-cone.md) gives an exact test for the ordinary-bar equation with no missing coefficient action. Write \(\mathfrak l\) for the ordinary \(I\)-current algebra, \(\mathfrak k\) for the integrated dual current module, and

\[
\mathsf V=\mathfrak k\otimes\mathsf M_0,
\qquad \mu(k\otimes m)=km.
\]

Under that actual contraction, the module-bar image of (28) is

\[
\boxed{(0,\zeta_c),\qquad
\zeta_c=(O_c\otimes\mathfrak v)[E_d].}
\tag{30}
\]

The unmultiplied ordinary filler exists exactly when there are allowed ordinary-current bar chains \(y,x\) with

\[
\beta y=-\zeta_c,
\qquad \beta x=-\mu y.
\tag{31}
\]

For (29), the same equations have \(d\zeta_c\) in place of \(\zeta_c\). The explicit finite inverse of that contraction then constructs the actual filler. In particular (17) imposes a concrete compatibility requirement on any proposed state-product comparison, rather than providing an ordinary-bar filler without that comparison.

The absolute endpoint has its dual color in the coefficient position of the same action cone. Its exact criterion is instead

\[
[\xi_\sigma]\in
\operatorname{im}\bigl(
\mu_*:H_1\mathcal B(U(\mathfrak l),\mathsf V)
\longrightarrow H_1\mathcal B(U(\mathfrak l),\mathsf M_1)
\bigr).
\tag{32}
\]

The actual geometric primitive \(P(v)+C_0(v)\) fills that endpoint in the collision complex. Equations (31)–(32) specify the two distinct ordinary-current comparisons needed to carry that primitive and its integral lift relation into the bar.

The original old \(I\)-source, integrated dual-\(C\) labels, and auxiliary \(\epsilon U\)-states remain present throughout. In particular the source \(M[d]\) in (26) is not set to zero by choosing a torsion representative, and no root permutation has been imposed on it. The new result is the actual all-degree kernel relation (13), its degree-three transgression (16), and the horizontal resolution homotopy (22). Removing the remaining factor \(d\), supplying the state-product bar comparison, and retaining the prescribed cyclic and root homotopies remain additional tasks.
