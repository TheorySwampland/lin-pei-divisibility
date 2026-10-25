# Cyclic permutation code and actual interface

## Scope

This note identifies the actual cyclic endpoint of the universal odd cyclic-permutation paired base as a discrete-torsion orbifold. For an even number of blocks it also gives an actual isomorphism with its full quantum-symmetry orbifold. These statements retain the vertex products, rather than only the character or the fusion ring. The natural common-base interface nevertheless kills an explicit nonzero part of the critical weight space. This is an obstruction to an injective state comparison through that interface; it does not exclude a selected trace congruence.

The input is an eligible holomorphic VOA \(V\) of central charge \(24n\), with \(n\geq1\), an odd integer \(m\geq3\), and a number of blocks \(k\geq1\). The paired base is the one in [the open-chain commutant note](open-chain-commutant.md#universal-permutation-base). No classification of \(V\), current-factor hypothesis, or formal character realization is used.

## Base and label

Put \(A=\mathbb Z/m\), let \(g\) be the cyclic permutation of the \(m\) tensor factors of \(T_0=V^{\otimes m}\), and set

\[
U=T_0^{\langle g\rangle},\qquad
B=U^{\otimes k},\qquad
T=T_0^{\otimes k},\qquad
G=A^k.
\tag{1}
\]

The type-zero cyclic orbifold labeling gives simple \(U\)-modules \(U_{a,b}\), where \(a\) is the twist and \(b\) is the electric charge, with

\[
D=A\oplus A,\qquad
q(a,b)=\frac{ab}{m}\pmod{\mathbb Z}.
\tag{2}
\]

The required cyclic fusion and quadratic-form statement is [van Ekeren–Möller–Scheithauer, §5](https://arxiv.org/html/1507.08142v3). The nonvacuum modules have positive conformal weights, as established for this permutation base in the linked commutant note. Their Theorems 4.1–4.2 therefore construct an actual VOA extension for each isotropic subgroup of \(D^k\), holomorphic when the subgroup is Lagrangian.

Choose the paired coordinates

\[
a=i-j,\qquad b=i+j,\qquad
q(i,j)=\frac{i^2-j^2}{m}.
\tag{3}
\]

Thus the paired diagonal \(i=j\) is electric and its extension is \(T_0\). This fixes the sign convention that otherwise exchanges the two basic orbifolds.

Write \((Pi)_t=i_{t+1}\), with subscripts modulo \(k\). The usual cyclic matching \(j_t=i_{t+1}\) has support

\[
L_+=\{((1-P)i,(1+P)i):i\in A^k\},\qquad
W_+=\bigoplus_{(a,b)\in L_+}U_{a,b}^{(k)},
\tag{4}
\]

where \(U_{a,b}^{(k)}=\bigotimes_tU_{a_t,b_t}\). The map from \(i\) is injective because \(2i=a+b\). Also

\[
\sum_ta_tb_t=\sum_t(i_t^2-i_{t+1}^2)=0.
\tag{5}
\]

Consequently \(L_+\) is Lagrangian, and (4) is the actual cyclic paired extension \(W_k\). In the same coordinates, the original tensor product \(T\) has electric support

\[
E=\{(0,b):b\in A^k\}.
\tag{6}
\]

For use below, a multiplicity-free simple-current VOA extension on a fixed isotropic support is unique up to an isomorphism fixing its base. Indeed, the ratio of two nonzero product systems is a normalized ordinary 2-cocycle on the support. Locality makes that ratio symmetric. A symmetric complex-valued 2-cocycle on a finite abelian group is a coboundary: its central extension is abelian and splits because \(\mathbb C^\times\) is divisible. Rescaling the individual simple summands gives the required isomorphism. This argument supplies the product-level uniqueness used here; uniqueness is not inferred from equality of characters.

## Orbifold reconstruction

Let

\[
H=\ker\bigl(\Sigma:A^k\longrightarrow A\bigr),\qquad
\Sigma(a)=\sum_ta_t.
\tag{7}
\]

The flux projection of \(L_+\) is \((1-P)A^k=H\). For \(a\in H\), choose \(i_1=0\) and solve \(a=(1-P)i\). Then

\[
i_t=-\sum_{u<t}a_u,\qquad
b_t(a)=-a_t-2\sum_{u<t}a_u.
\tag{8}
\]

Changing the solution \(i\) adds a constant to \(b\), which pairs trivially with \(H\). For \(a,c\in H\) this gives the well-defined alternating pairing

\[
\begin{aligned}
\beta(a,c)
&=\sum_tb_t(a)c_t\\
&=\sum_{u<t}(a_tc_u-a_uc_t)\quad\text{in }A.
\end{aligned}
\tag{9}
\]

The second identity uses \((\sum_ta_t)(\sum_tc_t)=0\). Put \(\zeta_m=e^{2\pi i/m}\) and define

\[
\alpha(a,c)=\zeta_m^{\sum_{u<t}a_tc_u}.
\tag{10}
\]

The exponent is bilinear, so \(\alpha\) is a normalized 2-cocycle, and

\[
\frac{\alpha(a,c)}{\alpha(c,a)}=\zeta_m^{\beta(a,c)}.
\tag{11}
\]

In the convention where the \(a\)-twisted selected sector has \(H\)-character \(c\mapsto\alpha(a,c)/\alpha(c,a)\), the holomorphic discrete-torsion orbifold of \(T\) by \((H,\alpha)\) has \(B\)-support

\[
\{(a,b):a\in H,\quad b\cdot c=\beta(a,c)
\text{ for every }c\in H\}=L_+.
\tag{12}
\]

For each fixed \(a\), the allowed \(b\)'s differ by \(H^\perp=A\mathbf1\), exactly as in (8). This is the abelian specialization of the subgroup/cocycle branching rule in [Evans–Gannon, Corollary 2, equation (3.5)](https://arxiv.org/html/1804.11145v1). Their Theorem 4(a) applies to the present solvable permutation group and central charge divisible by 24. Equivalently, one can construct (12) directly as the isotropic VOA extension already obtained in (4). The product uniqueness above then identifies these extensions over \(B\):

\[
W_k\cong\operatorname{Orb}_{H,\alpha}(V^{\otimes mk}).
\tag{13}
\]

Here \(\operatorname{Orb}\) denotes the holomorphic extension of \(T^H\) with the specified sector selection; the fixed-point subalgebra alone is \(T^H\). Reversing the convention for discrete-torsion characters replaces \(\alpha\) by its inverse and requires the corresponding sign change in (12).

## Complement and even-length isomorphism

The signed matching \(j_t=-i_{t+1}\) gives another Lagrangian support

\[
L_-=\{((1+P)i,(1-P)i):i\in A^k\},\qquad
W_-=\bigoplus_{(a,b)\in L_-}U_{a,b}^{(k)}.
\tag{14}
\]

If \(b_q\) is the polarization of \(q\), then

\[
\begin{aligned}
b_q(L_+(i),L_-(j))
&=\frac{((1-P)i)\cdot((1-P)j)}{m}\\
&\quad+\frac{((1+P)i)\cdot((1+P)j)}{m}\\
&=\frac{4i\cdot j}{m}\pmod{\mathbb Z}.
\end{aligned}
\tag{15}
\]

Since \(m\) is odd, this pairing is perfect. Hence

\[
L_+\cap L_-=0,\qquad D^k=L_+\oplus L_-.
\tag{16}
\]

The character group \(\widehat L_+\cong A^k\) acts on \(W_+\) by the grading automorphisms, and its fixed-point VOA is \(B\). The complementary isotropic subgroup \(L_-\) identifies this metric group, with the specified electric support \(L_+\), with the untwisted double of \(\widehat L_+\). Thus its anomaly is trivial, and \(W_-\) is the full quantum-symmetry orbifold of \(W_+\), with the untwisted sector normalization specified by that complement. This describes an actual holomorphic extension; no equality between \(W_-\) and \(W_+\) has yet been used.

There is an actual equality of isomorphism classes when \(k\) is even. A reflection \(r_0\) of the \(m\) physical tensor positions normalizes \(\langle g\rangle\), with \(r_0gr_0^{-1}=g^{-1}\), and restricts to an involution of \(U\). On the simple-module labels it sends

\[
(a,b)\longmapsto(-a,-b),\qquad
(i,j)\longmapsto(-i,-j).
\tag{17}
\]

To check the normalization in (17), the twist and the electric charge both invert. Any remaining additive shear would have the form \(b\mapsto-b+ta\); preservation of (2), evaluated at \(a=1\), forces \(t=0\).

Apply \(r_0\) on alternating blocks and the identity on the others. This gives a conformal involution \(r\) of \(B\). With \(\epsilon_{t+1}=-\epsilon_t\), its action on a positive matching is

\[
i'_t=\epsilon_ti_t,\qquad
j'_t=\epsilon_ti_{t+1}=-i'_{t+1}.
\tag{18}
\]

The signs close around the cycle exactly when \(k\) is even. Thus \(r\) transports the actual extension algebra on \(L_+\) to one on \(L_-\). Product uniqueness yields a conformal VOA isomorphism

\[
F:W_+\xrightarrow{\ \cong\ }W_-,\qquad F|_B=r,
\qquad k\text{ even}.
\tag{19}
\]

This is the precise self-orbifold statement. It is an isomorphism of the complete vertex products, with a specified nontrivial action on the common base. It does not identify individual \(B\)-sectors pointwise, and it is not an isomorphism fixing \(B\). The construction does not give (19) for odd \(k\).

## Common-base interface

The intersection with the original electric extension is

\[
E\cap L_+=\{(0,t\mathbf1):t\in A\}.
\tag{20}
\]

Indeed, \((1-P)i=0\) forces \(i\) constant and \((1+P)i=2i\) then ranges over all constant charge vectors. These are precisely the electric characters trivial on \(H\). Thus the common extension can be identified, compatibly with its vertex products, as

\[
Q=T^H=\bigoplus_{t\in A}U_{0,t\mathbf1}^{(k)}
\subset T,\ W_+.
\tag{21}
\]

Both branching decompositions are multiplicity-free into pairwise nonisomorphic simple \(B\)-modules. It follows from Schur's lemma that every \(B\)-module map \(\Phi:T\to W_+\) factors as

\[
T\xrightarrow{P_H}Q\xrightarrow{\phi}Q
\hookrightarrow W_+,\qquad
P_H=\frac1{|H|}\sum_{h\in H}h,
\tag{22}
\]

where \(\phi\) is scalar on each of the \(m\) summands of (21). In particular, an interface intertwining the unchanged base cannot transport any of the other electric sectors into the twisted sectors of \(W_+\).

There is an explicit kernel at the critical weight. Assume \(k\geq2\) and put

\[
N=nmk=\frac{c_T}{24}=\frac{c_{W_+}}{24},\qquad
u=L_{-N}^{V}\mathbf1\in V_N.
\tag{23}
\]

The vector \(u\) is nonzero: the Virasoro relation gives

\[
L_Nu=\frac{24n}{12}N(N^2-1)\mathbf1\ne0.
\tag{24}
\]

For each of the \(m\) physical tensor positions in the first block, put \(u\) in that position and the vacuum in all other positions and blocks, obtaining \(e_0,\ldots,e_{m-1}\in T_N\). These vectors are independent by their distinct tensor multidegrees. The map \(H\to A\), \(a\mapsto a_1\), is surjective, and the action on

\[
M=\operatorname{span}_{\mathbb C}\{e_0,\ldots,e_{m-1}\}
\tag{25}
\]

is the regular cyclic permutation representation. Therefore

\[
P_He_j=\frac1m\sum_{s=0}^{m-1}e_s,\qquad
\ker(P_H|_M)=
\left\{\sum_sc_se_s:\sum_sc_s=0\right\},
\tag{26}
\]

and every map in (22) kills this \((m-1)\)-dimensional subspace of the actual critical weight space. This also excludes a VOA homomorphism \(T\to W_+\) that fixes \(B\), since such a map would be \(B\)-linear and a nonzero homomorphism from the simple VOA \(T\) would be injective.

The arithmetic feature of this example is elementary and limited. For a prime \(p\nmid m\), the explicit permutation lattice

\[
M_{(p)}=\bigoplus_{s=0}^{m-1}\mathbb Z_{(p)}e_s
\tag{27}
\]

has the split decomposition

\[
M_{(p)}=
\mathbb Z_{(p)}\!\left(\sum_se_s\right)
\oplus\left\{\sum_sc_se_s:\sum_sc_s=0\right\}.
\tag{28}
\]

Thus the average remains a split, noninjective idempotent at precisely those primes where its denominator is a unit. This lattice is a specified permutation lattice inside a complex weight space; no integral form of the entire VOA is being assumed or constructed. Loss of these \(m-1\) states alone proves no failure of a selected trace congruence and excludes no comparison that does not intertwine the unchanged \(B\)-action.

## Product obstruction for the self-orbifold projection

The complementary pair also separates the actual isomorphism (19) from a projection operator that resembles a duality relation. Since (16) holds,

\[
\operatorname{Hom}_B(W_+,W_-)=\mathbb C P_B,
\tag{29}
\]

where \(P_B\) projects to the common vacuum \(B\)-sector and then includes it in \(W_-\). For even \(k\), regard \(R=rP_B\) as a graded linear endomorphism of \(W_+\), and set \(d=m^{k/2}\), \(D=dR\). Then

\[
R^2=P_B,\qquad
D^2=\sum_{\chi\in\widehat L_+}\chi,\qquad
D\chi=\chi D=D.
\tag{30}
\]

These are identities of actual graded linear operators. They do not make \(R\) a VOA homomorphism or certify a categorical defect.

To see the precise product loss, decompose \(x=\sum_{\ell\in L_+}x_\ell\) and \(y=\sum_{\ell\in L_+}y_\ell\). Additivity of the extension grading and the fact that \(r\) is an automorphism of \(B\) give

\[
RY(x,z)y-Y(Rx,z)Ry
=r\sum_{\ell\ne0}Y(x_\ell,z)y_{-\ell}.
\tag{31}
\]

The right side takes values in \(B\), so the displayed use of \(r\) is defined. It need not vanish. For a nonzero \(\ell\), choose paired top states \(x\in(W_+)_\ell\), \(y\in(W_+)_{-\ell}\) of common positive integral conformal weight \(h\). The invariant form is nondegenerate between these contragredient sectors, and top states are killed by \(L_1\). After scaling one state,

\[
x_{2h-1}y=\mathbf1,
\qquad Rx=Ry=0.
\tag{32}
\]

Thus a channel omitted by the projection returns the vacuum through the actual vertex product. The full self-orbifold isomorphism (19) preserves this product by transporting sectors; the projection in (30) discards it. A selected arithmetic trace comparison would need additional information explaining why its observable survives the relevant interface. Neither the actual self-orbifold nor the linear identities (30) supply that information by themselves.

## Record

The established output is the product-level identification (13), the even-length conformal VOA isomorphism (19), and the explicit complex and \(p\)-local interface obstruction (22)–(28), together with the charged-channel identity (31). These statements apply uniformly to every eligible \(V\). They provide no new divisibility implication and do not invalidate the possible existence of a more selective arithmetic comparison. The scoped calculation ends here.
