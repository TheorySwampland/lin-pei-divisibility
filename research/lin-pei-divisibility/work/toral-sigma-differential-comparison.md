# Toral sigma and differential comparison

Status: proof complete; author readback and the sole independent whole-proof review passed. The proof is frozen. Earlier local checks of the presentation, biextension normalization, and lift-space ambiguity are supporting checks only.

This note compares the actual sigma Thom class at three-primary HKR points with differential transgression of the corresponding quadratic characteristic class. It keeps the chosen nullhomotopy. It does not identify an actual nonabelian VOA anomaly trivialization with a String trivialization.

## Statement

Let \(A\) be a finite abelian \(3\)-group. Work on a full-level-two elliptic chart of a height-two Morava \(E\)-theory at \(3\), with invariant differential, and let \(D_r\) be its complete local Drinfeld level ring. Fix a character evaluation \(\alpha:\mathbb Z_3^2\to A\), factoring through level \(3^r\). Write \(\xi_\chi\) for the torsion point associated to \(\chi\in A^*\).

For a rank-zero virtual complex representation \(W\) with trivial determinant, put
\[
Q(W)=-c_2(W)=\operatorname{ch}_2(W)
=\frac12\sum_\chi n_\chi c_1(\chi)^2,
\qquad W=\sum_\chi n_\chi\chi.
\tag{1}
\]
The half is harmless at \(3\). The actual Thom **ideal** line is identified with the algebraic divisor line
\[
\mathcal T_W\big|_\alpha
\cong\bigotimes_\chi I(0)_{\xi_\chi}^{\otimes n_\chi}.
\tag{2}
\]
Its dual is the positive \(Q(W)\) transgression line. The comparison below respects pullback in \(A\), representation isomorphisms, direct sum, and the maps between lines induced by specified \(BU\langle6\rangle\) lifts of differences of representations.

In particular, if \(c_2(W)=0\) and \(\ell_W\) is a specified lift, the HKR value of the actual sigma/Witten-signature Thom ratio equals its algebraic theta expression in the differential-transgression trivialization determined by that same lift. This asserts equality of the specified trivializations, not only equality of their variation under changing the lift.

For a real Spin representation \(\rho\) with String lift \(\ell\), apply the complex statement to \(W=\rho_{\mathbb C}-\dim_{\mathbb R}\rho\). The induced complex lift is \(-2\ell\), since
\[
c_2(\rho_{\mathbb C})=-2\lambda(\rho).
\tag{3}
\]
The normalized square root gives the real statement. Thus this comparison applies to the sigma and Witten-signature ingredients of [the three-primary GSO class](three-primary-gso-class.md). Additive level-two transfer preserves it.

## Actual Thom functor

