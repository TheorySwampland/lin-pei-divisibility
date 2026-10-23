# Cauchy unit path comparison

The actual Cauchy insertion is a homotopy for multiplication by the scalar-current denominator on the entire positive-degree unit-path complex. Its square on the scalar-current cycle is an explicit nonzero three-field chain, detected by an integral residue with value one. On the colored primitive, its mixed-relation defect is exactly the retained lift-period cycle. A formal root rotation has a separate, explicit failure of ellipticity. These are comparisons inside the specified global collision diagram, without a claim of a full native cyclic equivalence. Written 2026-10-23.

## Scope and insertion

The [entry](../ENTRY.md) was reread in full. Retain \(I_0=dR\mathbf1\), \(M=U/C\), the genuine cotangent color, and the actual marked modules of [the colored primitive](colored-unit-current-primitive.md). Put

\[
H(z)=Z(z/t)-Z(z),\qquad
K(x,y)=Z(x/y)-Z(x)+Z(y)-Z(t),
\]
\[
F(x,y)=K(x,y)H(y),\qquad
\mathcal G(x,y)=F(x,y)-H(x)H(y).
\tag{1}
\]

For \(q\mathbf1\in I_0\), define \(h_q\) on a displayed positive-degree collision chain by prepending the field \(q\mathbf1\) and multiplying the scalar coefficient by \(K(z_0,z_1)\). Retain the coefficient states and their coordinate transport. This is one specified operation on actual global kernels, with node representatives given by products of the existing integral representatives. The differential identity below is proved on the complete unit-path complex and on the displayed colored primitive; it is not assumed on every arbitrary collision chain.

## The actual path complex

For \(u\in M\) and \(n\ge1\), let \(T_n(u)\) have \(n\) moving labels \(d\mathbf1\), main coefficient \(\epsilon u\), auxiliary vacuum, and kernel

\[
\boxed{f_n=K(z_1,z_2)\cdots K(z_{n-1},z_n)H(z_n).}
\tag{2}
\]

Every moving frame is \(dz_i/z_i\). In particular \(T_1=\sigma\), \(T_2\) has the binary kernel \(F\), and \(T_3\) has the genuine rooted ternary kernel \(K_{12}K_{23}H_3\). Write \(b\) for the full collision differential.

All faces can be evaluated using the unit's sole mode \((d\mathbf1)_{-1}=d\,\mathrm{id}\):

* The first-main face contributes \(+dT_{n-1}\).
* The last auxiliary face contributes \((-1)^n dT_{n-1}\), since \(K(z,t)=H(z)\).
* Adjacent collision \(i,i+1\) contributes \((-1)^i dT_{n-1}\). The fused state is \(d^2\mathbf1=d(d\mathbf1)\), retaining the allowed current basis.
* Interior main faces vanish. Their two kernel factors start with \(-s^{-2}-s^{-1}\); multiplication by the weight-zero frame \((1+s)^{-1}\) leaves no \(s^{-1}\) coefficient. The last main face vanishes by the same calculation for \(K(z,1+s)H(1+s)\).
* Nonadjacent collisions have regular coefficients and only nonnegative unit products, hence vanish. All other auxiliary faces are regular and vanish on the vacuum.

The node faces are paired through the existing full forward sewing. Therefore

\[
\boxed{
bT_n(u)=
\begin{cases}
dT_{n-1}(u),&n\ge2\text{ even},\\
0,&n\text{ odd}.
\end{cases}}
\tag{3}
\]

For \(n\ge2\), the coefficient is \(d\sum_{i=0}^n(-1)^i\). For \(n=1\), the main and auxiliary scalar actions cancel separately. Since \(h=h_d\) satisfies \(hT_n=T_{n+1}\),

\[
\boxed{(bh+hb)T_n=dT_n\qquad(n\ge1).}
\tag{4}
\]

This is a homotopy for scalar multiplication on the positive-degree path complex. If \(T_0(u)=\epsilon u\otimes\mathbf1\) is included and \(hT_0=T_1\), then \((bh+hb)T_0=0\), not \(dT_0\). Thus (4) cannot be used in degree zero unless \(du=0\) already.

