# Derived vacuum relative class

Status: the vacuum-insertion cone has an explicit integral presentation of its first homology. Its first actual state-product class maps onto the kernel of the universal induced vacuum module, without a PBW or flatness assumption. The selected global chain gives a specified relative cycle, but that cycle consists entirely of old currents and explicit divided-translation null currents. The scalar augmentation of every genuine state-product relation is invisible to the prescribed torsion linking. The remaining symmetric product classes and their possible cyclic pairing are not computed; no new holomorphic relation or Lin–Pei vanishing follows. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was reread in full. Use the accepted [collision expansion](collision-expansion-map.md) and [selected vacuum forgetting](vacuum-forgetting-linking.md). The coefficient ring is

\[
S=R[Q,t,t^{-1},(t-1)^{-1}]/Q^{n+1},
\]

and the modules are

\[
M=Q_\nu=U/C,
\qquad A_I^\circ=R\mathbf1\oplus I_{>0},
\qquad I=A\cap\nu^{-1}U.
\tag{1}
\]

All modules and currents below are extended to \(S\). Let \(\mathfrak g_1\subseteq\mathfrak g_2\) be the compatible one-mark and two-mark current presentations with labels in \(I\), and write

\[
C=C_\bullet(\mathfrak g_1,M),\qquad
D=C_\bullet(\mathfrak g_2,M\otimes A_I^\circ),
\qquad i:C\longrightarrow D.
\tag{2}
\]

These are the specified current Chevalley complexes. They are not identified with the full derived chiral sewing object. Two choices of current presentation must remain distinguished: a labelled presentation retaining divided-translation null currents, and its compatible quotient by simultaneous actions on the individual marked modules. Quotienting the total tensor-product action alone would also erase scalar currents and is not used.

For positive-weight \(a\in I\), let \(D_a\) denote the actual Cauchy current and \(X_a\) its main-mark action. Its auxiliary action, denoted \(Y_a\), satisfies \(Y_a\mathbf1=a\). The established maps are

\[
P(u\otimes\mathbf1)=u,\qquad
P(u\otimes a)=-X_a u,
\]
\[
h(u\otimes\mathbf1)=0,\qquad
h(u\otimes a)=[D_a;u\otimes\mathbf1],
\]
\[
dh=1-iP,\qquad Pi=1,\qquad hi=0.
\tag{3}
\]

These are integral identities on degree zero, including torsion coefficients. No higher inverse is inserted into (3).

## An exact first relative presentation

Use the homological cone

\[
\mathcal R_j=D_j\oplus C_{j-1},\qquad
\partial(y,x)=(dy+ix,-dx).
\tag{4}
\]

The map \(s:D_0\to\mathcal R_1\), \(s(m)=(hm,Pm)\), satisfies \(\partial s=1\). Thus \(H_0(\mathcal R)=0\) by an actual split contraction. For any \(c\in D_1\), define

\[
\boxed{
\kappa(c)=(c-hdc,-Pdc)\in Z_1(\mathcal R).
}
\tag{5}
\]

Every cone cycle has this form. Indeed, if \(dc+ix=0\), then \(hdc=0\) and \(-Pdc=x\). The kernel of \(\kappa:D_1\to Z_1(\mathcal R)\) is exactly \(h(D_0)\). Cone boundaries give the further relations \(dD_2\) and \(iC_1\). Consequently,

\[
\boxed{
H_1(\mathcal R)
\cong
\frac{D_1}{h(D_0)+dD_2+iC_1}.
}
\tag{6}
\]

This presentation requires neither flatness of the current algebra nor projectivity of \(M\). The already proved injectivity of \(H_\bullet(i)\) also identifies (6) with \(\operatorname{coker}(H_1(C)\to H_1(D))\). Formula (6), rather than an assumed derived vacuum equivalence, is the first higher object to compute.

## The first actual product class

Take positive-weight \(a,b\in I\), and decompose the actual auxiliary product as

\[
Y_ba=c_0\mathbf1+c_+,
\qquad c_+\in I_{>0},\quad c_0\mathbf1\in I_0.
\tag{7}
\]

Here \(Y_ba\) includes \(b_{-1}a\) and the finite singular-product correction determined by the global Cauchy kernel. It is not replaced by the normally ordered term alone. Applying (5) to \([D_b;u\otimes a]\) gives the explicit relative cycle

\[
\boxed{
\begin{aligned}
\kappa_{b,a}(u)=\bigl(
&[D_b;u\otimes a]
-[D_a;X_bu\otimes\mathbf1]
-[D_{c_+};u\otimes\mathbf1],\\
&(X_aX_b+X_{c_+}-c_0)u
\bigr).
\end{aligned}
}
\tag{8}
\]

In particular, the second component is an old current boundary. This follows from the established \(H_0\) propagation theorem, and does not assert that its uncorrected vacuum linking is zero. Formula (8) records that old boundary together with its actual two-mark syzygy.

There is a direct module interpretation. Put

