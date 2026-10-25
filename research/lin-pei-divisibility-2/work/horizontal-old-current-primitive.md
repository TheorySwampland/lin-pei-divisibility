# Horizontal old-current primitive

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full for batch 29 from 6eb1618. The old current term of the actual colored primitive has an explicit horizontal nullhomotopy after inclusion in the new colored current complex. It uses a genuine old dual-state current and the original scalar label \(d\mathbf1\), with no division. Its current-to-bar image gives an exact Connes-compatible nullhomotopy on the integral lift source. The descent obstruction to the original torsion source is an explicit degree-two lift cycle, rather than an unspecified marked-parameter commutator.

This result does not construct a Connes operator on the complete collision complex. It identifies a native old-source homotopy and its precise source limitation. The complementary [integral connection transfer](cyclic-connection-transfer.md) gives all higher connection formulas if the remaining actual collision comparison is supplied.

## The actual old dual current

Use the established colored modules

\[
W=A\oplus\epsilon U,
\quad W_{\mathrm{main}}=A\oplus\epsilon M,
\quad M=U/C,
\quad J=I\oplus\epsilon U,
\quad I_0=dR\mathbf1.
\tag{1}
\]

The auxiliary coefficient module contains the genuine vacuum. Work over the accepted marked base \(S=K[t,t^{-1},(t-1)^{-1}]\), with \(K=R[Q]/Q^N\), or coefficientwise over \(R[[Q]]\). All parameter differentiation fixes \(Q\).

For a homogeneous integral lift \(v\in U_k\), \(k>0\), define

\[
\boxed{
O_v(z)=z^kZ'(z,Q)\,\epsilon v\,dz
=-P(z,Q)z^{k-1}\epsilon v\,dz,
\qquad P=-z\partial_zZ.
}
\tag{2}
\]

The elliptic function \(P\) is integral, has only the old main pole, and belongs to the accepted old-node lattice. Thus (2) is an actual geometrically old current with an allowed integrated dual label \(\epsilon v\in J\). It is available in the new colored current complex. The original old source has only \(I\)-labels, so (2) is not silently adjoined to that source.

Put

\[
E_d=d\mathbf1\,\frac{dz}{z},
\qquad \mathfrak v=\mathbf1\otimes\mathbf1,
\qquad K_0=T+L_0.
\tag{3}
\]

The current \(E_d\) is central: every nonnegative product of its scalar state with another state vanishes. Its marked actions on \(\mathfrak v\) vanish, and its node residues are retained by the same forward sewing relation as the earlier old source.

The complete marked action of (2) on \(\mathfrak v\) is

\[
\boxed{O_v\mathfrak v=-i_1(K_0\bar v),\qquad
i_1(w)=\epsilon w\otimes\mathbf1.}
\tag{4}
\]

Indeed, at the main coordinate \(s=z-1\),

\[
z^kZ'(z,Q)=-s^{-2}-k s^{-1}+O(1).
\]

The creation identities \((\epsilon v)_{-2}\mathbf1=\epsilon Tv\) and \((\epsilon v)_{-1}\mathbf1=\epsilon v\) give \(-(T+k)\bar v\). At the auxiliary mark the coefficient is regular, and every nonnegative mode of the dual field annihilates the vacuum. The current is old and has the prescribed node sewing; no auxiliary or node face has been omitted to obtain (4).

## A horizontal native nullhomotopy

The old term in the genuine colored primitive is

\[
\Omega(v)=-[E_d;\epsilon K_0\bar v].
\tag{5}
\]

Use the actual current Chevalley convention

\[
b[X,Y;m]=[X;Ym]-[Y;Xm]-[[X,Y];m].
\tag{6}
\]

Equations (3)–(4) give the explicit degree-two chain

\[
\boxed{C_0(v)=-[E_d,O_v;\mathfrak v],
\qquad bC_0(v)=-i\Omega(v).}
\tag{7}
\]

This is a genuine two-current relation, with one physical dual label. It does not replace the diagonal state-product collision by a Chevalley wedge: only the retained old face is being contracted.

The actual coordinate connection is

\[
\nabla_t=\partial_t+t^{-1}(T+L_0)_{\mathrm{aux}}
\tag{8}
\]

