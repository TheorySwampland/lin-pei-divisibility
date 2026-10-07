# Toral Spin sigma comparison

Status: proof complete and frozen. Complete author readback and the research lead's sole independent whole-proof review both passed. The local theorem uses a toral complex description and its actual determinant-Spin lift. Its character-level application needs no global invariant complex structure.

## Result

Let \(A\) be a finite two-subgroup contained in a maximal torus of \(\operatorname{Spin}(2N)\), with \(N=24n\), and let \(\rho\) be its vector representation with a specified String lift \(\ell\). Choose the toral complex structure compatible with the given real orientation. It gives a rank-\(N\) unitary representation \(W\), together with its prescribed lift through the actual inverse image of \(U(N)\) in Spin. Equivalently the datum includes a Hermitian line \(L\) and a specified isomorphism \(\det W\cong L^2\). Define the rank-zero virtual complex representation
\[
V=W-N-L+L^{-1}.
\tag{1}
\]
It has a specified determinant trivialization. There is a natural oriented stable real equivalence, with its Spin transport retained,
\[
\phi:rV\simeq\rho-\mathbb R^{2N}.
\tag{2}
\]
It carries the Spin structure induced by the special-unitary virtual bundle \(V\) to the prescribed Spin structure on \(\rho\).

Given a String lift \(\ell\) of \(\rho\), the induced complex lift of \(V\) is a specified \(BU\langle6\rangle\) lift with coefficient \(-1\) on the \(H^3\) lifting torsor. Under (2), the actual complex sigma Thom class equals the actual real String Thom class. This assertion is integral at two.

The actual HKR Euler character equals the single fermion theta section in the differential-transgression trivialization belonging to the same \(\ell\). The comparison is through invertible Thom lines and remains defined at every zero. It uses no square-root selection, no complexification of \(\rho\), and no division by a vanishing Euler factor. Since every commuting pair in Spin lies in one maximal torus, this gives the character-level comparison for an arbitrary finite-group Spin representation with its specified String lift, as explained below.

## Universal Spin transport