\[
N=U(\mathfrak g_2)\otimes_{U(\mathfrak g_1)}S,
\qquad v=1\otimes1,
\]
\[
p:N\longrightarrow A_I^\circ,
\qquad p(xv)=x\mathbf1,
\qquad K=\ker p.
\tag{9}
\]

The \(S\)-linear section \(\sigma(\mathbf1)=v\), \(\sigma(a)=D_av\) on positive weights makes \(p\) split as a map of coefficient modules. The actual state relations

\[
r(J,a)=J\sigma(a)-\sigma(Ja)
\tag{10}
\]

generate \(K\) as a \(U(\mathfrak g_2)\)-module: after imposing them, every current word on \(v\) reduces to the specified state section. For the first product,

\[
\boxed{
r_{b,a}=(D_bD_a-D_{c_+}-c_0)v\in K.
}
\tag{11}
\]

Let \(j:C\to E=C_\bullet(\mathfrak g_2,M\otimes N)\) be universal vacuum insertion. Since the coefficient sequence in (9) is split, tensoring with the torsion module \(M\) and the exterior current factors preserves its exactness. The resulting cone triangle is

\[
\boxed{
\operatorname{Cone}(j)\longrightarrow\mathcal R
\longrightarrow C_\bullet(\mathfrak g_2,M\otimes K)[1]
\longrightarrow\operatorname{Cone}(j)[1].
}
\tag{12}
\]

The ordinary Hopf tensor identity gives \(H_0(j)\) as an isomorphism, without a PBW claim in higher degree. Therefore (12) gives an unconditional surjection

\[
\boxed{
H_1(\mathcal R)\twoheadrightarrow
H_0(\mathfrak g_2,M\otimes K),
\qquad
[\kappa_{b,a}(u)]\longmapsto[u\otimes r_{b,a}].
}
\tag{13}
\]

For example, lift the first component of (8) to \(M\otimes N\), replacing \(a\) by \(D_av\) and \(\mathbf1\) by \(v\). Its boundary is \(u\otimes r_{b,a}-(X_aX_b+X_{c_+}-c_0)u\otimes v\), proving the displayed image directly. The kernel of (13) is the image of \(H_1\operatorname{Cone}(j)\). Erasing this Shapiro defect would require an additional integral comparison theorem. See the complementary [induced vacuum calculation](induced-vacuum-kernel.md) for the full presentation-level argument.

## Antisymmetry and the translation term

Set \(\eta=Y_ba-Y_ab\), and write \(\eta=\eta_0\mathbf1+\eta_+\). The Chevalley differential of \([D_b,D_a;u\otimes\mathbf1]\) gives, in (6),

\[
\boxed{
[\kappa_{b,a}(u)]-[\kappa_{a,b}(u)]
=[\kappa([R_{b,a}+D_{\eta_0\mathbf1};u\otimes\mathbf1])],
}
\tag{14}
\]

where \(R_{b,a}=[D_b,D_a]-D_\eta\) has zero auxiliary action on the vacuum. Zero vacuum action alone is not a proof of vanishing. The [Cauchy curvature calculation](cauchy-product-curvature.md) supplies its missing local and global relations.

In the auxiliary coordinate \(v\), write the principal part of the commutator as \(\sum_{r\ge0}p_rv^{-r-1}\). Creation gives \(\eta=\sum_rT^{(r)}p_r\), so the curvature principal part is

\[
\sum_{r\ge1}\left(
\frac{p_r}{v^{r+1}}-\frac{T^{(r)}p_r}{v}
\right).
\tag{15}
\]

Each summand has the integral identity

\[
\frac{c}{v^{r+1}}-\frac{T^{(r)}c}{v}
=\sum_{j=1}^r(-1)^j
\nabla^{[j]}\left(\frac{T^{(r-j)}c}{v}\right),
\qquad
\nabla^{[j]}=\sum_{i=0}^jT^{(i)}\partial_v^{[j-i]}.
\tag{16}
\]

There is an actual global lift. For homogeneous \(c\in I_\ell\), put \(H=Z(z/t,Q)-Z(z,Q)\) and

\[
\mathcal N_{j,c}
=\sum_{i=0}^j T^{(i)}c\,
\partial_z^{[j-i]}(z^{\ell+j-1}H)\,dz.
\tag{17}
\]

After the usual state-weight factor is removed, its scalar coefficients are integral linear combinations of \(z^e\partial_z^{[e]}H\); hence they are elliptic and regular on the original node charts. Its auxiliary principal part is \(\nabla^{[j]}(c/v)\). Its action at either marked module is zero, because it is the residue of the divided derivative \(\partial_z^{[j]}(z^{\ell+j-1}H Y(c,z))\). Thus subtracting the finite combination prescribed by (16) from \(R_{b,a}\) leaves an actual old current.

Consequently the curvature contribution in (14) vanishes in the simultaneous paired-operator model. In a labelled model it is represented by the explicit null currents (17); attaching their homotopies is the existing unary Hasse problem, not a new state-product cancellation. The remaining scalar current \(D_{\eta_0\mathbf1}\) has individual actions \((-\eta_0,+\eta_0)\), even though its total tensor action is zero. It is therefore retained in the paired model. The scalar \(\eta_0\) need not be zero for nonprimary inputs.