[AHS04, Proposition 8.12](https://arxiv.org/pdf/math/0204053#page=24) identifies the Thom line with the ideal of the representation divisor. Proposition 8.14 states both the direct-sum tensor identity and pullback naturality of that identification. These are identities for the actual cohomological Thom line, rather than identifications inferred from a rational genus. Restriction to the Drinfeld character gives (2).

For the universal virtual bundle \(T_k=\prod_{i=1}^k(1-L_i)\) on \((\mathbb CP^\infty)^k\), [AHS04, Lemma 5.1](https://arxiv.org/pdf/math/0204053#page=18) specializes this to
\[
\mathcal T_{T_k}\cong\Theta^k I(0),\qquad
\Theta^2I(0)_{x,y}=
\frac{I(0)_0 I(0)_{x+y}}{I(0)_x I(0)_y}.
\tag{4}
\]
The bundle \(T_3\) has a canonical \(BU\langle6\rangle\) lift. Theorem 16.1 and Definition 16.3 identify its actual sigma Thom class with the canonical cubical section of \(\Theta^3I(0)\). In particular, both the line and the map supplied by this lift algebraize over the elliptic curve. No formal logarithm is evaluated at a nonzero torsion point.

We use a Picard groupoid whose objects are rank-zero determinant-trivial virtual representations and whose arrows are homotopy classes of \(BU\langle6\rangle\) lifts of their differences. If the second Chern classes agree, the arrow set is an \(H^3(BA;\mathbb Z)\)-torsor. Direct sum composes arrows. Stable representation isomorphisms induce the usual Thom identifications. The completion theorem gives \(K^{-1}(BA)=0\), so passage from specified stable bundle maps to their bundle classes introduces no additional stabilizer of the lift torsor.

The actual Thom construction and the multiplicative sigma orientation give a functor on this groupoid. We compare that functor with a differential functor before using a presentation of the groupoid.

## Differential functor

For a flat character line, let \(\widehat c_1(\chi)\) denote its differential first Chern class, with holonomy \(\chi\). The differential refinement of (1) is
\[
\widehat Q(W)=\frac12\sum_\chi n_\chi\,
\widehat c_1(\chi)\smile\widehat c_1(\chi).
\tag{5}
\]
The differential cup product, applied to the actual multiset of character lines, makes this construction additive and invariant under representation isomorphisms. Equivalently it is the differential refinement of \(-c_2\) on determinant-trivial virtual bundles. Transgression over an oriented torus gives a line with connection; a specified differential nullhomotopy gives its trivialization. Dualizing gives the convention appropriate to the Thom ideal line.

These are genuine differential-character constructions. For their line-level functoriality, see [Freed, Theorem 2.19](https://arxiv.org/pdf/hep-th/9206021#page=19) and the parallel transport construction in Proposition 3.17. His simply connected structure-group hypothesis is met as follows. Present \(W=V_+-V_-\) with equal ranks \(r\) and equal determinants, and replace \(V_\pm\) by \(V_\pm\oplus\det(V_\pm)^{-1}\), which are \(SU(r+1)\)-representations. Their common added line cancels, so their difference and differential quadratic class are unchanged. The relation between differential characteristic trivializations and String classes is also described in [Becker, Corollary 5.4, Proposition 5.9, and Section 5.4](https://arxiv.org/pdf/1404.0716v3#page=46). Only torus transgression and its trivializations are used here, not a claimed fully extended field theory.

On \(BA\), positive-degree real cohomology vanishes. Hence the Bockstein identifies flat differential classes and trivialization torsors with the corresponding integral torsion classes. A specified topological lift therefore has a unique flat differential refinement up to the equivalence relevant here. Changing the lift by \(d\in H^3(BA;\mathbb Z)\) changes its torus trivialization by the commutator of the corresponding class in \(H^2(A;U(1))\), with the inverse convention on the positive dual line. This retains the constant phases which a calculation using only curvature would omit.

For universal tori, the curvature polynomial and characteristic class fix the differential characteristic class: \(H^3(BT^k;\mathbb R/\mathbb Z)=0\). In particular the universal triple product has its specified reference differential trivialization, since its quadratic polynomial vanishes and \(H^3(BT^3;\mathbb Z)=0\).

## Object comparison

We first construct the comparison on objects, independently of any presentation by double products. Write \(W=V_+-V_-\), with both summands of dimension \(r\). Since the determinant character of \(W\) is trivial, the representation factors through
\[
K_r=\{(g_+,g_-)\in U(r)\times U(r):\det g_+=\det g_-\}.
\]
The determinant trivialization used here is the one supplied by the equality of the determinant characters. Since \(A\) is abelian, choose weight decompositions of \(V_+\) and \(V_-\). The cocharacter lattice of the resulting maximal torus is
\[
\Lambda_r=\{(a_+,a_-)\in\mathbb Z^r\oplus\mathbb Z^r:
\textstyle\sum_i a_{+,i}=\sum_i a_{-,i}\},\qquad
Q_r(a)=\frac12\left(\sum_i a_{+,i}^2-\sum_i a_{-,i}^2\right).
\]
This quadratic form is integral: reduction modulo two identifies the difference of the sums of squares with the difference of the sums. On this torus, (2) is the formal completion of the explicitly specified algebraic line
\[
\mathcal I_W=\bigotimes_i I(0)_{z_{+,i}}\otimes
\bigotimes_i I(0)_{z_{-,i}}^{-1}.
\]
The derivative-normalized theta realization of its dual has the factor of automorphy
\[
\exp\!\left[-\pi i\tau
\left(\lVert m_+\rVert^2-\lVert m_-\rVert^2\right)
-2\pi i\left(m_+\cdot z_+-m_-\cdot z_-\right)\right].
\]
Here \((m_+,m_-)\) and the integer translation vector both lie in \(\Lambda_r\). All theta characteristic signs cancel by the determinant condition. This is exactly the full Rezk factor for \(Q_r\). At the origin, the powers of \(I(0)_0\) cancel because the virtual rank is zero. The invariant differential fixes the derivative normalization. Identifying these explicit factors and this rigidification gives an isomorphism \(\eta_W\) between the dual actual divisor line and the positive differential-transgression line, including their Chern connections.

This construction is monoidal before using the augmentation-ideal presentation. Block direct sum tensors the displayed factors and metrics. Permuting weight coordinates preserves them. Changes of basis inside an isotypic summand belong to a connected unitary group and induce the same Thom and differential identifications. Adding the same representation \(S\) to \(V_+\) and \(V_-\) cancels identical factors with their identical rigidifications and connections. Pullback along a torus homomorphism is literal substitution of its integer weight matrix in both factors. Thus \(\eta_W\) is compatible with these pullbacks, stabilization, and the actual stable representation identifications.

In particular, suppose a finite-character relation presents the zero virtual \(A\)-representation. Its positive and negative character multisets are equal. After matching those characters, the map \(A\to T_{K_r}\) factors through the diagonal subtorus \(z_{+,i}=z_{-,i}\). On that subtorus both displayed line constructions cancel, and \(\eta_0\) is the identity. This verifies all relations between object presentations at once, including torsion relations such as \((1-\chi^m)(1-\psi)=0\). It does not assert that a separately chosen String arrow around such a relation is trivial: that arrow can still be an \(H^3(BA;\mathbb Z)\) automorphism, and is checked below.

## Double product and cube

For \(T_2=(1-L_1)(1-L_2)\), one has \(c_2(T_2)=-xy\), so its positive transgression form is \(Q=xy\). [Rezk, Theorem 3.7 and equation (3.13)](https://arxiv.org/html/1608.03548v2#S3.SS3) calculate the full factor of automorphy, not merely its Chern class. For the positive line it is
\[
\exp\!\left[-2\pi i
\left(m_1z_2+m_2z_1+m_1m_2\tau\right)\right]
\tag{6}
\]
under \((z_1,z_2)\mapsto(z_1+m_1\tau+n_1,z_2+m_2\tau+n_2)\). The integers \(n_i\) contribute no additional factor in this ordered holomorphic gauge.

The dual of \(\Theta^2I(0)\) has exactly (6). The restriction of the object comparison \(\eta\) is rigidified along **both** coordinate axes, and its multiplication in each variable is the normalized Poincaré biextension law. This fixes the comparison as a biextension isomorphism. The connection is fixed by the invariant-curvature Chern metric and these rigidifications. Thus neither a flat line nor a constant rescaling is left undetermined.

For a single theta line the metric in its holomorphic frame is \(\exp(-2\pi(\operatorname{Im}z)^2/\operatorname{Im}\tau)\); polarization gives the cross metric for (6). Its third finite difference is zero. Consequently the rigid cubical section is parallel for the induced connection. Under the double-product isomorphism, the universal triple-product map on the differential side is precisely this biextension-additivity map. On the spectral side it is the same canonical cube by AHS. The raw theta-coordinate expression of this map can be a nonconstant meromorphic function; it is not being identified with the number \(1\) in an unrelated Thom frame.

This is the required reference comparison on universal triples. It takes place on the actual divisor lines with their axis rigidifications, before any restriction to finite torsion.

## Representation presentation

Let \(I\) be the augmentation ideal in \(R(A)\). The rank-zero determinant-trivial representations form \(I^2\), since \(I/I^2\cong A^*\). We need the stronger kernel statement
\[
\{W:\operatorname{rk}W=0,\ c_1(W)=0,\ c_2(W)=0\}=I^3.
\tag{7}
\]
Here equality is integral for an odd-primary finite abelian group.

To prove it, write \(A^*=\bigoplus_i C_{m_i}\), choose generators \(\chi_i\), and put \(x_i=\chi_i-1\). Modulo cubic terms, and with \(2\) inverted, set
\[
y_i=x_i-\frac{x_i^2}{2}.
\tag{8}
\]
The relation \((1+x_i)^{m_i}=1\), together with its product by each \(x_j\), becomes \(m_i y_i=0\). Conversely \(x_i=y_i+y_i^2/2\) recovers the original relations. Thus the positive-degree part of the quotient is \(A^*\oplus\operatorname{Sym}^2(A^*)\); its coordinates are \(c_1\) and \(\operatorname{ch}_2=\frac12c_1^2-c_2\). The polynomial summand \(\operatorname{Sym}^2(A^*)\) injects into \(H^4(BA;\mathbb Z)\), as follows directly from the cyclic Künneth calculation. This proves (7) after inverting \(2\).

It also proves (7) integrally. Indeed \(I/I^2\) is a finite \(3\)-group, and \(I^2/I^3\) is a quotient of \(\operatorname{Sym}^2(I/I^2)\), hence is another finite \(3\)-group. Therefore \(I/I^3\) has no \(2\)-primary torsion, and localization at \(2\) is injective on it.

As an additive group, \(I^2\) is generated by double products of character differences, and \(I^3\) by triple products. Coefficients from the representation ring do not require extra generators: for example
\[
L\prod_{i=1}^3(1-L_i)
=(1-LL_1)(1-L_2)(1-L_3)
-(1-L)(1-L_2)(1-L_3).
\tag{9}
\]
The corresponding identity for Thom classes is included in AHS Lemma 5.1.

It follows that every arrow of the Picard groupoid is a sum of the canonical universal triple-product arrows followed by an element of \(H^3(BA;\mathbb Z)\). The double-product objects have already been matched as rigidified biextensions, and the triple-product arrows have already been matched by the cube. For the remaining automorphisms, [Ando–French, Theorem 9.1](https://arxiv.org/pdf/math/0308068#page=16) identifies the actual sigma character with the Weil-pairing phase. The differential functor gives the same phase by flat gerbe holonomy. The dual convention is fixed by (1), rather than chosen independently for each subgroup.

Presentation relations cause no further scalar. The object comparison \(\eta\) is already monoidal and respects actual stable representation identities, by the universal \(K_r\) construction; it was not defined by choosing a double-product presentation. Its compatibility with a canonical triple arrow was checked on the universal torus and therefore holds after pullback. Decompose any other arrow into such triples and an \(H^3\) automorphism. Multiplicativity and the Weil calculation then prove its compatibility with \(\eta\). If a different triple decomposition is used, the resulting loop is a specified \(H^3(BA;\mathbb Z)\) automorphism, and its two images agree by that same calculation. Thus neither object-presentation relations nor lift-arrow relations are being assumed away.

There is also no omitted ambiguity from a loop in the space of lifts. Such a loop lies in \(H^2(BA;\mathbb Z)\). On the spectral side, the cyclic calculation and finite-free Künneth theorem give \(E^{\mathrm{odd}}(BA)=0\), so
\[
\pi_1\operatorname{Map}(BA,GL_1E)=E^{-1}(BA)=0.
\tag{10}
\]
On the differential side its double transgression evaluates the pullback of this torsion class on the fundamental class of the torus. That evaluation is zero because \(H^2(T^2;\mathbb Z)\) is torsion-free. Thus taking homotopy classes of lift arrows loses no line-level phase.

## Algebraic base change

There is no comparison homomorphism from complex numbers to a three-adic coefficient ring in this proof.

First form an algebraic line functor from the Poincaré line, its canonical cube, and the Weil pairing. These data are defined on the universal elliptic curve; use a full level \(2m\), where \(m=3^r\), and invert \(2m\). Fixing a Weil-pairing component amounts to adjoining the corresponding primitive \(m\)-th root of unity. The character points \(\xi_\chi\) are then algebraic sections. The double and triple constructions above are algebraic maps of the associated line bundles.

The analytic realization of these data is the genuine differential functor, by (6), the Chern connection, the axis rigidifications, and the flat-gerbe commutator calculation. Its functoriality proves the presentation relations analytically. The full-level bases in characteristic zero are smooth and reduced, and complex points are Zariski dense on their components. Consequently the algebraic presentation relations hold identically. This constructs an algebraic functor independent of its presentation; it is not a formal theta prescription awaiting a coherence assertion.

On the other hand, the actual spectral functor has these same algebraic objects by (2), these same triple maps by AHS, and these same automorphisms by Ando–French. Pull the algebraic functor to the universal Drinfeld level ring with \(3\) inverted, using its universal torsion points and Weil pairing. The preceding presentation proof identifies it with the actual HKR functor there. Analytic realization and Drinfeld evaluation are thus two base changes of the same algebraic data.

For Witten-signature Thom ratios, the denominators are harmless at odd torsion: the relevant theta zero divisor is the marked nonzero two-torsion point. The exact algebraic coordinate and its odd-order lift to the double cover were proved in [the coordinate lemma](three-primary-gso-class.md#algebraic-torsion-coordinate). Consequently the comparison retains the actual orientation coordinate and its sign, including at a zero Euler class.

For realification, construct the geometric square root explicitly. Stabilize by a trivial real line if necessary to make \(\dim_{\mathbb R}\rho=2N\); this does not change the normalized Thom ratio. On a Spin torus, choose one weight \(\chi_j\) from each pair \(\chi_j,\chi_j^{-1}\) in the complexified vector representation, for \(1\leq j\leq N\). Let \(a\) be the marked nonzero two-torsion point, and let \(s_a\) be the canonical section of \(\mathcal O(a)\), normalized by its nonzero value at the identity. The real marked-point line and section are
\[
\mathcal L_{a,\rho}
=\bigotimes_{j=1}^N\chi_j^*\mathcal O(a)
\otimes\mathcal O(a)_0^{-N},\qquad
s_{a,\rho}=\bigotimes_{j=1}^N\frac{s_a(\xi_{\chi_j})}{s_a(0)}.
\]
This is a section of a specified line, not an assertion that its factors are globally functions. It is the normalized product of \(\theta_a\) factors in an analytic theta frame. The flat difference \(P_a=\mathcal O(a)\otimes\mathcal O(0)^{-1}\), with its identity rigidification, has order two. In additive notation on the Spin character lattice, \(\sum_j\chi_j=2s\) for a spin weight \(s\). Hence the product of these flat differences is \((2s)^*P_a\), with its canonical identity-rigidified trivialization. Thus \(\mathcal L_{a,\rho}\) identifies with the algebraic Spin \(\lambda\) line.

The symmetric linearization of \(\mathcal O(a)\), fixed to be the identity on its fiber at zero, sends \(s_a(z)\) to \(s_a(-z)\); these sections are equal. Consequently
\[
s_{a,\rho}^{\otimes2}=s_{a,W},\qquad
\mathcal L_{a,\rho}^{\otimes2}\cong\mathcal L_{a,W},
\]
where the right side uses all paired weights of \(W=\rho_{\mathbb C}-2N\). This is exactly the paired-weight complex marked-point section under the corresponding identification with the \(2\lambda\) line. It is an equality of sections with their normalization, not merely of divisors. Differential transgression is additive, so transport using \(\ell\), when squared, is transport using the complex lift \(-2\ell\) in the dual convention of (3). By the complex comparison already proved, the squared geometric ratio is therefore the actual complex sigma/Witten-signature ratio \(r_{\mathbb C}\).

All ingredients extend across the formal odd-torsion locus before inverting \(3\). The zero divisor of \(s_a\) is disjoint from odd torsion, and the Poincaré, cube, and Weil maps are defined on finite flat torsion. Their doubled transport is the complex transport just constructed. To halve it, use the identity branch and the unique odd-order lift to the étale double cover, as in the coordinate lemma. Multiplication by two is invertible on the three-primary flat trivialization torsor, so this halving is the one belonging to the specified real lift \(\ell\). Changing a cube presentation changes it by the unique odd-order square root of the corresponding Weil factor; it cannot change the branch by a sign.

The odd-order lift reduces to the identity lift, since the other lift differs by a nonzero point of order two. Every \(3\)-power torsion point reduces to the identity in the formal Drinfeld neighborhood. Hence the normalized section and the identity-rigidified cube maps reduce to \(1\); the lift-change Weil factors are \(3\)-power roots of unity and also reduce to \(1\). This proves, using the explicit geometric construction, that the real ratio lies in \(1+\mathfrak mD_r\). Equivalently it selects the identity component of the finite étale equation \(s^2=r_{\mathbb C}\), whose two special-fiber solutions are \(1\) and \(-1\). Since \(2\) is a unit, its root in \(1+\mathfrak mD_r\) is unique. The actual real Thom ratio has this same normalization, so equality after squaring proves equality of the real ratios. With the fixed real \(\lambda\)-nullhomotopy convention, changing \(\ell\) by \(u\) gives the phase with Ando–French parameter \(-u\), in agreement with [the established String-change convention](three-primary-gso-class.md#relative-string-change).

## Cyclic normalization check

The distinction between the honest Li insertion and a coherent magnetic insertion is visible in an actual cube calculation. Let \(A=C_3\), let \(\chi\) be its generator character, and put
\[
W=3(\chi+\chi^2-2),\qquad x=\chi-1.
\]
In the representation ring,
\[
W=3x^3+2x^4
=2\chi^4-5\chi^3+3\chi^2+\chi-1.
\tag{11}
\]
The last polynomial, regarded universally, has rank, first Chern class, and second Chern class zero. Its canonical cubical lift therefore computes the actual complex Thom ratio. For \(z=(s-\tau r)/3\), its theta expression at the marked \(\theta_2\) cusp is
\[
\frac{\theta_2(4z)^2\theta_2(2z)^3\theta_2(z)}
{\theta_2(3z)^5\theta_2(0)}
=
e^{\,2\pi i\tau r^2/3-2\pi irs/3}
\left(\frac{\theta_2(z)}{\theta_2(0)}\right)^6.
\tag{12}
\]
The equality follows by applying theta quasiperiodicity to \(3z=s-\tau r\), \(4z=z+3z\), and \(2z=-z+3z\). All characteristic signs cancel. It is an algebraic cubical evaluation at torsion, not substitution in a rational formal exponential.

For the three real rotation planes, choose the odd Spin logarithms \(v_r=(-2r/3,-2r/3,-2r/3)\), with consistent linear representatives. In this check use the normalized \(\theta_2\) sector, rather than the sum of all GSO sectors: its honest Li gauge is \(K_{r,s}=q^{\lVert v_r\rVert^2/2}(\theta_2(-2z)/\theta_2(0))^3\). Put \(F_{r,s}=e^{-2\pi i\langle v_r,v_s\rangle}K_{r,s}\) for the ordered horizontal gauge. The coherent cyclic insertion gives
\[
C_{r,s}=e^{-\pi i\langle v_r,v_s\rangle}K_{r,s}
=e^{\pi i\langle v_r,v_s\rangle}F_{r,s}.
\tag{13}
\]
With the displayed sector normalization, \(C_{r,s}^2\) is exactly (12). The same insertion scalar multiplies every GSO sector. The level is type zero: the generator cocharacter has \(Q=6\), divisible by \(3\). Adding twenty-one trivial planes puts the example in the \(N=24\) GSO dimension without changing this ratio.

More generally the standard cyclic level-\(t\) three-cocycle has inertia splitting \(u_i(j)=e^{2\pi itij/m^2}\), whereas the ordered correction \(F\to K\) is \(u_i(j)^2\). Equation (13) retains the half phase required by the actual nullhomotopy. Neither the torus Gaussian nor its modular \(S\)-law alone determines this insertion normalization.

## Boundary

The comparison here is natural for homomorphisms of finite abelian \(3\)-groups and for conjugation of their representations. It supplies the toral spectral-to-differential comparison, with the chosen String lift and the full logarithm transition law.

The separately proved [three-primary anomaly-gerbe descent](three-primary-anomaly-descent.md) supplies a coherent ambient ordinary anomaly gerbe and a common comparison with the differential \(\lambda\) gerbe. Its author readback and sole independent whole-proof review have passed. This categorical normalization and the toral spectral comparison proved here are separate completed inputs.

The physical operator identification remains open: the actual centralizer implementers must be compared in the single-inertia gauge induced by that common gerbe comparison, with their literal multiplication cocycle and rotation operator. Equality of anomaly classes and the existence of honest Li operators do not alone identify the specified trace sections. The [wreath phase rigidity theorem](wreath-phase-rigidity.md) applies once this operator comparison supplies its remaining premises.

## Review

The author and the sole independent reviewer read the complete proof, including all thirteen numbered displays and the explicit line constructions. The review checked object relations through the universal \(K_r\) comparison before using the augmentation-ideal presentation. It also checked the exact paired-section square identity, the Spin-lattice cancellation of the flat two-torsion factor, the specified lift \(-2\ell\), and the integral normalized odd-order branch. The final readback returned **PASS** after these clarifications and the \(SU(r+1)\) source-scope correction. The author reread the saved changes. The proof is frozen; no canonical result file is changed by this note.