The old tower \(T_n^{\rm old}(u)\), with kernel \(K_{12}\cdots K_{n-1,n}\), has the same formulas. Its last-main face replaces the last-auxiliary face with the same sign and coefficient. Here \(T_1^{\rm old}(u)=[E_d;\epsilon u]\). For higher degree these are old collision chains with diagonal poles, so adjoining them enlarges a source presented initially only by Chevalley current chains.

## A genuine Hochschild comparison

Let

\[
\boxed{A_d=R[e]/(e^2-de),}
\tag{5}
\]

and make \(M\) a symmetric \(A_d\)-bimodule through the augmentation \(e\mapsto d\). Its normalized Hochschild chains are

\[
\overline C_n(A_d,M)
=M\otimes_R(A_d/R\mathbf1)^{\otimes n}
=M\otimes_R(Re)^{\otimes n}.
\tag{6}
\]

Each endpoint action contributes \(d\), and each internal product replaces \(e^2\) by \(de\). Thus their Hochschild boundary is exactly (3), and

\[
\boxed{u\mid e^{\otimes n}\longmapsto T_n(u)}
\tag{7}
\]

is an actual all-degree chain map, with the evident degree-zero coefficient map. The global residues prove this comparison; the differential has not been imposed by analogy.

The internal generator \(e\) records the basis \(d\mathbf1\) as distinct from \(d\) times an adjoined unit. Thus (5) retains the actual multiplication of the scalar ideal. Hochschild chains with coefficients in a bimodule do not by themselves provide the root rotation of a cyclic module. A square-zero extension by \(M\) supplies additional color placements, whose comparison to the native marked modules remains additional work. No Connes operator is inferred merely from (7).

## The nonzero square

There is an integral residue retraction of (7). On a scalar coefficient with \(n\) identical unit labels, first apply

\[
\operatorname{Alt}_n f
=\sum_{\pi\in S_n}\operatorname{sgn}(\pi)
f(z_{\pi(1)},\ldots,z_{\pi(n)}),
\tag{8}
\]

then take successive logarithmic residues at \(z_n=t,z_{n-1}=t,\ldots,z_1=t\), using the ordered residue convention. Antisymmetrization respects the signed field-permutation relation, so the composite descends to collision chains. The residues also kill an exact differential in any moving unit coordinate, respecting the unit-sector translation quotient.

Its value on \(f_n\) is one. The first residue forces the permuted path to end at \(z_n\), because every \(K\)-factor is regular at an auxiliary point. It replaces the final \(K\)-factor by \(H\). The next residue forces the preceding path vertex to be \(z_{n-1}\); induction forces the identity permutation, with coefficient and sign one. No division by \(n!\) occurs.

For \(n=3\), the successive coefficients are explicitly

\[
\operatorname{Alt}_3(K_{12}K_{23}H_3)
\longmapsto F(x,y)-F(y,x)
\longmapsto H(x)\longmapsto1.
\tag{9}
\]

Consequently

\[
\boxed{h^2\sigma(u)=T_3(u)\ne0\quad\text{if }u\ne0.}
\tag{10}
\]

This detects a chain, not an asserted full-complex homology class. If \(du=0\), every collision differential in the pure moving-unit sector on that coefficient is zero, since every action or fused product contributes \(d\). Hence (10) cannot be filled within that unit-only sector. Nonunit fields or a moving dual color can still contribute further boundaries in the larger complex. The detector is not asserted to be a cocycle on every state color.

Thus \(h\) fails the square-zero identity required of a strict mixed operator, even on the selected \(d\)-torsion path. Equation (4) also implies \(bh^2=h^2b\) in positive degrees, making this failure an explicit degree-two chain map. A further homotopy or a different cyclic construction is required.

## The colored primitive defect

For a homogeneous integral lift \(v\in U_k\), the existing identity is

\[
b\mathcal P(v)=\sigma(\bar v)+i\Omega(v),\qquad
\Omega(v)=-[E_d;\epsilon(T+k)\bar v].
\tag{11}
\]

The same actual insertion gives

\[
h_q\mathcal P(v)=\mathcal R_{q\mathbf1,d\mathbf1,\epsilon v},
\qquad\text{kernel }K(x,y)\mathcal G(y,z),
\]
\[
h_q\sigma(\bar v)=\mathcal Z_{q,d}(v)
=\mathcal T_{q\mathbf1,d\mathbf1}(F;\epsilon\bar v\otimes\mathbf1),
\]
\[
h_q\Omega(v)=-\mathcal O_{q,d}(v)
=-\mathcal T_{q\mathbf1,d\mathbf1}
(K;\epsilon(T+k)\bar v\otimes\mathbf1).
\tag{12}
\]