Write
\[
G=\widetilde U(N)
=\{(g,u)\in U(N)\times U(1):u^2=\det g\}.
\tag{3}
\]
This is the connected pullback of the Spin cover. [Freed, Lecture 9, (9.22)–(9.28)](https://people.math.harvard.edu/~dafr/M392C-2012/Notes/lecture9.pdf#page=4) describes this cover and Spin structures on complex bundles. The determinant model follows because the generator of \(\pi_1U(N)\) maps nontrivially to \(\pi_1SO(2N)\) and has determinant winding one.

Use the universal representations \(W,L\) on \(BG\). The determinant of (1) is
\[
\det V=\det W\otimes L^{-2}\cong1.
\tag{4}
\]
For an actual special-unitary presentation, write
\(V=(W\oplus L^{-1}\oplus L^{-1})-(\mathbb C^N\oplus L\oplus L^{-1})\).
Both summands have their indicated determinant trivializations. Thus (1) specifies a stable \(SU\) bundle, not merely a vanishing first Chern class.

The metric identifies \(rL^{-1}\) with \(rL\) by conjugation. This real isometry reverses orientation. Stabilize it by one trivial real line and use
\[
j_L\oplus(-1_{\mathbb R}):
rL^{-1}\oplus\mathbb R\longrightarrow rL\oplus\mathbb R.
\tag{5}
\]
Its determinant is positive. The identity on \(rW\), together with (5), gives the oriented stable equivalence (2). The space of metric choices is contractible, and the construction commutes with pullback.

Transport the \(SU\)-induced Spin lift along this equivalence. Since \(G\) is connected, \(BG\) is simply connected and \(H^1(BG;\mathbb Z/2)=0\). Spin lifts of one oriented stable bundle form an \(H^1(-;\mathbb Z/2)\)-torsor; the categorical double-cover action and torsor are described in Freed, Remark 9.33 and Exercise 9.34. Consequently the transported lift and the original determinant-Spin lift agree on \(BG\). Their restrictions agree on every finite subgroup. Keeping the oriented equivalence (5) is essential to this conclusion.

## Integral String transport

Put \(l=c_1(L)\), so \(c_1(W)=2l\). Expanding the integral total Chern class gives
\[
c(V)=c(W)\frac{1-l}{1+l},\qquad
c_1(V)=0,\qquad
c_2(V)=c_2(W)-2l^2=-\lambda(\rho).
\tag{6}
\]
The last equality also follows from the Spin equivalence (2) and \(\lambda(rV)=-c_2(V)\). Formula (6) is integral; it does not define \(\lambda\) by dividing a torsion class by two.

The projection \(G\to U(1)\), \((g,u)\mapsto u\), has kernel \(SU(N)\) and a section \(u\mapsto(\operatorname{diag}(u^2,1,\ldots,1),u)\). The fibration \(BSU(N)\to BG\to BU(1)\) gives
\[
H^1(BG;\mathbb Z/2)=0,
\qquad H^3(BG;\mathbb Z)=0.
\tag{7}
\]
Thus the universal homotopy between the two degree-four classes in (6) has no independent \(H^3\) ambiguity. Use that homotopy and (2) to transport the specified String lift \(\ell\). The resulting \(c_2(V)\)-nullhomotopy, denoted \(\ell_V\), has
\[
\ell\longmapsto\ell_V,
\qquad
\ell+u\longmapsto\ell_V-u,
\quad u\in H^3(BH;\mathbb Z).
\tag{8}
\]
Here \(H\) may be any finite subgroup of \(G\) on which \(\ell\) is specified. This fixes an absolute transported lift, rather than only the rule for its variation.

The same statement holds for flat differential refinements. The metric conjugation in (5) intertwines the real unitary connections; the reflected real line has its trivial connection. The universal characteristic classes agree with their connections, and \(H^3(BG;\mathbb R/\mathbb Z)=0\) removes a universal flat degree-four difference. For finite \(H\), positive-degree real cohomology vanishes, so the transported topological lift has the unique flat refinement up to the equivalence used in torus transgression.

## Actual sigma orientation at two

[Ando–Hopkins–Rezk, Theorem 12.3](https://rezk.web.illinois.edu/koandtmf.pdf#page=38) asserts that \(\pi_0E_\infty(MString,\mathrm{tmf})\) is nonempty and states:

> The \(E_\infty\) orientations with characteristic series \(\{G_k\}_{k\ge4}\) refine the sigma orientation of [AHS04].

This is an integral theorem about \(\mathrm{tmf}\). Theorem 12.1 imposes its conditions at every prime, Proposition 15.3 constructs the corresponding orientation of each \(p\)-completion, and the proof of Theorem 12.3 assembles them integrally. In particular it does not invert two or six.

Choose such a String orientation and map it to \(R=L_{K(2)}\mathrm{TMF}_{(2)}\), and then to a height-two Morava \(E\)-theory associated with a supersingular elliptic curve in characteristic two. The refinement and the actual String equivalence (2), (8) identify
\[
\phi^*u_\sigma(\rho-\mathbb R^{2N},\ell)
=u_\sigma(V,\ell_V)
\tag{9}
\]
in the cohomology of the corresponding Thom spectrum. This is an equality of actual Thom classes before character evaluation. The real trivial suspension in (2) retains its specified orientation.

## Integral complex presentation

The complex cubical comparison extends to two without any division by two in the representation ring. Let \(A\) be a finite abelian group, \(I\subset R(A)\) its augmentation ideal, and \(A^*\) its character group. The determinant identifies \(I/I^2\cong A^*\), and multiplication gives a surjection
\[
\operatorname{Sym}^2(A^*)\longrightarrow I^2/I^3.
\tag{10}
\]
On \(I^2\), \(-c_2\) is additive, since every element has \(c_1=0\). It vanishes on \(I^3\), as is checked on the universal triple product of line differences. For two characters,
\[
-c_2((\chi-1)(\psi-1))=c_1(\chi)c_1(\psi).
\tag{11}
\]
Hence the composite of (10) with \(-c_2\) is the polynomial map into \(H^4(BA;\mathbb Z)\).

This polynomial map is injective at every prime. Write \(A^*=\bigoplus_i C_{m_i}\). Its diagonal generator has order \(m_i\) and is detected on the \(i\)-th cyclic coordinate. Its \((i,j)\) generator has order \(\gcd(m_i,m_j)\) and is detected in the \(H^2\otimes H^2\) summand on those two coordinates. Coordinate restrictions first isolate the diagonal terms and then the cross terms. Any additional degree-four Künneth torsion on three or more factors is outside this polynomial subgroup and does not produce a relation among these terms.

Thus (10) is an isomorphism, and \(-c_2\) embeds \(I^2/I^3\). In particular, integrally,
\[
\{X\in R(A):\operatorname{rk}X=0,\ c_1(X)=0,\ c_2(X)=0\}=I^3.
\tag{12}
\]
The ideal \(I^3\) is additively generated by universal triple differences. Representation coefficients introduce no new kind of arrow, because
\[
\chi\prod_{i=1}^3(1-\chi_i)
=(1-\chi\chi_1)(1-\chi_2)(1-\chi_3)
-(1-\chi)(1-\chi_2)(1-\chi_3).
\tag{13}
\]
Consequently a decomposition into triple differences supplies a specified \(BU\langle6\rangle\) lift of \(V\), and any difference from \(\ell_V\) is retained as its \(H^3(BA;\mathbb Z)\) correction.

## Thom line and differential comparison

Let \(C\) be the elliptic curve, \(\mathcal I=I_C(0)\), and \(\omega=\mathcal I_0\). At an HKR character \(\alpha:\mathbb Z_2^2\to A\), write \(\xi_\chi\) for the associated torsion point. If \(X=\sum n_\chi\chi\), its actual Thom line is
\[
\mathcal T_X|_\alpha
\cong\bigotimes_\chi\mathcal I_{\xi_\chi}^{\,n_\chi}.
\tag{14}
\]
[AHS04, Propositions 8.12 and 8.14](https://arxiv.org/pdf/math/0204053#page=24) identify this actual line and its direct-sum and pullback maps. Lemma 5.1 identifies a universal triple difference with \(\Theta^3\mathcal I\); Theorem 16.1 and Definition 16.3 identify its sigma Thom section with the canonical cubical section. These statements apply to the elliptic Morava theory at two.

For the positive differential-transgression line use the integral class \(-\widehat c_2(X)\) on determinant-trivial virtual bundles. A formula written as one half of a sum of differential squares is not needed. The object, biextension, and cube constructions in [the frozen toral comparison](toral-sigma-differential-comparison.md#object-comparison) then apply unchanged: its universal equal-determinant group \(K_r\) has an integral quadratic form on its cocharacter lattice, and all theta characteristic signs cancel by the determinant equality. [Rezk, Theorem 3.7 and equation (3.13)](https://arxiv.org/html/1608.03548v2#S3.SS3) identify the full factor of automorphy. Both axis rigidifications and the invariant differential fix the Poincaré comparison; its cube is the AHS cube. Stabilization and matched character cancellations are literal line identifications before an augmentation presentation is used.

Equations (10)–(13) supply the presentation step at two. The remaining lifting automorphisms are handled by [Ando–French, Lemma 8.6, Theorem 9.1, and Section 10](https://arxiv.org/pdf/math/0308068#page=16): the actual Thom-class change is the Weil-pairing commutator. Their character-theory setup in Section 5 allows every residue characteristic \(p>0\), including two. The differential flat-gerbe holonomy gives the same factor in the dual Thom-ideal convention. Thus the comparison retains the specified lift \(\ell_V\), including its absolute reference and all presentation relations.

The complex completion theorem gives \(K^{-1}(BA)=0\), so passing from stable representation identifications to bundle classes adds no stabilizer of this lifting torsor. This is independent of the prime.

There is no lost phase from a loop of lift homotopies. Such a loop lies in \(H^2(BA;\mathbb Z)\); its spectral image has target \(E^{-1}(BA)=0\), by the even cyclic calculation and finite-free Künneth theorem. Its double differential transgression pairs a torsion class with the fundamental class of a torus and is zero.

These are algebraic line constructions. Form the Poincaré, cube, and Weil data over a full-level elliptic base after inverting the finite level, compare their analytic realization by the rigidified theta factors, and pull the same data to the Drinfeld level ring with two inverted. Density of complex points verifies their algebraic presentation identities, just as in the frozen proof. This uses two base changes of the same algebraic data, rather than a map from complex numbers to a two-adic field. The spectral class (9) exists before that inversion; no formal logarithm is evaluated at nonzero torsion.

## Real cancellation and zero section

Write \(W=\sum_{i=1}^N\chi_i\) on a finite abelian subgroup. The complex line of (1) is
\[
\mathcal T_V|_\alpha
=\left(\bigotimes_{i=1}^N\mathcal I_{\xi_{\chi_i}}\right)
\otimes\omega^{-N}
\otimes\mathcal I_{-\xi_L}\otimes\mathcal I_{\xi_L}^{-1}.
\tag{15}
\]
Transport this line and its actual Thom section along (2), rather than replacing (1) by a bare equality in real \(K\)-theory.

The inversion map of the elliptic curve identifies \(\mathcal I_{-z}\) with \(\mathcal I_z\). Relative to the invariant-differential normalization, its derivative is \(-1\). In an odd sigma frame this is precisely
\[
f_\sigma(-z)=-f_\sigma(z),\qquad
f_\sigma(z)=i\,\frac{\theta_1(z,\tau)}{\eta(\tau)^3},
\tag{16}
\]
with the corresponding derivative normalization at the identity. The reflected stabilizing real line in (5) has degree \(-1\) on its Thom suspension. These two factors multiply to \(+1\). Therefore the transport of (15) is exactly
\[
\left(\bigotimes_{i=1}^N\mathcal I_{\xi_{\chi_i}}\right)\otimes\omega^{-N},
\tag{17}
\]
with the single product of the derivative-normalized fermion factors (16) and the differential trivialization induced by the original \(\ell\). The expression is a section in that specified line; expressing it as a scalar also applies that trivialization and its holonomy factors.

This cancellation remains valid at \(\xi_L=0\). Inversion acts by \(-1\) on \(\mathcal I_0=\omega\), and reflection still has degree \(-1\). No ratio of two numerical zero values occurs. To take the actual Euler class, apply the ideal inclusions \(\mathcal I_{\xi_{\chi_i}}\to\mathcal O\) to (17), retaining the real suspension frame. A zero weight makes its inclusion zero and gives the correct zero Euler term. Negative cube coefficients invert only nowhere-zero Thom sections of invertible lines. This proves the claimed comparison even at vanishing Euler values.

## Central check

The central scalar \(-1\in\operatorname{Spin}(2N)\) tests the retained framing. On its order-two subgroup, let \(\ell_{\mathbb R}\) be the real sign line. Then \(W=\mathbb C^N\), \(L=\ell_{\mathbb R}\otimes\mathbb C=L^{-1}\), and \(V=0\) by complex cancellation. Relative to that complex cancellation, (5) is
\[
\operatorname{diag}(+1_{\ell_{\mathbb R}},-1_{\ell_{\mathbb R}},-1_{\mathbb R})
\quad\text{on }\ell_{\mathbb R}\oplus\ell_{\mathbb R}\oplus\mathbb R.
\tag{18}
\]
Its negative eigenspace is \(\ell_{\mathbb R}\oplus\mathbb R\). A local Spin lift is the Clifford product of a unit vector in the sign line and the fixed unit vector in the trivial line. Changing the sign-line unit vector changes this lift by \(-1\). Hence its Spin-lifting double cover is exactly the nontrivial sign cover. Transport through (18) recovers the original central Spin lift over the fixed trivial vector representation. Discarding (5) would lose this datum.

For the positive volume \(\omega\), use vector-Cartan logarithm \(u=(1/2)^N\). The determinant-root character is
\(e^{\pi i\sum_i u_i}=e^{12\pi in}=1\).
Thus on \(\langle\omega\rangle\), \(W=N\chi\), with \(\chi\) the complex sign line, \(L=1\), and
\[
V=N(\chi-1),\qquad
c_2(V)=\binom N2c_1(\chi)^2=0.
\tag{19}
\]
The coefficient is even. The induced special-unitary lift is the specified positive-volume lift, and the line cancellation above takes place at \(\xi_L=0\) with the two minus signs still present. This covers both central tests without a square ambiguity.

## Character-level application

Let \(H\) be any finite group, let \(\rho:H\to\operatorname{Spin}(2N)\) be a specified Spin representation, and let \(\ell\) be its String lift. A height-two character is given by a commuting pair of two-elements \(g,h\). Their Spin images lie in one maximal torus; this is the commuting-pair theorem stated in [Borel–Friedman–Morgan, Section 1.2](https://arxiv.org/pdf/math/9907007#page=6). Apply the local construction to the restriction of \(\rho\) on \(\langle g,h\rangle\), retaining the restriction of \(\ell\). Faithfulness is unnecessary.

These local descriptions do not choose unrelated reference String structures. Each comparison starts with the same actual real Thom class, pulls it through its oriented Spin equivalence (2), and transports exactly the restricted nullhomotopy by (8). Pullback of the AHR orientation, its Thom map, the algebraic cubical maps, and differential transgression all commute with these operations. Consequently different toral descriptions compute the same intrinsic Thom section and its zero-section image. No independent \(H^3\) correction is inserted when changing descriptions.

More concretely, maximal tori containing the pair are maximal tori of the identity component of its centralizer, and are conjugate there. Their conjugations transport the real Spin bundle and the specified lift. Within one maximal torus, the type-\(D_N\) Weyl group permutes the rotation planes and reverses an even number of their orientations. Permutations and paired reversals preserve the real suspension orientation; the odd factors in (16) acquire the same compensating signs. The line-level Thom transport already includes those signs, including on fixed planes. Thus the formula is natural under the required conjugations and does not require a global polarization of \(\rho\).

This establishes the spectral-to-differential comparison on every height-two character of the actual \(H\)-equivariant sigma Euler class. It does not establish a nonabelian VOA anomaly comparison or the four-lift GSO sum for a Semispin quotient. Those remain separate inputs.

## Review

Complete author readback and the research lead's sole independent whole-proof review both passed the entire saved proof and all nineteen numbered displays, including the oriented stable equivalence, preservation of the prescribed Spin lift, coefficient-minus-one String transport, integral AHR theorem, all-prime representation presentation, actual Thom-line comparison, cancellation through zero, both central tests, and the character-level application without a global polarization. The reviewer also read the complete frozen toral differential comparison and checked the cited AHR, AHS, and Ando–French statements directly. No mathematical correction was required. A source helper checked the stable Spin transport and its central-scalar framing test; that supporting work was not a second whole-proof review. The author read back the final metadata and review changes. This note is frozen. The four-lift comparison and global quotient-descent compatibility remain separate; no index or canonical result is changed here.