on coefficient states, and differentiates the global current coefficient at fixed \(z\). Both current kernels in (7) are independent of \(t\), and the auxiliary coefficient is the vacuum. Consequently

\[
\boxed{
\nabla_t C_0(v)=C_0(\partial_t v),
\qquad \nabla_t\Omega(v)=\Omega(\partial_t v).
}
\tag{9}
\]

For constant \(v\), both sides are zero. In particular, (7) supplies a strictly horizontal old-source homotopy; it does not require a scalar gauge or a denominator in the residue characteristic.

If \(P(v)\) is the actual colored collision primitive with \(bP=\sigma+i\Omega\), then

\[
\boxed{b(P(v)+C_0(v))=\sigma(\bar v).}
\tag{10}
\]

The absolute primitive (10) exists in the specified colored collision enlargement. It still contains its genuine collision part \(P(v)\). Equation (10) does not claim that \(P(v)+C_0(v)\) is a pure-current primitive or that its normalized period vanishes.

## Relation to differentiated root transport

This horizontal choice can be compared with the actual Cauchy transport. Let

\[
D_{\epsilon v}=H_t(z)z^{k-1}\epsilon v\,dz,
\qquad H_t(z)=Z(z/t)-Z(z),
\]
\[
q(v)=[D_{\epsilon v};\mathfrak v],
\qquad bq(v)=i_t(v)-i_1(\bar v).
\tag{11}
\]

The connection identity on the actual current action gives, for constant \(v\),

\[
b\bigl(t\nabla_tq(v)-q(K_0v)\bigr)=i_1(K_0\bar v).
\tag{12}
\]

There is an exact labelled-current version of (12):

\[
\boxed{
t\partial_tD_{\epsilon v}-D_{\epsilon K_0v}
=-\mathcal N_{1,\epsilon v}-O_v,
}
\tag{13}
\]

where

\[
\mathcal N_{1,\epsilon v}
=\bigl(\epsilon Tv\,z^kH_t
+\epsilon v\,\partial_z(z^kH_t)\bigr)dz
\]

