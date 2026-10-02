# Order-nine Leech continuation

The later [quadratic trace theorem](lattice-order-nine-quadratic.md) completes Lin–Pei for every actual fixed-point-free type-zero order-nine lattice normal form, with the stronger divisor 24 when the primitive third-root multiplicity is positive. The reductions and additional formulas below remain valid; any remaining obstruction within that fixed-point-free target is superseded by the later theorem. Nonzero fixed spaces are not covered by that completion.

The full [entry](../ENTRY.md), [fixed problem](../input/problem.md), [elliptic congruence](cyclic-elliptic-congruence.md), and [order-nine projection](lattice-order-nine-projection.md) were read for this continuation. The Markdown style skill is applied. This note proves an actual infinite family outside the projection hypothesis, and strengthens the numerical projection range for general fixed-point-free order-nine lattice actions.

## Result

Let $\Lambda$ be the Leech lattice, and let $\nu$ be its fixed-point-free order-nine isometry with characteristic polynomial $\Phi_3^3\Phi_9^3$. This actual class is GAP `9a`, ATLAS $9A_0$, in [Carnahan, Appendix, row 9B](https://arxiv.org/html/1707.02954). The displayed eta quotient is $\eta(\tau)^3/\eta(9\tau)^3$; thus its exponents are the negatives of the usual lattice frame-shape exponents.

For every integer $m\ge1$, let $g_m$ be the standard lift of the diagonal action of $\nu$ on $\Lambda^m$, and put

\[
W_m=V_{\Lambda^m}^{\operatorname{orb}(g_m)},\qquad
Z_{W_m}=P_m(j).
\]

Then this is an actual strongly rational holomorphic VOA of central charge $24m$, and

\[
\boxed{24\mid\dim (W_m)_m.}
\tag{1}
\]

For $m\ge2$ the proof gives the stronger polynomial-constant assertion

\[
\boxed{v_3(P_m(0))\ge2m-2.}
\tag{2}
\]

The higher valuation in (2) is not asserted for $\dim(W_m)_m$. The passage from the polynomial constant to the critical coefficient below is only modulo 24. Every $W_m$ has $(W_m)_1=0$. For every $m$, its primitive $\Phi_3$ lattice has no invariant rational rank-four subspace admitting an integral Gram basis of determinant prime to three. Thus (1) supplies coverage outside the hypothesis of [the projection theorem](lattice-order-nine-projection.md#result), including all $m\ge2$ with $3\nmid m$.

There is also a separate general improvement. For any actual type-zero standard lift of a fixed-point-free order-nine isometry on a rank-$24n$ even unimodular lattice, write its characteristic polynomial as $\Phi_3^s\Phi_9^t$. Then

\[
\boxed{t<\frac{12n}{5}\quad\Longrightarrow\quad24\mid\dim W_n.}
\tag{3}
\]

This improves the sufficient range $t<2n$ in the earlier note. Independently of this inequality, each of its two selected nonprimitive critical sectors has dimension divisible by three. Neither assertion proves the general fixed-point-free order-nine case.

## Actual action and trace normalization

Odd-order standard lifts have the isometry's order, and all their powers are standard on their own fixed lattices, by [Gemünden–Keller, Theorem 3.3, equation (11), and Corollary 3.4](https://arxiv.org/html/1802.10581v1). For the seed $\nu$ the two possible nontrivial twisted lowest weights are

\[
\rho_{g^a}=\frac{10}{9}\quad((a,9)=1),\qquad
\rho_{g^3}=\rho_{g^6}=1.
\tag{4}
\]

These are the oscillator formula of their Theorem 3.8, with zero fixed momentum. The tensor action multiplies both weights by $m$. In particular its actual order is nine, its type is zero because $9\rho_{g_m}=10m\in\mathbb Z$, and every nonidentity twisted module is positive. [EMS, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142v3) therefore give the actual orbifold and compatible type-zero traces. For the seed write these as $T_{ab}$, $a,b\in\mathbb Z/9$, so that

\[
T_{ab}(-1/\tau)=T_{b,-a}(\tau),\qquad
T_{ab}(\tau+1)=T_{a,a+b}(\tau),\qquad
Z_{W_1}=\frac19\sum_{a,b}T_{ab}.
\tag{5}
\]

These are the exact, phase-free formulas derived from the EMS Fourier matrix in [cyclic-elliptic-congruence.md](cyclic-elliptic-congruence.md#integral-twisted-traces). The three modular label orbits are distinguished by $\gcd(a,b,9)=9,1,3$, with representatives $(0,0),(0,1),(0,3)$. Thus it is enough to determine the three functions

\[
f=T_{00},\qquad x=T_{01},\qquad G_3=T_{03}.
\]

The tensor action has traces $T_{ab}^{\,m}$ in this same normalization. Indeed, the three untwisted orbit representatives are visibly $f^m,x^m,G_3^m$ by ordinary tensor traces. Exact modular covariance then determines every trace on each of the three orbits. This proves the assertion without a separate tensor-fusion phase assumption. Consequently

\[
P_m(j(\tau))=\frac19\sum_{a,b\bmod9}T_{ab}(\tau)^m.
\tag{6}
\]

For $m\ge2$, (4) places all twisted modules above weight one, while rootlessness and fixed-point-freeness eliminate untwisted invariant currents. For $m=1$, [Carnahan, Theorem 4.5 and the same Appendix row](https://arxiv.org/html/1707.02954) identify the orbifold with $V^\natural$. His specified lift and the standard lift are conjugate: their difference is a torus character, which can be removed by torus conjugation because $1-\nu$ is invertible on the rational Heisenberg space. This also gives $P_1(0)=-744$ and $(W_1)_1=0$.

## Three exact functions

The Leech character and the fixed-point-free twining formula give

\[
f=j-720,\qquad x=\left(\frac{\eta(\tau)}{\eta(9\tau)}\right)^3.
\tag{7}
\]

Put

\[
z=\left(\frac{\eta(\tau)}{\eta(3\tau)}\right)^{12}.
\]

Then

\[
\boxed{G_3=z+9.}
\tag{8}
\]

Here is a proof which does not assume an identification of the cube-fixed lattice. The cube has frame shape $1^{-3}3^9$, fixed rank six, oscillator lowest weight one, and trace $-3$ on the Leech weight-one space. Its standard lift and inverse have the same twining function: both are identity on the same fixed lattice and have the same oscillator denominator. Since the order-three action has type zero, (5) for that action makes $G_3$ invariant under $\Gamma_0(3)$. It is holomorphic on the upper half-plane and has expansion $q^{-1}-3+O(q)$ at infinity. Its expansion at the other cusp is the cube-twisted character, with no negative exponent because its lowest weight is one. The eta quotient $z$ is a $\Gamma_0(3)$ function, has expansion $q^{-1}-12+O(q)$, and is holomorphic at the other cusp. Hence $G_3-z$ is holomorphic on the compact modular curve and is the constant nine.

The exact modular identities needed below are

\[
z=\frac{x^3}{x^2+9x+27},\qquad
j=\frac{(z+27)(z+243)^3}{z^3},
\tag{9}
\]

and therefore

\[
j=
\frac{(x+9)^3(x^3+243x^2+2187x+6561)^3}
{x^9(x^2+9x+27)}.
\tag{10}
\]

These formulas are primary-source identities, not numerical fits. [Maier, Tables 2, 4, and 6](https://arxiv.org/html/math/0611041) uses the reciprocal normalizations $t_3=729/z$ and $t_9=27/x$. His level-three and level-nine covering maps give (9) and (10) after these substitutions. For a separate exact verification, the next section gives finite certificates and their valid bounds.

## Finite identity certificate

Clearing the first identity in (9) and multiplying by $\eta(\tau)^{12}$ gives

\[
\eta_1^{12}\eta_3^{12}
=\eta_1^{21}\eta_9^3+9\eta_1^{18}\eta_9^6
+27\eta_1^{15}\eta_9^9,
\tag{11}
\]

where $\eta_d=\eta(d\tau)$. Each term is a holomorphic weight-12 form with trivial character on $\Gamma_0(9)$. The eta exponent congruences both vanish modulo 24, and the associated quadratic character is trivial; all eta exponents are nonnegative, so there is no cusp pole. The group has index 12, giving the coefficient bound $12\cdot12/12=12$.

Similarly, the second identity is equivalent to

\[
E_4^3\eta_1^{36}\eta_3^{12}
=\Delta(\eta_1^{12}+27\eta_3^{12})
(\eta_1^{12}+243\eta_3^{12})^3.
\tag{12}
\]

After expansion, both sides are holomorphic weight-36 forms of trivial character on $\Gamma_0(3)$. Its index is four, so the bound is again 12. The claim is about the expanded full expression; its individual binomial factors need not have trivial character.

The relevant exact coefficient bound also follows directly from the valence formula. If a nonzero holomorphic weight-$k$ form on a subgroup of index $I$ vanishes at infinity to order greater than $kI/12$, take the product of its weight-$k$ translates over the cosets. This gives a nonzero holomorphic level-one form of weight $kI$, whose order at infinity is at least that of the original form; all other factors have nonnegative cusp order. The level-one valence formula rules this out. Thus vanishing through $q^{12}$ suffices in both cases.

The companion [order_nine_eta_check.py](order_nine_eta_check.py) verifies all the stated eta exponent conditions and both identities through this bound, using integer arithmetic. For (11), the common coefficients from $q^0$ through $q^{12}$ are

\[
(0,0,1,-12,54,-100,45,-108,692,-108,-2970,1012,4542).
\]

Run `uv run research/lin-pei-divisibility/work/order_nine_eta_check.py`. Both modular identities and the Newton-polygon arithmetic below pass.

## Elliptic valuation and divisibility

Put $\rho=(-1+\sqrt{-3})/2$, so $j(\rho)=0$. Every $\mathrm{SL}_2(\mathbb Z)$ translate of $x$ evaluated at $\rho$ is nonzero and finite, because eta has no zero on the upper half-plane. Equation (10) says that its value is either $-9$ or a root of

\[
X^3+243X^2+2187X+6561.
\tag{13}
\]

Normalize each valuation above three by $v_3(3)=1$. The coefficient-valuation points for (13) are $(0,8),(1,7),(2,5),(3,0)$. The two interior points lie strictly above the segment from $(0,8)$ to $(3,0)$, so all three roots have valuation $8/3$. The other possible value, $-9$, has valuation two. This argument holds at every place over three.

Equation (9) similarly gives $z=-27$ or $z=-243$ at every translated elliptic point. Thus every translate of $G_3=z+9$ takes the value $-18$ or $-234$, both of valuation two. Finally $f(\rho)=-720$ has valuation two. Using the three label orbits in (5),

\[
v_3(T_{ab}(\rho))\ge2
\qquad\text{for all }a,b\bmod9.
\tag{14}
\]

These values lie in a finite number field: the displayed equations give algebraic values for the orbit representatives and all their translates. Applying (14) to the exact orbifold average (6) gives

\[
v_3(P_m(0))\ge2m-2.
\tag{15}
\]

The polynomial $P_m$ has integer coefficients, so $P_m(0)$ is a rational integer. For $m\ge2$, (15) in particular gives $3\mid P_m(0)$. For $m=1$, the previously identified value $-744$ gives the same conclusion. By the reviewed [constant-coefficient congruence](modular-route.md),

\[
\dim(W_m)_m=\operatorname{CT}P_m(j)\equiv P_m(0)\pmod{24}.
\]

Hence every critical dimension is divisible by three. Every actual type-zero order-nine lattice orbifold already has its critical dimension divisible by eight: use the specific order-three lattice intermediate and the residual order-three congruence, as proved in [the order-nine projection note](lattice-order-nine-projection.md#primitive-inserted-trace). Combining these two divisors proves (1).

## Concrete central-charge-48 case

The case $m=2$ gives

\[
P_2(j)=j^2-1488j+203688,\qquad
\dim(W_2)_2=43920=24\cdot1830.
\tag{16}
\]

This can be checked without enumerating the lattice. The expansions $f=q^{-1}+24+196884q+\cdots$, $x=q^{-1}-3+0q+\cdots$, and $G_3=q^{-1}-3+54q+\cdots$ give constant coefficients $394344,9,117$ for their squares. The untwisted invariant weight-two dimension is therefore $(394344+6\cdot9+2\cdot117)/9=43848$.

For the seed, the cube-twisted ground dimension is nine, as derived below. Its invariant part is zero because the seed orbifold is Moonshine. The two nontrivial cube-root multiplicities sum to nine; (21) below with $t=3$ gives ground-trace absolute value $3^{3/2}$, so their product is 18 and their values are three and six. In its tensor square the invariant ground dimension is $2\cdot3\cdot6=36$, in each of the two cube sectors. Primitive sectors start above weight two. Adding these contributions gives $43848+72=43920$. Since $(W_2)_1=0$, this also determines the displayed character polynomial. The calculation uses the same exact tensor normalization already proved above.

## Absence of the earlier projection subspace

Let $C=\Lambda^{\nu^3}$, which here equals the primitive $\Phi_3$ lattice. The eta transformation of (8) gives

\[
G_3(-1/\tau)=9+
3^6\left(\frac{\eta(\tau)}{\eta(\tau/3)}\right)^{12}.
\]

Its constant coefficient is nine, so the cube-twisted ground multiplicity is nine. The standard lattice defect formula, for moving eigenvalue multiplicity nine, gives

\[
9=3^{(9-a_3)/2},\qquad \det C=3^{a_3}=3^5.
\tag{17}
\]

The fixed lattice of a prime-order isometry of an even unimodular lattice has elementary discriminant group: primitivity gives $\pi L=C^*$, and summing the order-three orbit gives $3C^*\subset C$. Therefore the Gram matrix of this rank-six lattice modulo three has rank one.

The action of $\nu$ on the one-dimensional nondegenerate quotient of $C/3C$ has order dividing three and preserves its form. That one-dimensional orthogonal group has order two, so the action is identity. It follows that

\[
B(C,(\nu-\nu^2)C)\subset3\mathbb Z.
\tag{18}
\]

For the diagonal action, the primitive $\Phi_3$ lattice is $C^m$, and (18) persists under this orthogonal direct sum.

To rule out every subspace in the earlier theorem, suppose a nonzero invariant rational $S\subset C^m\otimes\mathbb Q$ had a basis in $C^m$ with Gram determinant a three-adic unit. Let $N=S\otimes\mathbb Q_3\cap(C^m\otimes\mathbb Z_3)$. The basis spans a unimodular $\mathbb Z_3$ lattice; integrality of the ambient pairing forces it to equal $N$, so $N=N^*$. Since $S$ is invariant, $N$ is invariant. Set $A=\nu-\nu^2$. Equation (18) implies $AN\subset3N^*=3N$, and hence $A^2N\subset9N$. But $A^2=-3$ on the primitive $\Phi_3$ space, so this would give $3N\subset9N$, impossible for a nonzero free $\mathbb Z_3$ module. In particular no required rank-four $S$ exists, for any $m$.

## General ground-trace bound

Return to any fixed-point-free genuine order-nine isometry of a rank-$24n$ positive-definite even unimodular lattice, with actual type-zero standard lift $g$ and characteristic polynomial $\Phi_3^s\Phi_9^t$. Then

\[
s+3t=12n,\qquad t>0,\qquad 3\mid t.
\tag{19}
\]

The last assertion follows from $9\rho_g=s+7t/3\in\mathbb Z$. In the normal form with rational fixed shift, fixed-point-freeness forces that shift to vanish. There is therefore no additional shift hypothesis hidden here.

Put $C=L^{\nu^3}$ and $\det C=3^{a_3}$. The primitive twining function and cube defect are

\[
T_{01}(\tau)=\frac{\eta(\tau)^s\eta(3\tau)^{t-s}}{\eta(9\tau)^t},
\qquad D_h=3^{(3t-a_3)/2}.
\tag{20}
\]

The latter is a positive integer power of three. The coefficient of its cube-twisted lowest power $q^{t/3-n}$ is exactly $D_h$: zero is the unique zero-energy momentum in $C^*$, and the oscillator product has leading coefficient one. These are the same exact lattice character and defect formulas used in [the projection note](lattice-order-nine-projection.md#primitive-character-and-cutoff).

Apply the matrix $\gamma=\left(\begin{smallmatrix}1&0\\3&1\end{smallmatrix}\right)$ to $T_{01}$. Since $(0,1)\gamma=(3,1)$, exact covariance and the eta transformation give

\[
T_{31}(\tau)=\varepsilon\,3^{t/2}
\frac{\eta(\tau)^s\eta(3\tau)^{t-s}}
{\eta(\tau+1/3)^t},
\tag{21}
\]

where $\varepsilon$ is a root of unity. To check the power of three, use $9\gamma\tau=3-1/(\tau+1/3)$. The denominator eta transform contributes $3^{-1/2}(3\tau+1)^{1/2}$ before raising to $t$; its weight factor cancels all numerator weight factors. The remaining multipliers have absolute value one. Negative values of $t-s$ are allowed in this calculation.

The leading exponent of (21) is $(t-s)/12=t/3-n$. Its leading coefficient therefore is the trace of the canonical finite-order $g$ operator on the cube-twisted ground space, and has absolute value $3^{t/2}$. A finite-order operator's trace has absolute value at most its dimension. Combining this with (20) yields the sharper defect bound

\[
3^{t/2}\le D_h,
\qquad\boxed{a_3\le2t.}
\tag{22}
\]

If $s>2t$, then $a_3<s$, and [the determinant criterion](lattice-order-nine-projection.md#constructing-the-subspace) supplies the invariant rank-four Gram-unit subspace. All primitive critical spaces vanish in the fixed-point-free case, by its oscillator cutoff. Hence the projection theorem applies. The rank equation in (19) makes $s>2t$ equivalent to $t<12n/5$, proving (3).

## Selected cube-sector divisibility

The same trace controls the selected sector without averaging a full dimension by nine. Consider any integer weight $\ell$ in $V_L(g^3)$. Write $M$ for the full dimension and $R$ for the trace of the canonical $g$ operator there. The complete twisted character is $D_h$ times a series with integer coefficients, so $D_h\mid M$. By (19) and (22),

\[
D_h\ge3^{\lceil t/2\rceil}\ge9.
\tag{23}
\]

The Euler quotient in (21), after removing its leading root of unity and power of $q$, has coefficients in $\mathbb Z[\zeta_3]$. The root of unity is a unit at every place, and the algebraic number $3^{t/2}$ has valuation $t/2$ even when $t$ is odd. Thus every valuation above three satisfies $v_3(R)\ge t/2$. On an integer weight space the canonical sector rule $q(3,j)=j/3$ permits only labels $j=0,3,6$, so $g$ has eigenvalues in $\{1,\zeta_3,\zeta_3^2\}$ there. The coefficient of $T_{3,b}$ is consequently periodic under $b\mapsto b+3$. It follows that $R\in\mathbb Z[\zeta_3]$, and the coefficient of $T_{32}$ is its complex conjugate, equivalently its nontrivial cyclotomic Galois conjugate. The unique place over three in $\mathbb Q(\zeta_3)$ is preserved by this conjugation. Hence $R+\overline R$ is a rational integer with valuation at least $\lceil t/2\rceil\ge2$. Projecting to the specified zero-eigenlabel, reducing the nine-term average to the three distinct coefficients, gives

\[
\dim(X_{30})_\ell
=\frac{M+R+\overline R}{3}\equiv0\pmod3.
\tag{24}
\]

Duality gives the same statement for $X_{60}$. In particular it holds at the critical weight $\ell=n$. Since the primitive critical spaces vanish, the remaining missing factor of three in the general fixed-point-free case is confined to the untwisted invariant critical space. Equation (24) alone does not control that space.

## Review and boundary

The focused reviewer `/root/literature/normal_form_check/rank120_review` independently checked the actual seed source, modular-orbit and tensor normalization, the cubic Newton polygon, all valuation and divisibility steps, and the absence of a Gram-unit invariant subspace for every tensor power. The reviewer separately certified both cleared modular identities through their valid bound, gave an independent proof of the cube twining identity, and passed the assembled note and companion script. The same reviewer derived (21), the stronger ground-trace bound (22), and the concrete central-charge-48 check; the author independently checked these calculations, the actual ground multiplicity, and selected-sector projection. The supervising `/root/literature` agent independently derived the Leech-family elliptic argument and absence of the projection witness, and passed the complete assembled note, including the cusp proof, exact certificates and bounds, eta transform, selected-sector divisibility, and the central-charge-48 calculation. Final review status: **PASS**.

The Leech tensor family has genuine outer order nine: the seed lattices are rootless, hence have trivial Weyl group. It therefore is not obtained by compressing an order-three normal-form isometry's inner kernel. No new isomorphism type is claimed for $W_m$. Neither this family nor the improved sufficient inequality settles all genuine order-nine lattice orbifolds, fixed spaces and rational shifts, or the universal VOA problem.
