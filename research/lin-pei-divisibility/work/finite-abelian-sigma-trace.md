# Finite abelian sigma trace

Status: proof complete and frozen after complete saved author readback and the research lead's sole independent whole-proof review both passed. This note extends [the order-six construction](order-six-sigma-construction.md) to every finite abelian toral Spin representation with its specified String lift.

## Result

Let \(Q\) be a finite abelian group, let \(\rho:Q\to\operatorname{Spin}(2N)\) have image in one maximal torus, and let \(\ell\) be a specified integral String lift. Put \(R=L_{K(2)}\mathrm{TMF}_{(2)}\). There is an integral class
\[
\mathfrak x_{Q,\rho,\ell}\in\pi_{-2N}R,
\qquad
\phi_2(\mathfrak x_{Q,\rho,\ell})
=\frac1{|Q|}\sum_{g,h\in Q}\mathscr E_\ell(g,h).
\tag{1}
\]
Here \(\mathscr E_\ell\) is the full algebraic sigma Euler section, analytically the fermion theta section in the differential trivialization specified by \(\ell\). At two-power pairs it is the ordinary sigma HKR character. At the remaining pairs its integral realization is constructed below, rather than asserted to belong to the ordinary Borel character map for \(BQ\).

In particular this applies to every determinant-trivial unitary representation with specified \(c_2\)-nullhomotopy, via its induced Spin and String data. It also applies to toral Spin representations without such a unitary determinant trivialization; the determinant-root line and its actual real Thom transport are retained.

For \(N=24n\), let \(H\) be a finite subgroup of the Semispin torus and \(Q\) its full Spin inverse image. For a supplied actual strongly rational holomorphic magnetic orbifold \(W_t\) of \(V_{D_N^+}\), the actual toral quotient comparison transports \(t\) to \(\ell(t)\), and (1) gives
\[
\phi_2(\mathfrak x_{Q,\rho,\ell(t)})
=\Delta^{-2n}Z_{W_t}.
\tag{2}
\]
This is an abelian toral assertion. No claim about a nonabelian odd-pair conjugacy quotient is used.

## Integral cube and specified lift

