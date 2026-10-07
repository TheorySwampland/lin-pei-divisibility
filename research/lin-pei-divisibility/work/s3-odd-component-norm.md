# An odd-component norm for \(S_3\)

Status: frozen after complete saved-file author readback and the research lead's sole independent whole-proof review, both PASS. The construction resolves one nonabelian inversion stabilizer by an actual cochain norm and Real periodicity. It does not assert a universal nonabelian String orientation.

## Result

Put \(N=24n\), \(n\ge1\), \(B=V_{D_N^+}\), and \(R=L_{K(2)}\mathrm{TMF}_{(2)}\). Let \(E\) be the standard two-dimensional complex representation of \(S_3\), and let \(\varepsilon\) be its sign character. Give

\[
W=3E\oplus\varepsilon\oplus\mathbf1^{N-7}
\tag{1}
\]

its determinant trivialization and the associated \(SU(N)\)-induced Spin lift. Its faithful Semispin image is \(H\cong S_3\). Suppose \(t\) is a coherent magnetic trivialization defining a supplied actual strongly rational holomorphic magnetic orbifold \(W_t\) of \(B\) by \(H\).

There is an explicitly constructed integral class

\[
\boxed{\mathfrak x_t\in\pi_{-48n}R,
\qquad \phi_2(\mathfrak x_t)=\Delta^{-2n}Z_{W_t}.}
\tag{2}
\]

The new step is descent of the coupled nonzero odd component through its surviving geometric involution. A multiplicative norm first produces a representation-graded class; a specified periodicity unit then converts its degree without changing its underlying elliptic section. The zero odd component uses the ordinary Borel String orientation. Extension existence is retained as a hypothesis, rather than inferred from the representation calculation.

## Actual representation and String choice

The determinant of (1) is \(\varepsilon^4=1\). On a three-cycle subgroup, write \(x=c_1(L)\) for a generating character, so \(E|_{C_3}=L+L^{-1}\). On a transposition subgroup, write \(y=c_1(\varepsilon)\); the number of negative complex eigenlines in \(W\) is four. Thus

\[
c_2(W)|_{BC_3}=-3x^2=0,
\qquad
c_2(W)|_{BC_2}=\binom42y^2=0.
\tag{3}
\]

Restriction to a Sylow subgroup is injective on the corresponding primary part by restriction–corestriction. Since positive-degree integral cohomology of a finite group is annihilated by its order, (3) proves \(c_2(W)=0\). The real bundle with the specified SU-induced Spin structure is String, with \(\lambda=-c_2\).

This is the smallest nontrivial complex representation of this form with these properties. Every complex \(S_3\)-representation is \(kE+l\varepsilon+j\mathbf1\). Faithfulness requires \(k\ge1\); the SU and String conditions are \(3\mid k\) and \(4\mid k+l\), by the same two restrictions. The smallest nontrivial dimension is therefore \(2k+l=7\), attained by \(k=3,l=1\).

Let \(\omega\) be the positive Clifford volume. The fixed trivial planes exclude \(\omega\), whose vector image is \(-I\), from the lifted \(S_3\). Consequently its full Spin inverse image, vector representation, and relevant subgroups are

\[
Q=S_3\times C_2^\omega,
\qquad U=uW,
\qquad K=\langle(12),\omega\rangle\cong C_2^2,
\qquad A=\langle(123),\omega\rangle\cong C_3\times C_2.
\tag{4}
\]

