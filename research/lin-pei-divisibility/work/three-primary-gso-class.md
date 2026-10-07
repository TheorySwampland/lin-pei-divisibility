# Three-primary GSO class

Status: constructive theorem proved; author readback and the sole independent whole-note review passed. The absolute comparison with the actual orbifold character remains open.

This note constructs an integral spectral class with the four GSO sectors in its formal characteristic series, proves its vacuum normalization, and determines its change under a String trivialization. It does not infer an HKR character formula from that formal series.

## Datum

Let \(H\) be a finite \(3\)-group, let \(\rho\) be an oriented real representation of dimension \(2N\), where \(N=24n>0\), and choose a String structure \(\ell\) on its Borel bundle. Write
\[
R=L_{K(2)}\mathrm{TMF}_{(3)},\qquad
R_0=L_{K(2)}\mathrm{TMF}_0(2)_{(3)},\qquad
R_2=L_{K(2)}\mathrm{TMF}(2)_{(3)}.
\tag{1}
\]
The prime in \(K(2)\) is \(3\). The group action need not be faithful.

For the actual inner action on \(B=V_{D_N^+}\), the [monomial anomaly theorem](monomial-three-group-anomaly.md) and the [GSO regrouping theorem](odd-gso-anomaly-transfer.md) identify the anomaly with \(\lambda(\rho)\). Thus an anomaly-free action in that construction has a String structure. Equality of the obstruction classes does not identify a reference String trivialization with a reference VOA anomaly trivialization.

## Thom comparison

