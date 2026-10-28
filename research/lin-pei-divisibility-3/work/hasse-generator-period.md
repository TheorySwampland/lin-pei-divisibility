# Hasse generator relations and the exact Virasoro period

The stress cycle \(Q(\omega,1;\varphi_0)\) has an explicit boundary after multiplication by two. For the universal integral Virasoro seed, this is sharp even with every diagonal-pole relation and every state Hasse-translation relation retained:

\[
H_1(C_\bullet^{(0)})\cong R/2R.
\]

An actual PBW module deformation modulo two detects the surviving class. It also detects a nonzero quartic period in the external signed \(C_4\) Tate source. These are statements about the universal Virasoro source. Additional states and relations of a strongly rational target can kill the corresponding literal cycle; no extension of the detector across those relations is asserted.

The low-grade current calculation also gives unit-coefficient identifications between current generator periods and \(Q(\omega,0;-)\). No clearing scalar \(\alpha\), original Bockstein normalization, or physical dual is rescaled. The universal Lin–Pei proposition remains unresolved. These are author derivations awaiting independent review.

## The retained source and its low-grade cycle

Use the full sphere source of [holomorphic-cycle-period.md](holomorphic-cycle-period.md), with the literal restricted dual and full state Hasse current relations. Its nonnegative-index vacuum-right cycles are

\[
Q(u,j;\varphi)=[u;j;\varphi;\mathbf1],
\qquad
\deg\varphi=\operatorname{wt}u-j-1.
\tag{1}
\]

