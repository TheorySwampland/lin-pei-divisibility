# Order-six sigma construction

Status: proof complete and frozen after complete saved author readback and the research lead's sole independent whole-proof review both passed. This note resolves the concrete order-six test from [the odd-holonomy gate](odd-holonomy-sigma-gate.md). It does not assert a construction for arbitrary mixed-order groups.

## Result

Put \(N=24n\), \(B=V_{D_N^+}\), and \(R=L_{K(2)}\mathrm{TMF}_{(2)}\). Let \(s\) generate \(C_6\), let \(L(s)=e^{2\pi i/6}\), and give
\[
W=3L^5\oplus L^3\oplus\mathbf1^{N-4}
\tag{1}
\]
its determinant trivialization and the resulting \(SU(N)\)-induced Spin lift. Its faithful image in \(\operatorname{Semispin}(2N)\) is denoted \(H\). Suppose \(t\) is the coherent magnetic trivialization defining a supplied actual strongly rational holomorphic magnetic orbifold \(W_t\) of \(B\) by \(H\).

There is an explicitly constructed integral class
\[
\mathfrak x_t\in\pi_{-48n}R,
\qquad
\phi_2(\mathfrak x_t)=\Delta^{-2n}Z_{W_t}.
\tag{2}
\]
The construction retains all odd and mixed holonomies. It uses a coupled cubical Thom section, an actual class over \(L_{K(2)}\mathrm{TMF}_1(3)\), and an additive spectral transfer. It neither orients the odd-fixed block separately by sigma nor selects a lift using the desired coefficient divisibility.