Thus \(\mathcal Z\) is the output of a uniform kernel operation, not a guessed Connes image. The complete [ternary calculation](colored-ternary-unit-rotation.md), including the auxiliary-middle face, gives

\[
b h_q\mathcal P(v)
=d\mathcal P_q(v)-\mathcal Z_{q,d}(v)+i\mathcal O_{q,d}(v),
\tag{13}
\]

where \(\mathcal P_q\) uses \(q\mathbf1\). Since \(q\in dR\), multilinearity inside the allowed lattice gives \(d\mathcal P_q=q\mathcal P\), without adjoining an allowed \(\mathbf1\)-current. Therefore

\[
\boxed{b h_q\mathcal P(v)+h_q b\mathcal P(v)=q\mathcal P(v).}
\tag{14}
\]

When \(d\bar v=0\), the precise defect for \(h=h_d\) is

\[
\boxed{
b h\mathcal P(v)+h\sigma(\bar v)+i h\Omega(v)
=\mathcal P(dv).
}
\tag{15}
\]

Its right side is the genuine lift-change cycle, because \(dv\in C\). Torsion of \(\bar v\) does not erase a chain whose integrated dual label is the integral lift \(v\in U\). If all dual positions are quotiented to \(\epsilon M\), the right side vanishes and (15) becomes anticommutation through this displayed primitive. The square obstruction (10) remains.

The old term \(h\Omega\) is a degree-two collision chain. A cofiber retaining only the original Chevalley source must explicitly adjoin that generator before using the relative form of (15). This is the same computed source extension as in the preceding ternary relation, not an implicit change to the original current cone.

## The root rotation defect

Formally rotate the root and two moving inputs by re-rooting \((1,x,y)\) at \(y\). In root-normalized coordinates,

\[
(x,y,t)\longmapsto(X,Y,T)=(1/y,x/y,t/y).
\tag{16}
\]

This substitution has order three on the full root-coordinate chart, with ordinary state-coordinate transport understood. Even its scalar kernel part fails to preserve the existing global elliptic carrier over the fixed marked chart. Set

\[
L(x,y)=K(x,y)-H(x)
=Z(x/y)-Z(x/t)+Z(y)-Z(t).
\tag{17}
\]

Direct substitution, using inversion of \(Z\), gives

\[
\boxed{
\rho\mathcal G
=\mathcal G_{t/y}(1/y,x/y)
=\bigl(Z(x/y)-Z(x/t)\bigr)L(y,x).
}
\tag{18}
\]

Since the first factor increases by one under \(y\mapsto Qy\), while the second is elliptic,

\[
\boxed{
(\rho\mathcal G)(x,Qy)-(\rho\mathcal G)(x,y)=L(y,x).
}
\tag{19}
\]

The anomaly has logarithmic auxiliary residue \(-1\) at \(y=t\); it is not an old kernel that can be discarded in the relative construction. The second rotated coefficient satisfies

\[
\rho^2\mathcal G
=\bigl(Z(x)-Z(t)\bigr)\bigl(H(x)-H(y)\bigr),
\]
\[
(\rho^2\mathcal G)(Qx,y)-(\rho^2\mathcal G)(x,y)
=-H(x)+H(y).
\tag{20}
\]

A useful global correction is exact:

\[
\boxed{
\rho\mathcal G+\bigl(Z(y)-Z(t)\bigr)L(y,x)
=L(x,y)L(y,x)=P(t)-P(x/y),
}
\tag{21}
\]

where \(P=-z\partial_zZ\). The last equality follows from the integral quadratic and binary Fay identities. The corrected kernel is elliptic and has only a moving-diagonal double pole. The correction summand is not itself a global old section, so (21) is not already an old-source homotopy or a cyclic operation satisfying the face identities.

The established native data are the path chain map (7), the lift-period defect (15), and the nonzero square (10). A Connes comparison must additionally handle the root anomalies (19)–(20), the coefficient colors, and the old collision source, while replacing or coherently correcting the insertion whose square is detected above.