The degree-two differential retains the collision and all four endpoint residues, with the signs of [Cardoso–van Ekeren–Guzman–Heluani, equation (4.2)](https://arxiv.org/html/2408.06444v1#S4). Every chain below has total conformal degree zero.

Put \(J=S_1\), let \(\varphi_0\) be the normalized vacuum functional, and abbreviate

\[
s=Q(\omega,1;\varphi_0),\qquad
t(\varphi)=Q(\omega,0;\varphi)\quad(\varphi\in J^\vee),
\qquad
c(x)=Q(x,0;\varphi_0)\quad(x\in J).
\tag{2}
\]

Here the symbols denote actual cycles; equations in homology will be marked explicitly.

## An explicit stress boundary

The polynomial-kernel two-chain

\[
b_s=z_2^2\,\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1
\]

has the full boundary

\[
\boxed{d_2b_s=2s.}
\tag{3}
\]

For the collision, the kernel is independent of \(z_1-z_2\), so only \(\omega_0\omega=T\omega\) contributes. Its sign is negative, giving \(-Q(T\omega,2;\varphi_0)\). The Hasse relation gives \(Q(T\omega,2;\varphi_0)=-2s\). The zero-endpoint actions kill the vacuum. At infinity the only possible extra functional is \(\varphi_0\circ L_1\) on \(S_1\), and it vanishes because \(L_1S_1=0\). Thus (3) has no omitted endpoint or central term.

In particular, \(s\) is a boundary at every prime over three. At two, (3) provides a possible order-two class; it does not provide a unit-coefficient annihilation.

The higher divided descendants have the exact relation

\[
\boxed{
Q(T^{[r]}\omega,r+1;\varphi_0)
=(-1)^r(r+1)s.
}
\tag{4}
\]

This follows directly from the full Hasse current quotient. It retains the distinction between state Hasse translation and an additional integrated divided Möbius action on an arbitrary module extension.

## Current relations with unit coefficients

For currents use \(x_1y=\kappa(x,y)\mathbf1\), and write \(\kappa_x=\kappa(x,-)\in J^\vee\). Three literal two-chain calculations give

\[
\boxed{
\begin{aligned}
d_2\bigl(z_2\,\omega\otimes x\otimes\varphi_0\otimes\mathbf1\bigr)
&=c(x)-t(\kappa_x),\\
d_2\bigl(\omega\otimes x\otimes\varphi\otimes\mathbf1\bigr)
&=-t(\varphi\circ x_0),\\
d_2\bigl(x\otimes y\otimes\varphi_0\otimes\mathbf1\bigr)
&=-c([x,y]).
\end{aligned}
}
\tag{5}
\]

The first collision is \(-Q(Tx,1;\varphi_0)=c(x)\); its infinity contact is exactly \(-t(\kappa_x)\). In the second line the collision \(Q(Tx,0;-)\) is zero by the Hasse relation, while the current zero-mode action on the dual is retained. In the last line both endpoints vanish and the collision gives the Lie bracket.

Thus the actual current periods satisfy

\[
[c(x)]=[t(\kappa_x)],
\qquad
[t(\varphi\circ\operatorname{ad}_x)]=0.
\tag{6}
\]

Every current generator class may therefore be expressed through the stress index-zero functional space without inverting the current Gram matrix. This does not identify \(J\) with \(J^\vee\): the image of \(\kappa:J\to J^\vee\) can be proper.

There is also a full diagonal-pole relation for a current normal product:

\[
\boxed{
d_2\left(
\frac{z_2}{z_1-z_2}\,
x\otimes y\otimes\varphi_0\otimes\mathbf1
\right)
=-Q(x_{-1}y,1;\varphi_0).
}
\tag{7}
\]

All four endpoint terms vanish by their actual grades. The same calculation for the Virasoro normal product gives

\[
d_2\left(
\frac{z_2^3}{z_1-z_2}\,
\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1
\right)
=-Q(\omega_{-1}\omega,3;\varphi_0).
\tag{8}
\]

In (8), the only potential endpoint actions are \(L_1\) on \(S_1\) and \(L_0\) on \(S_0\), both zero. Equations (7)–(8) are actual collision identities, not relations in an ordinary CE complex that omits diagonal poles.

These rows may be combined with the actual strong-generator state relations of a target. They do not, by themselves, turn (3) into a unit annihilation at two.

## The universal integral Virasoro seed

Let \(\mathcal V_R\) be the universal integral Virasoro vertex algebra of central charge \(c=24n\), with its standard PBW basis

\[
L_{-r_1}\cdots L_{-r_k}\mathbf1,
\qquad r_1\ge\cdots\ge r_k\ge2.
\tag{9}
\]

It is generated as an integral vertex algebra by \(\omega=L_{-2}\mathbf1\). The central coefficients are integral because

\[
[L_m,L_\ell]
=(m-\ell)L_{m+\ell}
+\frac c2\binom{m+1}{3}\delta_{m+\ell,0},
\qquad c/2=12n\in R.
\tag{10}
\]

The negative-word PBW lattice is closed under all state modes and Hasse translations. One can verify this inside the characteristic-zero universal Virasoro algebra using the integer iterate formula, exactly as in the conformal seed construction. No positive-characteristic Virasoro classification theorem is needed.

The finite generator theorem in [holomorphic-cycle-period.md](holomorphic-cycle-period.md#reducing-the-inserted-state-to-strong-generators) applies to this seed without requiring rationality. There is one strong generator of weight two, and \((\mathcal V_R)_1=0\). Consequently

\[
R\,s\twoheadrightarrow H_1(C_\bullet^{(0)}(\mathcal V_R)).
\tag{11}
\]

Combined with (3), this proves that the entire homology is a quotient of \(R/2R\). The next construction proves that there is no further quotient.

## A PBW deformation that detects the class

Assume \(2\) is not invertible in \(R\), and put

\[
\overline R=R/2R,\qquad
A=\overline R[\epsilon]/(\epsilon^2).
\]

The following construction is obtained by base change from an actual characteristic-zero module, so it does not infer a VOA module merely from the Virasoro commutators.

Start with the PBW Verma lattice over \(R[h]\) of central charge \(c\) and highest vector \(v_h\):

\[
L_m v_h=0\ (m>0),\qquad L_0v_h=hv_h.
\]

Its basis consists of the negative-mode monomials with parts at least one. Every \(L_m\) preserves this lattice by (10). All modes of every state of \(\mathcal V_R\) also preserve it: write the state as a negative word in \(\omega\) and apply the integer iterate formula recursively. The module identities hold in the characteristic-zero Verma module over \(K(h)\), hence hold on this torsion-free lattice. It is therefore an actual \(\mathcal V_R\)-module over \(R[h]\).

Base change by \(h\mapsto\epsilon\) and \(R\to\overline R\). In the resulting Verma module the vector \(L_{-1}v_\epsilon\) is singular:

\[
L_1L_{-1}v_\epsilon=2\epsilon v_\epsilon=0,
\qquad
L_mL_{-1}v_\epsilon=0\quad(m\ge2).
\tag{12}
\]

Quotient by the submodule it generates. The resulting \(A\)-module \(E\) has the free PBW basis with parts at least two. Indeed, the singular submodule has exactly the PBW monomials ending in at least one \(L_{-1}\); right multiplication by \(L_{-1}\) on the ordered negative-mode PBW basis is injective. Since every VOA state mode is an integral combination of Virasoro mode words, this is a quotient by a full VOA submodule.

Reduction modulo \(\epsilon\) and multiplication by \(\epsilon\) identify the quotient and submodule with the vacuum module over \(\overline R\). Thus there is an actual graded self-extension

\[
\boxed{
0\longrightarrow\mathcal V_{\overline R}
\longrightarrow E
\longrightarrow\mathcal V_{\overline R}
\longrightarrow0.
}
\tag{13}
\]

In its PBW splitting, the modes differ from those of the vacuum module by

\[
L_m^E=L_m\quad(m\ne0),\qquad
L_0^E=L_0+\epsilon I.
\tag{14}
\]

For positive modes, the parameter \(h\) enters a PBW commutation only when a matching pair produces \(2rL_0\), so that dependence vanishes in characteristic two. Negative modes do not depend on \(h\). This proves (14) on every PBW vector.

Let \(\xi(u,z)\) be the off-diagonal module field in this splitting. Then

\[
\boxed{\xi(\omega,z)=z^{-2}I.}
\tag{15}
\]

State Hasse translation is retained:

\[
\xi(T^{[r]}u,z)=\partial_z^{[r]}\xi(u,z),
\qquad
\xi(T^{[r]}\omega,z)
=(-1)^r(r+1)z^{-r-2}I.
\tag{16}
\]

An integrated divided Möbius action on the endpoint extension \(E\) has not been supplied or assumed. It is different from (16).

## The detector annihilates the full sphere boundary

For an integral sphere one-chain, define the \(\overline R\)-valued functional

\[
\psi\bigl([u;m;\varphi;v]\bigr)
=\overline\varphi\left(
\operatorname{Res}_z z^m\xi(\overline u,z)\overline v
\right).
\tag{17}
\]

This functional respects every full Hasse current relation. By (16), its value on the Hasse relation of order \(r>0\) is the residue of a total Hasse derivative, which is zero. This uses the integer Hasse product rule and not division by \(r!\).

It also annihilates the full raw \(d_2\)-image. The off-diagonal part of the actual module Jacobi identity for (13) is exactly the residue identity obtained by applying (17) to the collision and four endpoint terms. The two terms in each order are

\[
Y(u,z_1)\xi(v,z_2)+\xi(u,z_1)Y(v,z_2)
\]

and

\[
Y(v,z_2)\xi(u,z_1)+\xi(v,z_2)Y(u,z_1).
\]

Their difference is the collision insertion of \(\xi(Y(u,z_1-z_2)v,z_2)\). Hence every \(d_2\)-boundary has value zero. This is a direct use of module Jacobi over \(\overline R\), with the same contragredient endpoint signs; no integral Ext comparison theorem is invoked.

Finally, (15) gives

\[
\boxed{\psi(s)=
\varphi_0\operatorname{Res}_z z\cdot z^{-2}\mathbf1=1\in\overline R.}
\tag{18}
\]

If \(a\,s\) were a boundary for some \(a\in R\), (18) would force \(a\in2R\). Conversely (3) proves that every element of \(2R\) annihilates the class. Therefore

\[
\boxed{
\operatorname{Ann}_R([s])=2R,\qquad
H_1(C_\bullet^{(0)}(\mathcal V_R))\cong R/2R.
}
\tag{19}
\]

When \(2\) is a unit, (3) and (11) give zero homology, in agreement with the same formula. In particular, the universal Virasoro contribution vanishes at three and has exactly one \(R/2R\) stress class at two.

## A nonzero universal quartic period

The functional (17), placed in degree one and zero in all other degrees, is a chain map

\[
\psi:C_\bullet^{(0)}(\mathcal V_R)\longrightarrow\overline R[1].
\]

Use the signed \(C_4\) action and totalization convention of [dyadic-sphere-transgression.md, equation (8)](dyadic-sphere-transgression.md#four-explicit-rotation-corrections): group degree \(p\), internal degree \(q\), total degree \(q-p\), with group differential \(g-1\) for even \(p\) and \(N\) for odd \(p\).

Place \(s^{\otimes4}\) in bidegree \((3,4)\), of total degree one. It is a cycle: \(ds=0\), the signed rotation acts by \(-1\), and \(N(s^{\otimes4})=0\). The fourth tensor power of \(\psi\) sends it to \(1\) in the same bidegree of the Tate complex of \(\overline R[4]\). On that target the signed action is trivial in characteristic two, and both \(g-1\) and \(N=4\) vanish. There are no internal differentials. Thus the image is a nonzero homology class.

Moreover, the same tensor in bidegree \((2,4)\) has group boundary \(-2s^{\otimes4}\). Consequently

\[
\boxed{
R\,[s^{\otimes4}_{(3,4)}]\cong R/2R
}
\tag{20}
\]

inside the external signed \(C_4\) Tate homology of this universal source. This detection is at the original normalization and uses no deeper clearing.

Equation (20) does not say that this class is the sphere image of a circle variation for an eligible target, or that the original marked evaluator detects it. It proves that full state Hasse relations and Virasoro collision relations alone do not force every external quartic period to vanish.

## A Griess-product boundary at two

Suppose \(S_1=0\), and let \(a,b\in S_2\). There is a further literal polynomial-kernel relation:

\[
\boxed{
d_2\bigl(z_1z_2\,a\otimes b\otimes\varphi_0\otimes\mathbf1\bigr)
=-Q(a_0b,2;\varphi_0)-Q(a_1b,1;\varphi_0).
}
\tag{21}
\]

Indeed, write \(z_1=z_2+x\) in the collision residue. The two kernel terms \(z_2^2+xz_2\) give exactly the two displayed states. Both zero-endpoint actions kill the vacuum. Each infinity action is precomposition by the index-one mode of a weight-two state on \(S_0\), hence also vanishes.

Put \(u=a_0b\in S_3\). Using the same full residue differential, the complete translation boundary specializes to

\[
d_2\bigl(z_2^3\,\omega\otimes u\otimes\varphi_0\otimes\mathbf1\bigr)
=3Q(u,2;\varphi_0).
\]

The contact involving \(\varphi_0\circ T\) is zero by degree, and the other contact is a functional on \(S_1=0\). Therefore, whenever \(3\) is a unit, (21) gives the explicit primitive

\[
\boxed{
\begin{aligned}
Q(a_1b,1;\varphi_0)
={}&d_2\left(
-z_1z_2\,a\otimes b\otimes\varphi_0\otimes\mathbf1\right.\\
&\left.\hspace{2.6em}
-\frac13z_2^3\,\omega\otimes(a_0b)\otimes\varphi_0\otimes\mathbf1
\right).
\end{aligned}
}
\tag{22}
\]

The only inverse in this formula is the unit \(3^{-1}\); neither \(\alpha\) nor a physical dual has been changed.

If the seed is integrally strongly generated in weight two and \(S_1=0\), the finite generator reduction and (22) give a surjection

\[
\boxed{
\frac{S_2}
{\operatorname{span}_R\{a_1b:a,b\in S_2\}}
\ \twoheadrightarrow\ H_1(C_\bullet^{(0)}(S)),
\qquad
a\longmapsto[Q(a,1;\varphi_0)].
}
\tag{23}
\]

This is a quotient assertion, not an isomorphism for an arbitrary target. Its source is killed by \(2\), since \(\omega_1a=2a\). For the universal Virasoro seed \(S_2=R\omega\) and \(\omega_1\omega=2\omega\); the detector above proves that (23) is exactly \(R/2R\) in that case. Additional Griess products in a target can shrink this quotient, and if their span is all of \(S_2\), its sphere \(H_1\) vanishes.

## Consequence for the target generator calculation

For every target seed the explicit identities (3)–(8) remain valid. At three, the scalar stress generator disappears with a unit coefficient. The current classes can be expressed through \(t(J^\vee)\) by (5), and the actual coadjoint-current relations in (6) can be imposed without choosing a perfect current pairing. At two, a weight-two strongly generated seed with \(S_1=0\) has the further concrete Griess quotient (23).

At two, the universal calculation proves that no argument using only the universal Virasoro relations and full state Hasse translation can replace \(2s=0\) by \(s=0\). A target may have additional actual state and generator relations that kill this literal cycle. The module detector (13) is not asserted to extend across them, and no homology injection from the universal Virasoro source into the target source is claimed.

The remaining task for a target is therefore an explicit relation from those additional states, or a justified stronger structure on the endpoint modules, compatible with the original \(\alpha\), Bockstein, Ward map, and physical dual. The calculation isolates the exact universal dyadic residue and removes the corresponding ternary stress contribution; it does not decide the general divisibility statement.