is the established global translation-null current. To check (13), use \(t\partial_tH_t=-(z/t)Z'(z/t)\) and \(\partial_zH_t=t^{-1}Z'(z/t)-Z'(z)\). All terms are integral and are actual allowed current representatives.

With \(W(v)=[E_d,D_{\epsilon v};\mathfrak v]\), equation (13) gives

\[
\boxed{
t\nabla_tW(v)-W(K_0v)
=C_0(v)-[E_d,\mathcal N_{1,\epsilon v};\mathfrak v].
}
\tag{14}
\]

The last term is a labelled degree-two cycle. Its current acts by zero, but it has not been declared a boundary. Thus (7) is a specific horizontal primitive replacing the differentiated transport primitive, with their exact difference retained. Any comparison fixing the original differentiated homotopy must also handle that displayed translation cycle. The integral unary translation bar supplies its proposed additional homotopy only in the enlarged unary model where that bar is actually installed.

## The actual current-bar image

Let \(\Phi\) be the established integral current-to-Hochschild map into the one-coefficient bar of \(\mathsf E=U(\mathfrak g)\ltimes\mathsf N\), and write \(n_0=\iota(\mathfrak v)\). Its image of (7) is the explicit chain

\[
\boxed{
p_0(v)=n_0[E_d|O_v]-n_0[O_v|E_d],
\qquad bp_0(v)=-f\Phi_1\Omega(v).
}
\tag{15}
\]

The two-current identity (6), including its state actions, proves (15). The original relative collision-bar equation

\[
bp=z_\sigma+f\Phi_1\Omega(v)
\]

therefore has the exact equivalent form

\[
\boxed{
\exists p\text{ with the prescribed old face}
\quad\Longleftrightarrow\quad
\exists p_\sigma\text{ with }bp_\sigma=z_\sigma.
}
\tag{16}
\]

The correspondence is \(p_\sigma=p+p_0(v)\), \(p=p_\sigma-p_0(v)\). This reduction to the absolute endpoint is now justified by an actual horizontal old-face primitive. It was not justified merely by zero action or by a zero-mode trace of \(\Omega\).

The Hopf retraction gives the corresponding module-bar identity. Set

\[
q_0(v)=\mathfrak v[E_d|O_v]-\mathfrak v[O_v|E_d].
\]

Then

\[
\beta q_0(v)=-i_1(K_0\bar v)[E_d],
\tag{17}
\]

so the earlier fixed-face cycle

\[
\xi_v=-i_1(\bar v)[D_{d\mathbf1}]
+i_1(K_0\bar v)[E_d]
\]

has the same module-bar class as the absolute endpoint \(-i_1(\bar v)[D_{d\mathbf1}]\). The endpoint's filling remains the substantive state-product comparison. The calculation does not infer that its module-bar class vanishes.

## Connes compatibility on the actual lift source

All bars in (15) are horizontal for constant \(v\), and the genuine current-bar Connes operator commutes with that connection. Hence

\[
\nabla_tBp_0(v)=0,
\qquad bBp_0(v)=Bf\Phi_1\Omega(v).
\tag{18}
\]

There is an explicit full mixed nullhomotopy, without an infinite search for connection corrections. Put the free integral lift module \(U\) in degree one and take its free mixed envelope \(\mathbb F(U[1])=U[1]\oplus\eta U[1]\), with \(Bv=\eta v\), \(B\eta v=0\), and zero Hochschild differential. Define the actual mixed map

\[
F(v)=f\Phi_1\Omega(v),\qquad
F(\eta v)=Bf\Phi_1\Omega(v).
\]

Then the degree-one map

\[
\boxed{H(v)=-p_0(v),\qquad H(\eta v)=Bp_0(v)}
\tag{19}
\]

satisfies, with \(D=b+uB\),

\[
\boxed{D H+H D=F,
\qquad \nabla_tH=H\partial_t.}
\tag{20}
\]

For example, the two \(uBp_0\) terms cancel on \(v\), while (18) gives the equation on \(\eta v\). This is an actual all-order nullhomotopy for the stated old-cycle family and its free mixed envelope. It does not identify that envelope with the complete native old complex. Its parameter homotopy has zero higher correction because the chosen primitive is strictly horizontal.

## The old relative degree-two cycle and its first cyclic test

Retain the original old-source inclusion in the relative current bar. The pair

\[
\boxed{\kappa_v=(p_0(v),\Phi_1\Omega(v))}
\tag{21}
\]

is an actual horizontal relative Hochschild two-cycle. In the native collision cone it is represented by \((C_0(v),\Omega(v))\). It records the difference between the relative primitive \((P,-\Omega)\) and the absolute primitive \((P+C_0,0)\); its old component has not been erased.

Let

\[
\eta_v=(q_0(v),\Phi^{\mathrm{mod}}_1\Omega(v))
\tag{22}
\]

be its corresponding cycle in the actual old/new module-bar cone. The established natural Hopf section sends \(\eta_v\) exactly to \(\kappa_v\). Therefore the [first Connes test](current-bar-retraction.md#the-first-connes-obstruction-is-exact) applies to this concrete old-source class:

\[
\boxed{
\kappa_v\text{ has a negative cyclic lift in this relative current bar}
\quad\Longleftrightarrow\quad[\eta_v]=0.
}
\tag{23}
\]

Every such lift is exact in that bar. If \([\eta_v]\ne0\), the first obstruction is the actual class \([B\kappa_v]\); it cannot be eliminated by the marked connection, since \(\kappa_v\) is already horizontal. More generally the projection from the parameter envelope to the relative mixed complex is a chain map, so adjoining the \(dt\)-component cannot create a lift whose projected leading chain violates (23).

Thus the corrected global scalar old two-cycle cannot be identified directly with a nontrivial \(\kappa_v\) in this one-coefficient bar while retaining its nonzero cyclic normalization. The connection comparison of this old term is now explicit; its primary cyclic class and the required native coefficient object remain different data. No survival claim for \([\eta_v]\) after all physical collision relations is made here.

## The divided-translation extension

The same construction supplies more than the first translation relation. For every \(j\ge1\), use the integral Hasse derivative and define

\[
O_j(v)=(-1)^jz^{k+j-1}\partial_z^{[j]}Z(z,Q)\,\epsilon v\,dz.
\tag{24}
\]

The coefficient \(z^j\partial_z^{[j]}Z\) is elliptic: Hasse differentiation removes the constant deck increment of \(Z\), and the factor \(z^j\) restores its weight. Its Fourier coefficients are integral binomial coefficients. Its nodal rational coefficient vanishes at both branches. Thus this is an actual old current, with no division by \(j!\) and no extra unary chain carrier.

Its only main principal part is \(z^{k+j-1}(z-1)^{-j-1}\), and consequently its vacuum creation state is

\[
R_j(v)=\sum_{i=0}^j
\binom{k+j-1}{j-i}T^{(i)}v.
\tag{25}
\]

The auxiliary vacuum action is zero. Therefore the actual horizontal two-current chain

\[
\boxed{C_j(v)=[E_d,O_j(v);\mathfrak v],
\qquad bC_j(v)=[E_d;i_1(R_j(\bar v))]}
\tag{26}
\]

gives the corresponding old-source nullhomotopy. At \(j=1\), this is exactly \(C_0(v)\) from (7).

These homotopies cover all integral divided-translation relations. Indeed, with

\[
\delta_i(v)=T^{(i)}v-\binom{-k}{i}v,
\]

Vandermonde's identity gives

\[
R_j(v)=\sum_{i=1}^j
\binom{k+j-1}{j-i}\delta_i(v),
\quad
\sum_{i=0}^j\binom{k+j-1}{j-i}\binom{-k}{i}
=\binom{j-1}{j}=0.
\tag{27}
\]

The coefficient of \(\delta_j\) is one. Thus integral triangular elimination of the chains (26) supplies a horizontal primitive for \([E_d;i_1(\delta_j(\bar v))]\), for every \(j\). Their actual current-bar images and the two-term mixed homotopies (19) are equally horizontal. This gives a concrete homological factorization of the included old scalar-current coefficient map through the divided-translation quotient. It does not impose that quotient on the original coefficient lattice or declare its higher relation cycles zero.

## The exact torsion-source and root limitation

The homotopy (19) is linear on actual integral lifts. For \(c\in C\),

\[
\Omega(c)=0,
\qquad bp_0(c)=0,
\qquad p_0(v+c)-p_0(v)=p_0(c).
\tag{28}
\]

The current \(O_c\) is still an integrated label in \(\epsilon U\). Its zero main action does not set the chain \(p_0(c)\) to zero.

This gives the precise next equation on the original coefficient resolution. Place \(U\) in degree one and \(C\) in degree two, with differential the actual inclusion \(C\hookrightarrow U\). The old-face map sends \(v\) to \(f\Phi_1\Omega(v)\) and the degree-two term to zero. Extending the fixed homotopy \(H(v)=-p_0(v)\) across this resolution requires an actual linear degree-three choice

\[
\boxed{b r(c)=p_0(c)\qquad(c\in C).}
\tag{29}
\]

Equation (29) is necessary and sufficient for that ordinary homotopy extension on the two-term source. A cyclic extension and a prescribed root operation must additionally retain the Connes images and their comparison homotopies. The module-bar retraction identifies its ordinary obstruction with the class \([q_0(c)]\), using the actual labelled currents and old inclusion.

The construction is available at any fixed old root: in its normalized coordinate \(z/r\), use \(-P(z/r)(z/r)^{k-1}\epsilon v\,d(z/r)\) and the same scalar differential \(E_d\). Coordinate covariance preserves the displayed local residue calculation. This does not permute the root state into the moving list. Such a permutation still encounters the original scalar-lattice discrepancy and the torsion kernel from [root transport](root-transport-resolution.md). In particular the cycles (28) cannot be discarded by observing that their ambient torsion state tensor is zero.

The additional state-labelled comparison now has a concrete target: construct (29), the absolute endpoint filling in (16), and their source/root-compatible images. On the actual old lift source, the marked-parameter Connes compatibility itself is already supplied by (19)–(20). General all-order transfer introduces no new arithmetic denominators once the remaining integral collision comparison and its connection homotopies are given, but those chain data cannot be replaced by a formal Cartan operator on relative \(S\)-bars.