Here \(u\) is the parity character. The SU lift of \(-I_N\) is precisely \(\omega\), since \(i^N=1\), as in the [order-six construction](order-six-sigma-construction.md#actual-spin-representation). Also \(c_1(U)=0\), and the tensor-by-a-line formula gives \(c_2(U)=c_2(W)+\binom N2c_1(u)^2=0\), because \(\binom N2\) is even. Thus this full representation has an integral String lift.

We select that lift using \(t\). The [two-primary comparison](two-primary-inner-character.md#quotient-descent) supplies its specified String lift on \(K\), including the central-kernel convention. The needed restriction of lift torsors is

\[
H^3(BQ;\mathbb Z)\cong C_2
\xrightarrow[\cong]{\mathrm{res}}H^3(BK;\mathbb Z)\cong C_2,
\qquad H^3(BA;\mathbb Z)=0.
\tag{5}
\]

For completeness, \(H^2(BS_3;\mathbb Z)=C_2\) and \(H^3(BS_3;\mathbb Z)=0\): at two use the normal odd subgroup \(C_3\), and at three use the vanishing of \(H^3(BC_3;\mathbb Z)\) and averaging over \(C_2\). The integral Künneth term in degree three for \(Q\) is \(\operatorname{Tor}(C_2,C_2)=C_2\); restriction of the sign character to a transposition makes its map to the same term for \(K\) an isomorphism. For \(A\), the corresponding Tor group is \(\operatorname{Tor}(C_3,C_2)=0\).

Starting with any integral String lift of \(U\), (5) therefore selects a unique lift class \(\ell(t)\) whose restriction agrees with the specified one on \(K\). Its restriction to \(A\) is the unique String lift for that fixed Spin bundle. These choices precede the spectral construction.

## Coupled half at a marked odd point

Put \(r=N/2=12n\). On \(A\), the representation decomposes into conjugate halves:

\[
U|_A=U_+\oplus U_-,
\qquad U_+=u(3L+r-3),
\qquad U_-=u(3L^{-1}+r-3).
\tag{6}
\]

Each half has determinant one. Its second Chern class vanishes on \(C_3\), where it is \(3x^2\), and on \(C_2^\omega\), where it is \(\binom r2c_1(u)^2\) with even coefficient. There is no mixed primary term. Thus both halves have integral SU-induced String structures. The required integral cubic presentation is particularly short:

\[
U_+-r=-u(1-L^2)(1-L)^2+3n(u-1)^3.
\tag{7}
\]

Indeed, \((1-L^2)(1-L)^2=3-3L\) when \(L^3=1\), and \((u-1)^3=4(u-1)\).

Use the notation of [the order-six global cube](order-six-sigma-construction.md#global-cube): \(I=\mathcal I_C(0)\), \(\omega_C=I|_0\), and \(s\) is the canonical cubical section of \(\Theta^3I\). With \(Z\in C[3]\), \(Y\in C[2]\), (7) gives the nowhere-vanishing Thom section

\[
S_+(Z,Y)=
\frac{s(Y,Z,Z)}{s(Y+2Z,Z,Z)s(Y,Y,Y)^{3n}}
\quad\text{of}\quad
I(Y+Z)^3I(Y)^{r-3}\otimes\omega_C^{-r}.
\tag{8}
\]

To verify the signs, rewrite \(u(1-L^2)(1-L)^2\) as \((1-uL^2)(1-L)^2-(1-u)(1-L)^2\); also \((u-1)^3=-(1-u)^3\). The quotient in (8) divides only invertible cubical sections. Applying the positive ideal inclusions to \(\mathcal O\) gives a regular Euler section \(f_+(Z,Y)\) of \(\omega_C^{-r}\). No Euler value is inverted. The frozen cubical sigma comparison identifies this section with the actual half-bundle sigma Euler section; uniqueness in (5) removes any String-lift ambiguity on \(A\).

Let \(\mathcal E\) be the height-two Morava theory of \(y^2+y=x^3\) over \(\mathbb F_4\). Choose \(P=(0,0)\), a nonzero three-torsion point, and put \(K_0=C_2^\omega\). Complex orientation identifies

\[
\mathcal E^N(BK_0)
=\Gamma(C[2],\omega_C^{-r}).
\tag{9}
\]

The section \(f_+(P,Y)\) therefore defines an integral \(\mathcal E\)-cochain class. Its moving ideal \(I(Y+P)\to\mathcal O\) is an isomorphism, since an order-two point cannot equal the nonzero order-three point \(-P\).

The marked-point stabilizer is the group \(H_6\) of [the order-six descent proof](order-six-sigma-construction.md#spectral-descent). It has geometric subgroup \(C_3\), with the remaining order-two action given by semilinear Galois descent. The same proof applies to \(F(BK_{0+},\mathcal E)\): average over \(C_3\), then use the integral normal basis of \(W(\mathbb F_4)/\mathbb Z_2\). Positive group cohomology vanishes, and the Postnikov-limit argument gives the edge isomorphism without a bounded-below assumption. Hence the natural cubical section supplies an actual class

\[
R_1=L_{K(2)}\mathrm{TMF}_1(3)\simeq\mathcal E^{hH_6},
\qquad h_P\in R_1^N(BK_0),
\qquad \mathrm{res}(h_P)=f_+(P,Y).
\tag{10}
\]

## The surviving involution and the cochain norm

An odd pair generating the three-cycle subgroup is identified with its inverse by transposition conjugation in \(S_3\). Consequently its coefficient marking is \(\{P,-P\}\), not an individually fixed point. The stabilizer is

\[
H_{12}=H_6\times\langle[-1]\rangle,
\qquad [G_{48}:H_{12}]=4,
\qquad
R_0=L_{K(2)}\mathrm{TMF}_0(3)
\simeq\mathcal E^{hH_{12}}\simeq R_1^{hC_2}.
\tag{11}
\]

The elliptic involution is central and defined over \(\mathbb F_2\); it is not in the stabilizer of \(P\). This proves the product description from the marked-point stabilizer already checked in the order-six note. It gives the four-point orbit of cyclic subgroups of order three. The residual \(C_2\)-action on \(R_1\) is the usual level involution, while its action on \(K_0\) is trivial: the actual transposition fixes central parity. Thus the surviving involution cannot be removed by the tame marked-point argument.

There is instead a genuine multiplicative construction. [Hill–Meier, §2.2 and Theorem 2.4](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/hill-meier2.pdf#page=8) give a functorial cofree genuine equivariant commutative ring spectrum from a commutative ring spectrum with group action. Apply this to \(R_1\), and to its cochains on \(BK_0\). The genuine norm, followed by the diagonal of \(BK_0\) and indexed multiplication, sends (10) to

\[
\mathcal N(h_P)\in
\pi_{-N\rho}^{C_2}F(BK_{0+},R_1),
\qquad \rho=1+\sigma.
\tag{12}
\]

More explicitly, norm the map \(BK_{0+}\to\Sigma^NR_1\), precompose with \(BK_{0+}\to BK_{0+}\wedge BK_{0+}\), and use the norm multiplication into \(R_1\). The norm of the sphere has degree \(N\rho\), rather than \(2N\). Restriction of this coherent equivariant class is \(h_P\cdot\tau h_P\), where \(\tau\) is the level involution.

The grading correction is an actual unit. In [Hill–Meier, Corollary 4.7 and Theorem 4.15](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/hill-meier2.pdf#page=30), \(u_{2\sigma}\) is the filtration-zero generator corresponding to \(1\in H^0(C_2;\mathrm{sgn}^{\otimes2})\). Their calculation supplies its invertible fourth power

\[
v=u_{2\sigma}^4\in\pi_{8-8\sigma}^{C_2}R_1,
\qquad \mathrm{res}(v)=1.
\tag{13}
\]

Theorem 6.12 and its proof also record the resulting \(8-8\sigma\) periodicity. These statements pass from the Borel-completed \(\mathrm{tmf}_1(3)\) to the indicated periodic, two-local and \(K(2)\)-local coefficients by the natural equivariant ring maps. The restriction is exactly one: in filtration zero it is the stated constant generator, and positive filtration restricts to zero. Choose this normalized unit once.

Multiplying (12) by its indicated inverse power now gives

\[
\boxed{z_{\{P,-P\}}=v^{-N/8}\mathcal N(h_P)
\in R_0^{2N}(BK_0).}
\qquad
-N\rho-\frac N8(8-8\sigma)=-2N.
\tag{14}
\]

Thus the norm's representation grading has been handled at the spectrum level. By (13), its underlying section is exactly

\[
\mathrm{res}(z_{\{P,-P\}})
=f_+(P,Y)f_+(-P,Y)=:f_{\{P,-P\}}(Y),
\tag{15}
\]

with coupled Thom line \(I(Y+P)^3I(Y-P)^3I(Y)^{N-6}\otimes\omega_C^{-N}\). Naturality of the cube identifies \(\tau h_P\) with the section at \(-P\); \([-1]\) fixes the two-torsion point scheme while acting on the coefficient and Hodge data. Sigma multiplicativity and (6) identify (15) with the Euler section of \(U|_A\) in its unique String lift. The construction proves an actual cochain lift with this prescribed image. It does not identify that lift with an independently chosen global nonabelian Thom trivialization; restriction-invisible classes need not be unique.

## Zero component and additive trace

The chosen integral lift \(\ell(t)\) gives the ordinary Borel sigma Euler class

\[
e_0=e_\sigma(U,\ell(t))\in R^{2N}(BQ).
\tag{16}
\]

Its height-two character has all commuting two-element pairs in \(Q\). The [tempered centralizer decomposition](tempered-elliptic-trace.md#centralizer-decomposition) identifies this as the zero odd component. For each nonzero odd conjugacy component, the common centralizer is \(A=C_3\times K_0\); its two-local Borel cochains equal those on \(BK_0\), and its transfer is \(\tfrac13\tau_{K_0}\). This factor follows either from the centralizer mass or from the order-three Borel transfer, which is multiplication by \(1/3\) at height two.

The four-point additive transfer from (11) is an actual degree-preserving map \(\operatorname{Tr}_{H_{12}}^{G_{48}}:R_0\to R\), constructed by Shapiro and finite induction–coinduction as in the order-six note. Define

\[
\boxed{
\mathfrak x_t=
\tau_Q^{\mathrm{Borel}}(e_0)
+\frac13\operatorname{Tr}_{H_{12}}^{G_{48}}
\bigl(\tau_{K_0}(z_{\{P,-P\}})\bigr)
\in\pi_{-2N}R.
}
\tag{17}
\]

Only the odd unit three is inverted. In particular no division by the inversion stabilizer or by the four-point orbit is performed.

Here is the full normalization. There are ten commuting two-element pairs in \(S_3\): the identity pair and the other three pairs inside each of its three transposition subgroups. Parity gives forty upstairs pairs, each with Borel weight \(1/|Q|=1/12\). The eight nonzero odd pairs in \(C_3^2\) form four inversion classes. At each such class, \(\tfrac13\tau_{K_0}\) has four parity evaluations, each with weight \(1/6\). These account for the remaining thirty-two raw upstairs pairs, with their two conjugates in each class. Thus, writing \(f_t(g,h)\) for the normalized sigma section supplied by (16) or (15),

\[
\phi_2(\mathfrak x_t)
=\frac1{12}\sum_{\substack{g,h\in Q\\gh=hg}}f_t(g,h),
\qquad 72=40+32.
\tag{18}
\]

The weights agree with the all-pair tempered trace. The construction of (17) is already integral before any characteristic-zero character evaluation.

## Actual sector comparison

Every commuting pair in \(S_3\) is contained in a transposition subgroup or the three-cycle subgroup. Its four lifts in the split group \(Q\) commute. On \(K\) and its conjugates, the choice (5) matches the specified physical lift by the frozen two-primary comparison. On \(A\), the [actual toral carry comparison](toral-lattice-carry-comparison.md) and [specified toral descent](semispin-four-lift-comparison.md#specified-toral-descent) transport the restriction of \(t\) to a String lift. It equals \(\ell(t)|_A\), because (5) makes that torsor trivial. Equation (15) therefore uses that same physical normalization.

The pointwise four-lift identities are valid at arbitrary toral logarithms, as explicitly reused in [the order-six physical comparison](order-six-sigma-construction.md#physical-normalization). They apply locally to all the pairs just listed, without asserting a global mixed-order nonabelian gerbe comparison. Hence

\[
\sum_{\epsilon,\eta\in\{0,1\}}
f_t(g\omega^\epsilon,h\omega^\eta)
=2\eta(\tau)^{-2N}T_t(\bar g,\bar h).
\tag{19}
\]

Substitute this into (18). The actual magnetic projection formula gives

\[
\phi_2(\mathfrak x_t)
=\frac{\eta(\tau)^{-2N}}6
\sum_{\substack{\bar g,\bar h\in H\\\bar g\bar h=\bar h\bar g}}
T_t(\bar g,\bar h)
=\eta(\tau)^{-2N}Z_{W_t}
=\Delta^{-2n}Z_{W_t}.
\tag{20}
\]

This proves (2) for the supplied actual extension and specified coherent trivialization. It uses both the zero and nonzero odd components, with their full degree and all zero Euler values retained.

## Boundary and review

The positive mechanism is a conjugate-half cube, exact marked-point descent, a genuine representation-graded cochain norm, and a normalized Real periodicity unit. Inversion invariance of an \(\mathcal E\)-coefficient alone would not prove (14). Nor does (14) assert a universal String orientation or a canonical nonabelian Thom class. The local restriction argument suffices for the specified pair characters in this particular group. No new existence theorem for magnetic extensions is claimed.

The complete saved-file author readback passed. The research lead's sole independent whole-proof review passed all twenty displays, including direct checks of Hill–Meier Theorems 2.4, 4.15 and 6.12, the normalized periodicity unit, the String-lift restriction, the conjugate-half cube, and the full physical trace normalization. No substantive correction was needed; the final metadata and a corrected internal section link were read back. Bounded supporting checks covered the representation ring and the norm grading; they were not whole-proof reviews. This note is frozen. No canonical result or repository index is changed by this note. All descendant work has stopped for the requested batch close.