This locates the genuinely new binary information in the product-kernel quotient (13), beyond its antisymmetrization and scalar-current term. Formula (14) does not kill those symmetric product classes.

## The selected relative class reduces to unary translation

For the already constructed selected global chain,

\[
d\Gamma_n=Q^n i(\widetilde G_n+\mathcal N_n)
+Q^n\mathfrak K_n,
\qquad P^{(0)}\mathfrak K_n=\mathcal B_n(t),
\tag{18}
\]

formula (5) gives the specified cycle

\[
\boxed{
\kappa(\Gamma_n)=
\left(
\Gamma_n-Q^nh\mathfrak K_n,
-Q^n(\widetilde G_n+\mathcal N_n+\mathcal B_n(t))
\right).
}
\tag{19}
\]

The second component has vacuum coefficient zero: \(\operatorname{pr}_0\widetilde G_n=d_n\), \(\operatorname{pr}_0\mathcal B_n=-d_n\), and \(\mathcal N_n\) has positive weight. Thus (19) does not retain either scalar separately as a new relative linking value.

There is a stronger chain statement. Every term of \(\Gamma_n\) has auxiliary input \(\mathbf1\), and its auxiliary creation state has positive weight. The principal-part reduction (15)–(17) applies to each current \(J\):

\[
J-D_{J\mathbf1}
=J_{\rm old}+\mathcal N_J,
\tag{20}
\]

where \(J_{\rm old}\in\mathfrak g_1\) and \(\mathcal N_J\) is an explicit finite sum of (17). It follows that the first component of (19) is an old chain plus these unary null-current chains. In the paired-operator presentation, write that old chain as \(i\lambda\). The cycle equation then identifies (19) with

\[
(i\lambda,-d\lambda)=\partial(0,\lambda).
\tag{21}
\]

Hence the selected relative class is zero in that presentation. In the labelled presentation it reduces precisely to the explicit divided-translation null-current class. This computation does not claim that arbitrary higher relative homology vanishes. It proves that the particular selected globalization does not supply a new binary class in (13).

## The product scalar cannot change the prescribed linking

The enveloping-algebra augmentation induces \(\alpha:N\to S\). Its restriction to \(K\) is a \(\mathfrak g_2\)-invariant map to the trivial module and satisfies

\[
\boxed{\alpha(K)\subseteq I_0S.}
\tag{22}
\]

Indeed, every positive current word sends the auxiliary vacuum into \(I\). If an element of \(N\) acts as zero, its scalar term must therefore lie in \(I_0\). On the first actual product relation,

\[
\alpha(r_{b,a})=-c_0.
\tag{23}
\]

Now \(U_0=R\mathbf1\) and

\[
I_0=\{r\mathbf1:r\in R,\ \nu r\in R\}.
\tag{24}
\]

For the prescribed scalar linking \(\varepsilon(u)=B(u,\nu\mathbf1)\bmod R\), equations (22)–(24) imply, coefficientwise over \(S\),

\[
\boxed{
\varepsilon(u\,\alpha(k))=0
\qquad(u\in Q_\nu,\ k\in K).
}
\tag{25}
\]

Only the integral vacuum component \(u_0\) contributes, and its value is \(\nu u_0\alpha(k)\in S\). Thus the natural scalar augmentation of the new product kernel is identically invisible to the selected torsion linking. This applies also to the retained scalar in (14). It does not kill \(K\), prove that the uncorrected \(\varepsilon\) is invariant, or control state-dependent higher pairings on (13).

## Comparison with the existing cyclic construction

The [integral derived sewing note](integral-derived-sewing.md) already constructs a relative mixed complex for the actual mode-plus-finitary algebra, an integral negative-cyclic Chern cycle through degree four modulo twelve, and the unary Hasse bar. Its selected trace remains \(n d_n\). The classes (16)–(17) belong to the same unary divided-translation mechanism; renaming them as a binary curvature does not add a new arithmetic relation.

In contrast, (11) and (13) specify genuine actual state-product relations and their first relative quotient. They provide a concrete target for a higher construction. The current Chevalley cone has no specified cyclic rotation or Connes operator. Nor is the induced-module kernel \(K\) automatically the cyclic coefficient bimodule of native chiral sewing. The distinction was already essential in [higher Ward descent](higher-ward-descent.md).

To produce a new selected negative-cyclic correction, one must therefore construct a cyclic comparison on the actual product-kernel data, evaluate a state-dependent class beyond the scalar augmentation (25), and relate it to the native selected conformal class. A higher Shapiro comparison is additionally needed to replace the surjection (13) by an isomorphism. None of those steps follows from ordinary propagation, Jacobi antisymmetry, or the explicit reduction of \(\Gamma_n\). Holomorphicity has not yet entered a relation imposing the required vanishing.