First consider a rank-\(N\) special-unitary representation \(W\). If \(c_2(W)=0\), then \(W-N\) belongs to the integral third augmentation ideal \(I^3R(Q)\). The relevant all-prime result is proved in [the integral complex presentation](unitary-spin-sigma-comparison.md#integral-complex-presentation):
\[
\{V\in R(Q):\operatorname{rk}V=0,\ c_1(V)=0,\ c_2(V)=0\}
=I^3R(Q).
\tag{3}
\]
Indeed multiplication surjects from \(\operatorname{Sym}^2(Q^*)\) onto \(I^2/I^3\), and its composite with \(-c_2\) is the injective polynomial degree-four class. Cyclic and two-coordinate restrictions detect its diagonal and mixed terms integrally. No localization at two is needed.

Write \(C\) for an elliptic curve, \(I=\mathcal I_C(0)\), and \(\omega_C=0^*I\). Define the finite flat character scheme
\[
\mathcal A_Q(C)=\operatorname{Hom}(Q^*,C).
\tag{4}
\]
For \(Q^*=\bigoplus_iC_{m_i}\), this is \(\prod_iC[m_i]\). Choose an expression of \(W-N\) as an integral sum of universal triple differences. The canonical cube of \(I\) supplies a nowhere-vanishing section of the actual Thom line
\(\bigotimes_{i=1}^N I(\chi_i)\otimes\omega_C^{-N}\)
on all of (4), where \(\chi_i\) are the weights. Negative coefficients invert cubical trivializations of invertible sheaves, not Euler values. This is the actual Thom functor and sigma cube of [AHS, Lemma 5.1, Propositions 8.12–8.14, and Theorem 16.1](https://arxiv.org/pdf/math/0204053). The presentation also specifies a reference \(BU\langle6\rangle\) lift.

Write \(\delta=\ell_{\mathrm{given}}-\ell_{\mathrm{cube}}\) in the \(BU\langle6\rangle\) lift torsor \(H^3(BQ;\mathbb Z)\). The full correction is algebraic and integral, including its odd part. More explicitly, for the above cyclic decomposition, put \(d_{ij}=\gcd(m_i,m_j)\), and write \(Z_i\in C[m_i]\) for the universal points. The Weil correction is a product
\[
\kappa_\delta(Z)=
\prod_{i<j}
e_{d_{ij}}\left([m_i/d_{ij}]Z_i,[m_j/d_{ij}]Z_j\right)^{b_{ij}},
\qquad b_{ij}\in\mathbb Z/d_{ij}.
\tag{5}
\]
The coefficients represent the specified lifting difference \(\delta\) in the fixed Thom-ideal convention of [the cubical and differential comparison](unitary-spin-sigma-comparison.md#thom-line-and-differential-comparison). That convention identifies lift changes with the Weil-pairing commutator. Formula (5) is a morphism to \(\mathbb G_m\) on the entire finite flat scheme, even when its torsion order is divisible by two. It introduces no division and no arbitrary choice of a torsion-point scalar. Thus the given lift, rather than only a reference presentation, is retained.

Applying all positive ideal maps \(I(\chi_i)\to\mathcal O\) produces a regular section of \(\omega_C^{-N}\). The trivial representation is handled through its Thom line \(\omega_C^N\); its zero Euler value is never a denominator. This proves the global algebraic construction in the special-unitary case.

## General toral Spin transport

For the given toral Spin representation, choose the toral complex structure compatible with the real orientation. It gives a rank-\(N\) complex representation \(W\), a character line \(L\), and the specified determinant-Spin isomorphism \(\det W\cong L^2\). The frozen [universal Spin and String transport](unitary-spin-sigma-comparison.md#universal-spin-transport) constructs
\[
V=W-N-L+L^{-1},
\qquad
c_1(V)=0,\quad c_2(V)=-\lambda(\rho)=0,
\qquad
rV\simeq\rho-\mathbb R^{2N}
\tag{6}
\]
as an oriented stable Spin equivalence. It uses metric conjugation \(rL^{-1}\to rL\) together with reflection of a stabilizing real line. The universal \(H^1\) and \(H^3\) vanish, so it transports the specified Spin lift and the absolute String lift. In particular
\[
\ell\longmapsto\ell_V,
\qquad
\ell+u\longmapsto\ell_V-u.
\tag{7}
\]
The sign in (7) is retained when choosing the coefficients in (5). Unlike the order-six example, the lifting difference need not have order two.

By (3), choose a cubic presentation of \(V\), then correct its reference lift to \(\ell_V\) by (5). This gives a section of
\[
\mathcal T_V=
\left(\bigotimes_{i=1}^N I(\chi_i)\right)\otimes\omega_C^{-N}
\otimes I(-L)\otimes I(L)^{-1}
\quad\text{on }\mathcal A_Q(C).
\tag{8}
\]

The final ratio has a global algebraic cancellation map, whose normalization is essential. Inversion preserves the divisor zero and gives the canonical ideal linearization
\(\iota:[-1]^*I\to I\), compatible with the maps to \(\mathcal O_C\). Its action on the origin fiber \(\omega_C\) is \(-1\). The reflected real suspension in (6) contributes another \(-1\), so the actual transport uses
\[
j=-\iota:[-1]^*I\longrightarrow I,
\qquad j|_0=+1.
\tag{9}
\]
This is an integral isomorphism, natural under elliptic isomorphisms. Pull it back along the character point of \(L\) and apply it to (8). It is precisely the globally defined inversion and reflected-suspension map used in [the frozen real cancellation](unitary-spin-sigma-comparison.md#real-cancellation-and-zero-section). Its formal restriction is the actual Thom transport of (6). In the analytic odd sigma frame, inversion and reflection contribute the two minus signs of that proof. Consequently the same map identifies the full differential theta section at every torsion point, rather than only its formal expansion.

One must not replace (9) by bare representation cancellation when \(L=L^{-1}\). On the two-torsion scheme its restriction is a unit which, in characteristic zero, has value \(+1\) at zero and \(-1\) at each nonzero two-torsion point: away from the origin the ideal inclusion canonically identifies \(\iota\) with the identity. This retains the original Spin-root information. At the origin, including nonreduced torsion, (9) is still an isomorphism of lines; no quotient of numerical zero values appears.

After (9), apply the \(N\) positive ideal maps. We have now constructed
\[
f_\ell\in\Gamma(\mathcal A_Q(C),\omega_C^{-N}).
\tag{10}
\]
It is natural under elliptic isomorphisms. Its restriction to the formal character scheme is the actual sigma Euler class by the integral String orientation and the actual Thom identity. Its analytic realization is \(\mathscr E_\ell\) in (1), by the same Poincaré, cube, Weil, and oriented real-transport comparisons. Presentation relations are those already checked in the frozen comparison; no new square-root choice is made.

## Complete odd tuple

Split \(Q=K\times O\), where \(K\) is its two-primary subgroup and \(O\) its odd-order subgroup. There is a canonical product
\[
\mathcal A_Q(C)=\mathcal A_K(C)\times\mathcal A_O(C).
\tag{11}
\]
The odd factor is finite étale. Over a splitting field its points are all labeled homomorphisms \(O^*\to C\), of cardinality \(|O|^2\). This includes dependent and noninjective tuples and groups \(O\) of rank greater than two. There is no quotient by a change of generators and no weight from the kernel of a tuple.

Lift changes also split without a mixed term:
\[
H^3(BQ;\mathbb Z)
\cong H^3(BK;\mathbb Z)\oplus H^3(BO;\mathbb Z).
\tag{12}
\]
For finite abelian groups this follows from the alternating-bicharacter description and \(K\otimes O=0\). The odd summand can be nonzero. Formula (5) retains both factors, so at an odd tuple \(p\) the correction has the form \(\kappa_K(X)\kappa_O(p)\). Dropping the second factor would change the specified String lift.

## Finite residue field and stabilizer

Let \(C_0:y^2+y=x^3\) be the supersingular curve over \(\mathbb F_2\). Choose an even integer \(r\) such that \(k=\mathbb F_{2^r}\) contains all points of \(C_0[m]\), where \(m=\exp O\). Let \(E_k\) be its functorial unramified height-two Lubin–Tate spectrum, and put
\[
G_r=G_{24}\rtimes\operatorname{Gal}(k/\mathbb F_2),
\qquad
1\longrightarrow\operatorname{Gal}(k/\mathbb F_4)
\longrightarrow G_r\longrightarrow G_{48}\longrightarrow1.
\tag{13}
\]
Here Frobenius conjugation on the geometric automorphism group \(G_{24}\) factors through \(\operatorname{Gal}(\mathbb F_4/\mathbb F_2)\). The second extension in (13) need not split. [Baker–Richter, Section 2](https://arxiv.org/html/0710.5097#S2) constructs the unramified spectral Galois extension for every finite residue extension, including even degree. Descending first by \(\operatorname{Gal}(k/\mathbb F_4)\), and then using the [supersingular quotient description](https://www.ms.uky.edu/~njst237/papers/tmfcoop.pdf#page=23), gives
\[
E_k^{hG_r}
\simeq\left(E_k^{h\operatorname{Gal}(k/\mathbb F_4)}\right)^{hG_{48}}
\simeq E^{hG_{48}}\simeq R.
\tag{14}
\]

Let \(\mathcal P=\mathcal A_O(C_0)(k)\). Its points lift uniquely to the universal deformation because the odd torsion is finite étale. For each \(p\ne0\), let \(H_p\) be its full stabilizer in \(G_r\), and write
\[
1\longrightarrow D_p:=H_p\cap G_{24}
\longrightarrow H_p\longrightarrow J_p\longrightarrow1,
\qquad J_p\leq\operatorname{Gal}(k/\mathbb F_2).
\tag{15}
\]
The binary tetrahedral group \(G_{24}=Q_8\rtimes C_3\) has a unique involution, elliptic inversion \([-1]\). If it fixed the nonzero odd tuple \(p\), then \(2p=0\), hence \(p=0\), a contradiction. By Cauchy's theorem, \(D_p\) therefore has odd order, necessarily one or three. The extension (15) is not assumed split.

## Actual class on each odd component

All two-power torsion of the supersingular deformation lies in its formal group. Complex orientation and finite-free Künneth give
\[
E_k^{2N}(BK)=\Gamma(\mathcal A_K(C),\omega_C^{-N}),
\qquad E_k^{\mathrm{odd}}(BK)=0,
\qquad \operatorname{rank}_{(E_k)_0}E_k^0(BK)=|K|^2.
\tag{16}
\]
Restricting (10) to the lifted tuple \(p\) gives \(f_{\ell,p}\in E_k^{2N}(BK)\). All possible Euler zeros remain regular. The construction of (10) makes this class invariant under the entire semilinear stabilizer \(H_p\), with its Hodge action included.

Set \(\mathscr X=F(BK_+,E_k)\), and \(M_j=\pi_j\mathscr X\). Averaging over the odd group \(D_p\) kills its positive cohomology. Its invariants are modules over \(W(k)\), because geometric automorphisms fix that coefficient ring. The quotient \(J_p\) acts well-defined semilinearly on \(M_j^{D_p}\). Effective descent over the finite étale extension \(W(k)/W(k^{J_p})\), followed by an integral normal basis, makes this an induced additive Galois module. The Lyndon–Hochschild–Serre spectral sequence for (15) therefore gives
\[
H^{s>0}(H_p;M_j)=0,
\qquad
\pi_j(\mathscr X^{hH_p})\cong M_j^{H_p}.
\tag{17}
\]
No averaging by \(|J_p|\) is used. To justify convergence for this periodic spectrum, first apply the homotopy-fixed-point spectral sequence to \(\tau_{\le a}\mathscr X\); each fixed total-degree diagonal is finite. It collapses by the same vanishing. Then pass to the inverse limit in \(a\). The homotopy-group towers are eventually constant in every degree, and their \(\varprojlim^1\) vanishes. This is the convergent argument used in the order-six proof.

Put \(R_p=E_k^{hH_p}\). Equation (17), and commutation of the two function-spectrum limits, give a unique class
\[
z_p\in R_p^{2N}(BK)
\quad\text{restricting to }f_{\ell,p}.
\tag{18}
\]
Thus this is actual cochain descent. It does not promote an arbitrary invariant coefficient to a class in \(R\).

## Orbit transfer and normalization

Choose one representative of each full \(G_r\)-orbit in \(\mathcal P\setminus\{0\}\). For each representative, apply the integral height-two finite-group trace \(\tau_K\) to (18). Its character is \(1/|K|\) times the sum over all \(|K|^2\) two-primary character points. Then apply the actual additive homotopy-fixed-point transfer
\(\operatorname{Tr}_{H_p}^{G_r}:R_p\to R\), obtained by finite coinduction equals induction and its counit, as in the [order-six transfer](order-six-sigma-construction.md#additive-transfer-and-full-trace). After restriction to \(E_k\), it is exactly the sum over \(G_r/H_p\). Naturality of the trace, cube, and Hodge line identifies these terms with the values at the distinct tuples in \(G_rp\).

For the zero tuple use the ordinary sigma Euler class of \((\rho|_K,\ell|_K)\) in \(R^{2N}(BK)\), and denote its integral trace by \(B_0\). Define
\[
\boxed{
\mathfrak x_{Q,\rho,\ell}
=\frac1{|O|}\left(
B_0+\sum_{[p]\in(\mathcal P\setminus\{0\})/G_r}
\operatorname{Tr}_{H_p}^{G_r}\tau_K(z_p)
\right)\in\pi_{-2N}R.
}
\tag{19}
\]
Only the odd integer \(|O|\) is divided out. There is no division by an orbit size, by a stabilizer order, or by a residue-field degree. When \(O=1\), (19) reduces to the ordinary finite-two-group sigma trace.

Over a common characteristic-zero torsion splitting algebra, restriction of (19) gives
\[
\phi_2(\mathfrak x_{Q,\rho,\ell})
=\frac1{|O||K|}
\sum_{p\in\mathcal P}\sum_{X\in\mathcal A_K}f_\ell(X,p)
=\frac1{|Q|}\sum_{g,h\in Q}\mathscr E_\ell(g,h).
\tag{20}
\]
The full set has \(|O|^2|K|^2=|Q|^2\) points, including every dependent tuple. This proves (1). Enlarging the finite residue field pulls back the stabilizers and preserves their coset sets, so it introduces no multiplicity into (20). Both torsion evaluation and analytic realization are base changes of (10); no homomorphism from complex scalars to the Morava coefficient field is asserted.

For (2), the full preimage \(Q\) of a finite Semispin-torus subgroup is abelian and has order \(2|H|\). The all-finite toral carry comparison and the literal quotient-lattice descent provide the specified \(\ell(t)\). The four-lift identity holds pointwise at arbitrary logarithms, so every downstairs pair contributes twice its bosonic trace times \(\eta^{-2N}\). The average in (20) is consequently \(\eta^{-2N}|H|^{-1}\sum_{g,h\in H}T_t(g,h)=\Delta^{-2n}Z_{W_t}\), by the actual magnetic projection formula. This retains all odd holonomies and all four parity lifts.

## Boundary and review

The stabilizer argument concerns a fully labeled odd tuple. In a nonabelian magnetic problem, inversion can fix the conjugacy class of an odd pair through a group conjugation, even when it fixes no labeled nonzero tuple. Such a quotient can restore an even geometric stabilizer. The proof supplies no automatic descent or global operator comparison for that situation.

Complete author readback and the research lead's sole independent whole-proof review both passed the entire saved proof and all twenty displays, including the integral augmentation presentation, full specified lift correction and its real-transport sign, normalized global inversion map at nonreduced torsion, Hodge degree, finite residue extension, nonsplit semilinear stabilizers, actual cochain descent with convergence, complete odd-tuple orbit sum, and the physical toral corollary. The reviewer directly checked Baker–Richter's finite unramified spectral Galois extensions, including even degree; no mathematical correction was required. Bounded supporting checks independently passed the global inversion map, full Weil correction, finite-field descent, nonsplit stabilizers, and orbit normalization; they were not whole-proof reviews. The author read back the final metadata changes. The proof is frozen; no canonical result or repository index is changed here.