The sigma orientation supplies a normalized Thom class \(u_\sigma(\rho,\ell)\) over \(R\). [Wilson, Theorem 5.5](https://arxiv.org/html/1507.05116#S5.SS2), constructs an \(E_\infty\) Witten-signature Spin orientation with target \(\mathrm{tmf}_0(2)\), with \(2\) inverted. Its Thom class gives \(u_{\mathrm{WSig}}(\rho)\) over \(R_0\). Define the unique unit
\[
r_a(\rho,\ell)\in R_0^0(BH)^\times,\qquad
u_\sigma(\rho,\ell)|_{R_0}
=r_a(\rho,\ell)\,u_{\mathrm{WSig}}(\rho).
\tag{2}
\]
Existence and uniqueness follow from the Thom isomorphism for \(u_{\mathrm{WSig}}\); invertibility follows by interchanging the two orientations. The subscript \(a\) denotes the marked nonzero two-torsion point. This construction compares Thom classes, even when both zero-section Euler classes vanish. In particular, \(r_a\) restricts to \(1\) at the trivial group.

The Witten-signature orientation is important here: it fixes the cusp convention. Put \(y=e^u\), \(z=u/(2\pi i)\), and use \(\theta_j(z,\tau)\) with periods \(1,\tau\). The two characteristic series in [Wilson, Definition A.1(4)–(5)](https://arxiv.org/html/1507.05116#A1) give
\[
\frac{f_{\mathrm{Wit}}(u)}{f_{\mathrm{WSig}}(u)}
=\cosh(u/2)\prod_{r\ge1}
\frac{(1+q^r y)(1+q^r y^{-1})}{(1+q^r)^2}
=\frac{\theta_2(z,\tau)}{\theta_2(0,\tau)}.
\tag{3}
\]
Here \(u/f(u)\) is the genus characteristic series. Accordingly, the rational characteristic series of (2), for formal roots \(u_1,\ldots,u_N\), is the product of the \(N\) normalized theta factors in (3), with the String relation imposed. This calculation alone does not evaluate (2) at nontrivial HKR torsion points.

## Integral scalar

The smooth full-level-two coefficient ring is
\[
\pi_*\mathrm{TMF}(2)_{(3)}
=\mathbb Z_{(3)}[\lambda_1,\lambda_2,\Delta^{-1}],
\quad |\lambda_i|=4,\quad
\Delta=16\lambda_1^2\lambda_2^2(\lambda_1-\lambda_2)^2.
\tag{4}
\]
Use the curve \(y^2=x(x-\lambda_1)(x-\lambda_2)\) with differential \(dx/(2y)\). The stabilizer \(C_2\le S_3\) of the point \((0,0)\) swaps \(\lambda_1,\lambda_2\); see [Stojanoska, Section 7, Lemma 7.3, and Section 10](https://ems.press/content/serial-article-files/26151). The odd groups in the compactified full-level theory disappear after inverting \(\Delta\), yielding (4).

Let \(d=\lambda_1-\lambda_2\). The theta/Weierstrass root identities in [DLMF §23.6(i)](https://dlmf.nist.gov/23.6#i), with periods \(2\pi i,2\pi i\tau\), give \(\theta_2(0)^4=\pm4d\) for this marked point; the sign depends on the ordering of the other two points. Consequently
\[
C_a:=2^{12n}d^{6n}\Delta^{-3n}
=\frac{(\theta_2(0)^8)^{3n}}{\Delta^{3n}}
=\frac{\theta_2(0)^N}{\eta^{3N}}
\in\pi_{-2N}\mathrm{TMF}_0(2)_{(3)}
\longrightarrow\pi_{-2N}R_0.
\tag{5}
\]
Indeed, \(d^{6n}\) is \(C_2\)-invariant. Since \(2\) is invertible, the \(C_2\) homotopy-fixed-point spectral sequence has no positive-filtration terms, so the invariant scalar in (4) has a unique homotopy lift. Its degree is \(24n-72n=-48n=-2N\). Writing the numerator using \(\theta_2^8\) avoids the sign of \(\theta_2^4\) under \(T\).

## Additive transfer

Full-level descent supplies \(\mathrm{TMF}_{(3)}\simeq\mathrm{TMF}(2)_{(3)}^{hS_3}\), and the marked-point theory is the corresponding \(C_2\) homotopy-fixed-point theory. The smooth descent equivalence is stated immediately before [Stojanoska, Theorem 6.1](https://ems.press/content/serial-article-files/26151#page=15). The additive finite-index transfer therefore gives an \(R\)-linear map
\[
\operatorname{Tr}_2:R_0\longrightarrow R.
\tag{6}
\]
It can be constructed before height-two localization and then localized. Restriction to the full-level theory is the sum over the three cosets of \(C_2\) in \(S_3\). This is an additive transfer, not a multiplicative norm. Its construction uses no division by the index three.

Define
\[
\boxed{\quad
c_{\mathrm{GSO}}(\rho,\ell)
=\frac12\left(
e_\sigma(\rho,\ell)+
\operatorname{Tr}_2\bigl(C_a\,r_a(\rho,\ell)\bigr)
\right)\in R^{2N}(BH).
\quad}
\tag{7}
\]
Both summands have degree \(2N\), and \(1/2\in\mathbb Z_{(3)}\). Formula (7) is therefore an actual integral spectral construction. The transferred term uses \(C_a r_a\) itself; it does not multiply the ordinary Euler class by that unit.

The height-two finite-group trace then supplies
\[
x_{\rho,\ell}:=\tau_H c_{\mathrm{GSO}}(\rho,\ell)
\in\pi_{-2N}R.
\tag{8}
\]
The spectral duality construction and the normalized HKR trace formula are those of Strickland and Ganter, recorded with exact sources in [the height-two construction](tmf-k2-character-obstruction.md#euler-class-and-trace). They apply at prime three as well. For this \(3\)-group, its HKR formula includes every commuting pair, with normalization \(1/|H|\); the rational-looking expression represents the integral class (8).

## Vacuum and formal series

At the trivial subgroup the positive-rank Euler class is zero and the Thom ratio is \(1\). Thus the modular-form edge of (7) at that subgroup is
\[
\left.c_{\mathrm{GSO}}(\rho,\ell)\right|_1
\longmapsto
\frac{\theta_2(0)^N+\theta_3(0)^N+\theta_4(0)^N}
{2\eta^{3N}}
=\eta^{-2N}Z_{V_{D_N^+}}.
\tag{9}
\]
The last equality is the standard parity decomposition of the even unimodular lattice \(D_N^+\). This proves the untwisted vacuum-pair normalization independently of a nontrivial-holonomy calculation.

For comparison, the derivative-normalized Witten Euler series is \(f_{\mathrm{Wit}}(u)=i\theta_1(z)/\eta^3\). Since \(i^N=1\), equations (3), (5), and the three-coset sum give the universal formal expression
\[
\frac{\prod_{i=1}^N\theta_1(z_i)
+\prod_{i=1}^N\theta_2(z_i)
+\prod_{i=1}^N\theta_3(z_i)
+\prod_{i=1}^N\theta_4(z_i)}
{2\eta^{3N}}.
\tag{10}
\]
This is an identity of characteristic series in a local Thom trivialization. It is not yet the claimed torsion-point expression with a specified global Gaussian and String phase.

The class (7) is a characteristic class assembled from orientations and transfer. It is not an ordinary Euler class of \(\rho\): an ordinary Euler class of any normalized orientation vanishes on a positive-rank trivial bundle, whereas (9) is nonzero.

## Relative String change

Let \(u\in H^3(BH;\mathbb Z)\), and let \(w_\sigma(u)\in R^0(BH)^\times\) be the change-of-String-structure unit for the sigma Thom class. Since the Witten-signature orientation uses only the Spin structure, (2) and \(R\)-linearity of transfer imply the integral identity
\[
c_{\mathrm{GSO}}(\rho,\ell+u)
=w_\sigma(u)\,c_{\mathrm{GSO}}(\rho,\ell).
\tag{11}
\]
The projection formula for (6) is the only input needed to pass the same unit through the transferred summand.

At HKR characters, \(w_\sigma(u)\) is the usual Weil-pairing discrete-torsion factor. The source is [Ando–French, Theorem 9.1 and Section 10](https://arxiv.org/pdf/math/0308068#page=16), with the realification convention explained in [the String-change comparison](tmf-k2-character-obstruction.md#character-boundary). In the fixed real \(\lambda\)-nullhomotopy convention, the corresponding complex \(BU\langle6\rangle\) parameter is \(-u\). Hence a coherent VOA change by a class \(b\in H^2(H;U(1))\cong H^3(BH;\mathbb Z)\) is matched by changing the String lift by \(-b\), once one absolute reference has been matched. The same multiplier affects all four terms of (7).

## Remaining comparison

For commuting Spin logarithms \(v,w\), put \(z=w-\tau v\) and \(G=q^{v^2/2}e^{-2\pi i v\cdot w}\). The actual toral GSO trace has the numerator \(G(A_3+A_4+A_2+A_1)\), where \(A_j=\prod_i\theta_j(z_i)\), divided by \(2\eta^N\); a coherent insertion additionally fixes its scalar phase. The target is to identify the HKR value of (7) with that actual trace times \(\eta^{-2N}\), for one coherent String reference, including logarithm transitions and zeros.

Neither the rational characteristic series (10) nor equality of the anomaly classes supplies that reference identification. This note proves the integral class, its vacuum value, and its relative phase law. It does not assert
\[
\phi_3(x_{\rho,\ell})=\eta^{-2N}Z_{\mathrm{orb}}
\tag{12}
\]
for any specified actual orbifold until the absolute character comparison is established.

## Algebraic torsion coordinate

The Witten-signature denominator does admit an exact algebraic calculation at three-power torsion. Work on a full-level-two elliptic chart with an invariant differential, and write
\[
E:\quad y^2=(x-e_a)(x-e_b)(x-e_c),\qquad
D_a=(e_a-e_b)(e_a-e_c).
\tag{13}
\]
The marked point is \(a=(e_a,0)\), and the differential is \(dx/(2y)\). Let \(u\) denote the rational formal logarithm with this differential, solely for identifying characteristic series near the identity.

The complex orientation obtained from Wilson's map by \(MU\to MSO[1/2]\simeq MSpin[1/2]\) has coordinate
\[
f_a(u)=
\frac{i\theta_1(u/(2\pi i))\,\theta_a(0)}
{\eta^3\theta_a(u/(2\pi i))},
\qquad
f_a^2=\frac1{x-e_a},
\qquad f_a(u)=u+O(u^3).
\tag{14}
\]
At the chosen cusp \(\theta_a=\theta_2\). The square identity is the theta/Weierstrass identity of [DLMF §23.6(i)](https://dlmf.nist.gov/23.6#i), with the same differential normalization as (5).

Here (14) determines an integral formal coordinate, not merely a rational genus. For a local parameter \(t\) normalized by the differential, \(1/(x-e_a)=t^2(1+O(t))\). Since \(2\) is invertible, the complete local ring contains a unique square root with leading term \(t\). The coefficient ring of the elliptic chart is torsion-free, and its cohomology of \(\mathbb CP^\infty\) is a formal power-series ring. Its map to the rational power-series ring is therefore injective. Equation (3) and Wilson's characteristic series identify this integral coordinate with the actual orientation coordinate. This argument takes place on \(\mathbb CP^\infty\); it does not use rational cohomology to detect a class on \(BH\).

Globally, \(f_a\) need not be a function on \(E\). Adjoining the square root in (14) gives the étale double cover associated to the nonzero two-torsion divisor \(a-O\). Pullback by multiplication by two makes it a rational function:
\[
f_a([2]Q)=
\frac{-2y(Q)}{(x(Q)-e_a)^2-D_a}.
\tag{15}
\]
For completeness, translate \(e_a\) to zero and put \(X=x-e_a\), \(b=e_b-e_a\), \(c=e_c-e_a\). Then \(y^2=X(X-b)(X-c)\). The tangent slope is \((3X^2-2(b+c)X+bc)/(2y)\), and the chord-and-tangent law gives
\[
X([2]Q)=
\frac{(X(Q)^2-bc)^2}{4y(Q)^2}.
\tag{16}
\]
Squaring (15) and using \(bc=D_a\) proves the identity up to sign. At the identity \(x=u^{-2}+O(1)\) and \(y=-u^{-3}+O(u^{-1})\), so its right side is \(2u+O(u^3)\), selecting the stated sign. This is also the usual Weierstrass duplication law; see [DLMF §23.10(i)](https://dlmf.nist.gov/23.10#i).

Let \(\xi\) be a nonzero point of \(E[3^r]\) in the universal Drinfeld level structure. Multiplication by two is an automorphism of \(E[3^r]\), so there is a unique \(Q\in E[3^r]\) with \([2]Q=\xi\). Evaluating the rational expression in (15) at that \(Q\) gives the actual orientation coordinate at \(\xi\). Its denominator cannot vanish: by (16), that would make \(\xi=a\), impossible for a nonzero two-torsion point and a three-power-torsion point. At \(\xi=0\), the coordinate is zero by its formal extension. This procedure selects the odd-order lift to the double cover and removes the half-period sign ambiguity.

The evaluation is the actual cohomological one: [Ando–French, Definition 5.1 and Proposition 5.3](https://arxiv.org/pdf/math/0308068#page=6), identify HKR evaluation with restriction followed by passage to the complete local Drinfeld level ring. Formula (15) agrees with the integral coordinate in that formal neighborhood, so evaluating it there is legitimate. It does not evaluate a formal logarithm at nonzero torsion. The distinction matters: the same source, Section 6, explicitly explains why substitution through a rational formal exponential cannot accomplish that.

This lemma closes the Witten-signature coordinate calculation at HKR points. The sigma numerator still uses its cubical String trivialization. Identifying that trivialization with the actual VOA insertion phase remains the separate absolute comparison in (12).

## Review

The author and research lead independently read the complete saved proof and all sixteen displays. The review checked the Thom-unit direction, integral coefficient degree and level-two stabilizer, additive transfer without division by three, vacuum normalization, String-change projection formula, exact theta/Weierstrass normalization, and duplication evaluation on three-primary torsion. Wilson's orientation and characteristic series, Stojanoska's smooth descent and coefficient action, and the cited DLMF and Ando–French passages were checked directly. No mathematical correction was required. The review does not treat the pending absolute VOA comparison as established.