The supplied-extension hypothesis is the same actual magnetic hypothesis used in the [finite-group projection formula](finite-group-elliptic-congruence.md#integral-trace-and-exact-covariance). Existence of an extension is not deduced from the construction below. The conclusion also supplies the two-primary coefficient divisor by the [frozen coefficient theorem](tmf-k2-character-obstruction.md#coefficient-image); the new assertion here is the integral spectral realization (2).

## Actual Spin representation

The order-six action and its faithfulness were checked in the gate. Briefly, the faithful weight-five vector character gives order six. The Spin homomorphism factors through the specified \(SU(N)\) representation, so its image has order six as well. Its last \(N-4\) complex planes are fixed, while the positive Clifford volume \(\omega\) acts there by \(-I\). Thus \(\omega\) is absent from this cyclic subgroup, and the full Spin inverse image is
\[
Q=C_6\times C_2^{\omega},
\qquad
K=Q_{(2)}=\langle s^3,\omega\rangle\cong C_2^2.
\tag{3}
\]
Write \(u\) for the character of the second factor. The actual complex vector representation of \(Q\) is
\[
U=u(3L^5+L^3+N-4).
\tag{4}
\]
The \(SU\)-induced lift of parity is precisely \(\omega\): its determinant square root is one, and the volume lift has square-root factor \(i^N=1\) for \(N=24n\). The product Spin representation induced by (4) therefore is the full preimage representation in (3), including its ineffective label.

For \(x=c_1(L)\), \(y=c_1(u)\), the integral calculation is
\[
\begin{aligned}
c_1(U)&=18x+Ny=0,\\
c_2(U)&=120x^2+18(N-1)xy+\binom N2y^2=0
\quad\text{in }H^4(BQ;\mathbb Z).
\end{aligned}
\tag{5}
\]
Here \(6x=2y=0\); the mixed term and \(y^2\) coefficient are even. For this actual Spin structure, \(\lambda(U_{\mathbb R})=-c_2(U)=0\).

Fix one integral polarization on \(D_N^+\). The [actual toral carry comparison](toral-lattice-carry-comparison.md) applies to every finite subgroup of the Spin torus. Its literal extension to quotient carries in \(D_N^+\), proved in [the four-lift comparison](semispin-four-lift-comparison.md#specified-toral-descent), identifies the actual anomaly and the toral quadratic gerbe on \(H\). Restriction from the quotient lattice to \(D_N\) transports \(t\) to a specified String lift \(\ell(t)\) on \(Q\). The whole group \(Q\) is toral, so this construction requires no mixed-order nonabelian comparison. In particular the comparison is fixed before any spectral coefficient is considered.

## Global cube

Let \(C\) be the universal elliptic curve over an elliptic base, let \(I=\mathcal I_C(0)\), and put \(\omega_C=I|_0\). The notation \(I(A)\) below means the fiber of \(I\) pulled back along a point-valued map \(A\); it is an invertible sheaf, even when the point is zero. Write \(s(A,B,C)\) for the canonical nowhere-vanishing cubical section of \(\Theta^3 I\). Its actual sigma Thom interpretation is [AHS, Lemma 5.1, Proposition 8.12, and Theorem 16.1](https://arxiv.org/pdf/math/0204053).

In the integral representation ring, put \(T_k=(1-L^k)(1-L)^2\). A direct expansion modulo \(L^6=1\) gives
\[
V:=3L^5+L^3-4=T_2+T_3+T_4-2T_5.
\tag{6}
\]
Since \((u-1)^3=4(u-1)\), the normalized representation has the integral cubic presentation
\[
V':=U-N=uV+6n(u-1)^3.
\tag{7}
\]
No factor of two is inverted. To express the first summand by universal triples, use
\(u(1-L^k)(1-L)^2=(1-uL^k)(1-L)^2-(1-u)(1-L)^2\).

Let \(Z\in C[6]\), \(Y\in C[2]\) be the universal character points for \(L,u\). Equations (6)–(7) give the section
\[
S(Z,Y)=
\frac{s(Y+2Z,Z,Z)s(Y+3Z,Z,Z)s(Y+4Z,Z,Z)}
{s(Y+5Z,Z,Z)^2s(Y,Z,Z)s(Y,Y,Y)^{6n}}
\tag{8}
\]
of the specified invertible sheaf
\[
\mathcal T=
I(Y+5Z)^3 I(Y+3Z) I(Y)^{N-4}\otimes\omega_C^{-N}
\quad\text{on }C[6]\times C[2].
\tag{9}
\]
The quotient in (8) divides invertible cubical sections; it never divides an Euler value. The representation identities induce the Thom-line identifications in (9). Thus (8) specifies a reference \(BU\langle6\rangle\) lift, and consequently a reference String lift for the specified SU-induced real bundle.

The remaining lift torsor is
\(H^3(BQ;\mathbb Z)\cong C_2\), and restriction to \(BK\) is an isomorphism. Let \(\delta\in\{0,1\}\) be the difference between the reference lift and the already specified \(\ell(t)\). By the [integral cubical and Weil comparison](unitary-spin-sigma-comparison.md#thom-line-and-differential-comparison), the required section is
\[
S_t(Z,Y)=e_2([3]Z,Y)^\delta S(Z,Y).
\tag{10}
\]
Here \(e_2:C[2]\times C[2]\to\mu_2\) is the algebraic Weil pairing. It is an integral unit. The sign of the lift-change convention is immaterial for this order-two correction. The bit \(\delta\) is determined by the given topological trivialization, rather than chosen from a desired trace.

Each of the \(N\) positive ideal factors in (9) has its canonical map to \(\mathcal O\). Applying their tensor product to (10) produces a regular section
\[
f_t\in\Gamma\bigl(C[6]\times C[2],\omega_C^{-N}\bigr).
\tag{11}
\]
This retains the full degree. The actual degree-zero Thom line of \(U-N\) is (9), equivalently the degree-\(2N\) Thom line of \(U\). Zero-section pullback for this actual positive bundle takes values in degree \(2N\), whose coefficient line is \(\omega_C^{-N}\).

Both the cube and the Weil correction are canonical algebraic constructions and commute with elliptic isomorphisms. The [toral sigma comparison](unitary-spin-sigma-comparison.md#thom-line-and-differential-comparison) matches these same actual Thom lines, universal triple maps, and Weil factors with the differential theta sections. Its object-and-arrow calculation is valid for finite abelian groups integrally. Applying it to (6)–(10) identifies the analytic realization of (11) with the fermion section in the trivialization \(\ell(t)\), at all order-six character points. This uses the algebraic cube on the entire elliptic curve; no formal logarithm is evaluated at nonzero odd torsion.

## Coupled class at odd torsion

Work now on the supersingular formal completion at two. Let \(E\) be the height-two Morava theory of \(C_0:y^2+y=x^3\), with \(E_0=W(\mathbb F_4)[[u_1]]\). All of \(C[2]\) lies in the formal group, and complex orientation gives the natural identifications
\[
E^0(BK)=E_0[[a,b]]/([2](a),[2](b)),\qquad
E^{\mathrm{odd}}(BK)=0,\qquad
E^{2N}(BK)=\Gamma(C[2]^2,\omega_C^{-N}).
\tag{12}
\]
Weierstrass preparation makes the degree-zero module finite free of rank sixteen. The last identification is coordinate-independent and compatible with elliptic automorphisms.

Let \(P\ne0\) be a chosen order-three point. Restrict (11) along \(Z=P+X\), with \(X,Y\in C[2]\). Since \(5Z=X-P\) and \(3Z=X\), its Thom line is
\[
I(X+Y-P)^3 I(X+Y) I(Y)^{N-4}\otimes\omega_C^{-N}.
\tag{13}
\]
The first ideal inclusion is an isomorphism: an order-two point cannot equal the nonzero order-three point \(P\), over the entire formal base. Thus it supplies the moving integral unit coupled to the remaining fixed Thom line. After all positive ideal inclusions, (12) gives an actual integral class
\[
e_{P,t}:=f_t(P+X,Y)\in E^{2N}(BK).
\tag{14}
\]
The Weil factor here is \(e_2(X,Y)^\delta\), since \([3]P=0\).

This construction preserves the obstruction exhibited in the gate: the odd-fixed real block is not Spin, and its determinant-corrected Spin bundle is not separately String. Neither premise is needed for (14). The total cube and all of its coefficient lines were kept before restricting to the odd component. Parity is essential: dropping \(u\) would make the added fixed trivial planes kill the Euler image. With parity, the ordinary generic torsion evaluation is nonzero whenever \(Y\ne0\) and \(X+Y\ne0\).

## Spectral descent

The [supersingular description of Behrens–Ormsby–Stapleton–Stojanoska, Section 3.5](https://www.ms.uky.edu/~njst237/papers/tmfcoop.pdf#page=23) gives the quotient \([\operatorname{Spf}E_0/G_{48}]\) and \(R\simeq E^{hG_{48}}\). Choose \(P=(0,0)\) on \(C_0\). It has order three. Its geometric automorphisms are \(x\mapsto\zeta_3x\), \(y\mapsto y\), a group \(C_3\). Frobenius fixes \(P\) and inverts \(\zeta_3\). Thus its full stabilizer and index are
\[
H_6=C_3\rtimes\operatorname{Gal}(\mathbb F_4/\mathbb F_2),
\qquad [G_{48}:H_6]=8.
\tag{15}
\]
The orbit is exactly the eight nonzero three-torsion points. Finite étale three-torsion lifts uniquely through the deformation. Consequently the pullback of the supersingular stack to the moduli of a marked nonzero three-torsion point is \([\operatorname{Spf}E_0/H_6]\). Descent of \(\mathcal O^{\mathrm{top}}\) gives
\[
R_1:=L_{K(2)}\mathrm{TMF}_1(3)\simeq E^{hH_6}.
\tag{16}
\]
This is a deduction from that quotient description and the finite étale level map, rather than a claim that (16) is displayed verbatim in the cited source.

Here spectral descent of (14) is exact. Put \(\mathscr X=F(BK_+,E)\), and \(M_j=\pi_j\mathscr X\). The geometric \(C_3\) fixes \(W(\mathbb F_4)\), and its positive group cohomology vanishes by averaging with \(1/3\). The remaining module \(M_j^{C_3}\) carries semilinear Galois action over the finite étale extension \(W(\mathbb F_4)/\mathbb Z_2\). Galois descent identifies it with the scalar extension of its invariant module. The integral normal basis \(\{\zeta_3,\zeta_3^2\}\) then makes its underlying Galois module induced. Hence
\[
H^s(H_6;M_j)=0\quad(s>0),
\qquad
\pi_j(\mathscr X^{hH_6})\cong M_j^{H_6}.
\tag{17}
\]
For completeness, convergence in (17) does not rely on a bounded-below periodic spectrum. Apply the homotopy-fixed-point spectral sequence first to \(\tau_{\le m}\mathscr X\). For fixed total degree, its diagonal is finite, and positive-filtration vanishing proves the asserted edge isomorphism. Then pass to \(\varprojlim_m\); homotopy fixed points commute with limits, the homotopy-group towers are eventually constant in every degree, and their \(\varprojlim^1\) vanishes. The finite groups and finite-free unramified extension make the same calculation valid for the complete modules.

The algebraic exactness of global sections on the \(\Gamma_1(3)\) chart is also stated in the proof of [Hill–Meier, Lemma 4.2](https://arxiv.org/html/1507.08115#S4.SS1). Here the explicit calculation proves what is needed for these cochains, including convergence.

Naturality of the cube, ideal maps, and Weil pairing makes (14) invariant under the stabilizer \(H_6\). Therefore (17) produces a unique homotopy class
\[
z_{P,t}\in R_1^{2N}(BK)
\quad\text{restricting to }e_{P,t}.
\tag{18}
\]
This is full spectral descent at the marked odd point. It does not infer a class in \(R\) from an arbitrary \(G_{48}\)-invariant Morava coefficient.

## Additive transfer and full trace

Use the integral height-two finite-group trace for \(K\), as in [the two-primary inner theorem](two-primary-inner-character.md#integral-character-and-arithmetic). It is natural in the coefficient spectrum. Define
\[
J_{P,t}=\tau_K z_{P,t}\in\pi_{-2N}R_1.
\tag{19}
\]
After character extension its value is \(\tfrac14\sum_{X,Y\in C[2]}f_t(P+X,Y)\), with sixteen summands. The fraction is the character formula of an integral trace, not division of a homotopy class by four.

There is an actual degree-preserving additive transfer
\[
\operatorname{Tr}_{H_6}^{G_{48}}:E^{hH_6}\longrightarrow E^{hG_{48}},
\tag{20}
\]
obtained from Shapiro, finite coinduction equals induction, and the induction counit. Restriction back to \(E\) is the sum over eight cosets. The same homotopy-fixed-point transfer construction is used for the index-four level subgroup in [Hill–Meier, Lemma 4.9](https://arxiv.org/html/1507.08115#S4.SS2). In (20) no division by eight occurs. Naturality of the finite-group trace identifies its eight coefficient terms with the traces at the eight nonzero points \(P'\in C[3]\).

At \(P=0\), (11) restricted to \(C[2]^2\) is the ordinary sigma Euler class of \(U|_K\) with \(\ell(t)|_K\). The integral String orientation therefore already supplies \(e_{0,t}\in R^{2N}(BK)\). Put \(J_{0,t}=\tau_K e_{0,t}\), and define
\[
\boxed{
\mathfrak x_t=\frac13\left(J_{0,t}
+\operatorname{Tr}_{H_6}^{G_{48}}J_{P,t}\right)
\in\pi_{-2N}R.
}
\tag{21}
\]
Multiplication by \(1/3\) is defined in this two-local spectrum. The zero odd component uses the actual String orientation, while the nonzero components use (18); no false invariant-to-\(R\) lift is used for either.

In a characteristic-zero torsion splitting algebra, the character of (21) is
\[
\phi_2(\mathfrak x_t)
=\frac1{12}\sum_{\substack{Z\in C[6]\\Y\in C[2]}}f_t(Z,Y).
\tag{22}
\]
Indeed \(C[6]=C[3]\oplus C[2]\); there are nine odd-point labels, each with sixteen \(K\)-character evaluations. Thus (22) has 144 raw terms and exactly the denominator \(|Q|=12\). Both sides are algebraic constructions on the same torsion schemes. Their characteristic-zero analytic realization therefore compares the full ordered pair sum with the physical traces, without a map from complex scalars to the Morava coefficient ring.

## Physical normalization

The scalar \(f_t(Z,Y)\), at the point corresponding to an ordered pair \((g,h)\in Q^2\), is the fermion Euler section with the precise String trivialization transported from \(t\). This follows from the cubical comparison after (11), rather than only from a transformation law. The logarithm transports and four theta identities in [the four-lift proof, equations (7)–(17)](semispin-four-lift-comparison.md#logarithm-transport) are identities at arbitrary logarithms. Their two-power hypothesis is used only for the subsequent direct HKR averaging. Applying those pointwise identities here gives
\[
\sum_{\epsilon,\eta\in\{0,1\}}
f_t(g\omega^\epsilon,h\omega^\eta)
=2\eta(\tau)^{-2N}T_t(\bar g,\bar h).
\tag{23}
\]
The symbol on the left means evaluation at the corresponding torsion character point; on the right \(\eta(\tau)\) is the Dedekind eta function. The entire group \(Q\) is abelian, so all four lift pairs commute, for every one of the 36 downstairs ordered pairs. Equations (22)–(23) and the actual magnetic projection formula yield
\[
\phi_2(\mathfrak x_t)
=\frac{\eta(\tau)^{-2N}}6\sum_{\bar g,\bar h\in H}T_t(\bar g,\bar h)
=\eta(\tau)^{-2N}Z_{W_t}
=\Delta^{-2n}Z_{W_t}.
\tag{24}
\]
This proves (2). All zero Euler values are retained throughout, and no separate rescaling of the four parity lifts is made.

## Boundary and review

The positive mechanism is specific: a global integral cubic presentation produces the coupled class, the stabilizer of an actual marked nonzero three-torsion point has exact semilinear descent, and additive spectral transfer handles the eight-point orbit. An odd-pair conjugacy class for a nonabelian magnetic group may instead be fixed by inversion through group conjugation, restoring an even geometric stabilizer. No general tame-descent assertion follows from this example.

Complete author readback and the research lead's sole independent whole-proof review both passed the entire saved proof and all twenty-four displays, including the actual SU-induced parity lift, integral cubic presentation, specified String correction, positive Euler maps and Hodge degree, exact semilinear descent and convergence, actual additive transfer, 144-term normalization, and toral physical comparison. The reviewer directly checked the supersingular quotient source and the scope of the derived marked-point model; no mathematical correction was required. Bounded supporting checks independently verified the representation-ring identities, actual parity lift, coupled Thom line and degree, stabilizer descent with convergence, and transfer normalization. They were not whole-proof reviews. The author read back the final metadata changes. The proof is frozen; no canonical result or repository index is changed by this note.
