# Integral comparison for the balanced order-nine neighbor

The [entry](../ENTRY.md) governs this bounded continuation of the [frozen balanced neighbor](../work/order-nine-balanced-neighbor.md) and [frozen cube-fixed companion](../work/order-nine-cube-companion.md). The Markdown style skill is applied. This note distinguishes the two actual comparison lattices, proves an exact integral orbit formula, and gives an actual counterexample to coefficientwise division by nine for the diagonal neighbor. It then replaces the rational projection by an integral comparison with the true cube-fixed companion. No frozen certificate or shell inventory is rerun.

## Statement

Use the hypotheses and notation of the frozen neighbor: $r=8a>0$, $F=L^{\nu^3}=B(3)$, $K=L^\nu=J(9)$, $A=A_F$, $R=\ker(\tau-1)\subset A$, and the actual diagonal neighbor $M_R$. Its fixed and cube-fixed lattices are $J$ and $F_R$, respectively. Write $q=e^{2\pi i\tau_0}$, reserving $\tau$ for the order-three action on the finite labels. Scaling a lattice by nine in its Gram matrix replaces its theta argument by $9\tau_0$.

There are integral series $U_L,U_{M_R}\in\mathbb Z[[q]]$ such that

\[
\boxed{\Theta_L-\Theta_{M_R}
=\Theta_F-\Theta_{F_R}+9(U_L-U_{M_R}).}
\tag{1}
\]

Consequently

\[
\begin{aligned}
\Theta_L-\Theta_{M_R}&\equiv\Theta_F-\Theta_{F_R}\pmod9,\\
\Theta_L-\Theta_{M_R}&\equiv\Theta_J(9\tau_0)-\Theta_J(\tau_0)\pmod3.
\end{aligned}
\tag{2}
\]

For $r=8$, the difference is coefficientwise divisible by three, and that uniform bound is sharp: the already certified rank-168 example has

\[
[q](\Theta_L-\Theta_{M_R})\equiv3\pmod9.
\tag{3}
\]

Thus $(\Theta_L-\Theta_{M_R})/9$ need not be an integral modular form. This does not contradict integrality of its top $\Delta$ coefficient: when $3\nmid n$, that one coefficient is $P_L(0)/9$, already known to be integral from the cube-fixed companion. It invalidates an argument that applies integral modular-form coefficient lemmas to the entire divided neighbor difference without a correction.

For the true cube-fixed companion $L_{\mathrm a}$, there is a coefficientwise integral norm lift $z$ of the difference of the two moving theta vectors. It gives

\[
\begin{aligned}
\frac{\Theta_L-\Theta_{L_{\mathrm a}}}{9}&=\langle f,z\rangle,\\
\frac{\Theta_L-\Theta_{M_R}-\Theta_{L_{\mathrm a}}+\Theta_{M_{R,\mathrm a}}}{9}
&=\langle(1-S_R)f,z\rangle,
\qquad S_R=3^rP_R.
\end{aligned}
\tag{4}
\]

Both series in (4) are integral full-level cusp forms of weight $12n$. The operator $S_R$ is integral. The operator $1-S_R$ is an automorphism over $\mathbb Z_3$, including on any $S_R$-stable three-adic lattice in the rational Weil representation. The diagonal-neighbor correction therefore supplies no factor three by annihilating the integral finite-module data. The required top-coefficient divisibility remains a separate condition on the actual theta correlation; no impossibility result for actual theta series is claimed.

## Exact orbit formula

Let $X$ be either $L$ or $M_R$, with its actual order-nine isometry. A vector outside $X^{\nu^3}$ has an orbit of length nine: its orbit length divides nine, and lengths one and three would make it fixed by the cube. Define $U_X$ by counting these length-nine orbits at each norm. Positivity makes every coefficient finite. Then

\[
\Theta_X=\Theta_{X^{\nu^3}}+9U_X.
\tag{5}
\]

For $L$, the cube-fixed lattice is $F$. For $M_R$, setting the rational moving component equal to zero in the graph defining $M_R$ leaves precisely first labels in $R$, so its cube-fixed lattice is $F_R$. This proves (1).

The order-three actions on $F$ and $F_R$ have fixed lattices $K=J(9)$ and $J$. Removing their fixed vectors leaves orbits of length three. This proves the second congruence in (2). It is the exact general-rank bound furnished by this argument; a blanket coefficientwise factor three is not asserted for arbitrary $J$.

When $r=8$, $J\cong E_8$ and $\Theta_J=E_4=1+240\sum_{m\ge1}\sigma_3(m)q^m$. Hence both $\Theta_J(9\tau_0)$ and $\Theta_J(\tau_0)$ are congruent to one modulo three. The difference in (2) is then divisible by three.

## Actual sharp example

Use exactly the actual example in [the frozen pure-ninth construction](../work/order-nine-pure-ninth.md#result):

\[
L=E_8^9\perp C\perp C,
\qquad
\chi_\nu=\Phi_1^8\Phi_3^8\Phi_9^{24},
\qquad n=7,
\tag{6}
\]

where $C$ is the certified rootless even unimodular rank-48 lattice with pure ninth-cyclotomic action, and $\nu$ cycles the nine $E_8$ factors. The source proves exact order nine, the fixed lattice $E_8(9)$, the actual type-zero standard lift, and the existence of the canonical orbifold. Here $a=1$, $c=4$, so this is in the target branch $3\nmid n$. This note uses those proved facts and does not rerun their certificate.

The roots of $L$ lie in the nine $E_8$ factors, so $[q]\Theta_L=9\cdot240=2160$. Its cube-fixed lattice is $F=\sqrt3 E_8^3$, which has minimum six and no roots. In $F^*=E_8^3/\sqrt3$, the labels in $R$ are the diagonal residues modulo three. Thus

\[
F_R
=\left\{\frac{(u_1,u_2,u_3)}{\sqrt3}:
u_i\in E_8,\quad u_1\equiv u_2\equiv u_3\pmod{3E_8}\right\}.
\tag{7}
\]

Write $u_i=b+3x_i$, where $b,x_i\in E_8$. The fixed orthogonal projection is the diagonal vector $(b+x_1+x_2+x_3)/\sqrt3$, with this same coordinate repeated three times. It belongs to the fixed copy of $E_8$. Subtracting it leaves $\sqrt3(x_i-\bar x)_{i=1}^3$, where $\bar x=(x_1+x_2+x_3)/3$. Therefore

\[
F_R=E_8\perp\sqrt3(E_8\otimes A_2)^*,
\qquad
\left\|\sqrt3(x_i-\bar x)_{i=1}^3\right\|^2
=\sum_{i<j}\|x_i-x_j\|^2.
\tag{8}
\]

Here the tensor-dual description uses unimodularity of $E_8$ and the standard realization of $A_2^*$ as the orthogonal projection of $\mathbb Z^3$ onto the coordinate-sum-zero plane. A nonzero projected triple has at least two nonzero differences, each of norm at least two. Its squared norm is at least four, achieved by $(x_1,x_2,x_3)=(x,0,0)$ for an $E_8$ root $x$. Thus the second factor has minimum four, and $F_R$ has exactly the 240 roots of its fixed $E_8$ factor.

Every root of $M_R$ outside $F_R$ has orbit length nine. Consequently $[q]\Theta_{M_R}\equiv240\equiv6\pmod9$, whereas $[q]\Theta_L\equiv0\pmod9$. This proves (3), with exact three-adic valuation one for this difference coefficient. The example satisfies the intended divisibility conjecture; it is a counterexample only to the asserted integrality of the uncorrected divided neighbor difference.

## Integral norm lift

Index $f_a,c_a$ by the actual gluing on $A$, as in the frozen neighbor. Index the moving theta vector $c_{\mathrm a,a}$ of the true companion $L_{\mathrm a}$ by its gluing to the same $F$. The two moving actions are pure ninth-cyclotomic, their induced label action is the same $\tau$, and their constant vectors both equal the basis vector at the zero label. Put

\[
c^{\mathrm d}=c-c_{\mathrm a},\qquad
\mathcal M=\mathbb Z[A],\qquad N_\tau=1+\tau+\tau^2.
\]

All assertions below are coefficientwise in series with exponents in $\tfrac13\mathbb Z_{\ge0}$. The action of the cube preserves each discriminant coset and fixes no nonzero moving vector. It gives three-element orbits within every coset. If $a$ is fixed by $\tau$, the full order-nine action preserves its coset and every nonzero vector has orbit length nine. The fixed labels are exactly $R$. Cancellation of the constant vectors therefore gives

\[
c^{\mathrm d}_a\in
\begin{cases}
9\mathbb Z[[q^{1/3}]],&a\in R,\\
3\mathbb Z[[q^{1/3}]],&a\notin R,
\end{cases}
\qquad \tau c^{\mathrm d}=c^{\mathrm d}.
\tag{9}
\]

These conditions are exactly the integral norm-image condition

\[
\boxed{c^{\mathrm d}=3N_\tau z,
\qquad z\in\mathcal M[[q^{1/3}]].}
\tag{10}
\]

Indeed, on each fixed label take $z_a=c^{\mathrm d}_a/9$. On each three-element label orbit choose one representative $a$, put $z_a=c^{\mathrm d}_a/3$, and put zero at its other two labels. This proves (10) without dividing an averaging operator in $\mathcal M$.

The vector $f$ is $\tau$-invariant. The norm operator is symmetric for the ordinary coefficient pairing. Hence $\langle f,N_\tau z\rangle=3\langle f,z\rangle$, proving the first identity in (4). Different choices of $z$ differ by an element of $\ker N_\tau$, which pairs to zero with $f$: multiplying this pairing by three gives zero in the torsion-free series ring. Thus the scalar pairing is independent of the choice. This supplies an elementary orbit proof of the already established coefficientwise divisibility by nine for the true companion.

In Tate-cohomology language, $d=c^{\mathrm d}/3$ has zero class in

\[
\widehat H^0(\langle\tau\rangle,\mathcal M)
=\mathcal M^\tau/N_\tau\mathcal M
\cong(\mathbb Z/3)[R].
\tag{11}
\]

Each three-element permutation orbit contributes zero to this quotient; each fixed label contributes one copy of $\mathbb Z/3$. Equation (9) is precisely the vanishing of those fixed-coordinate classes. No modular-form transformation law for the chosen integral lift $z$ is asserted.

## Corrected neighbor comparison

Define the integral operator

\[
(S_Rv)(x)=\mathbf1_{R^\perp}(x)\sum_{s\in R}v(x+s).
\tag{12}
\]

It is symmetric, commutes with $\tau$, and satisfies $S_R=3^rP_R$ and $S_R^2=3^rS_R$. Apply the actual diagonal-neighbor construction separately to $L$ and $L_{\mathrm a}$, using the same $F,R$; call the second neighbor $M_{R,\mathrm a}$. The exact theta identities are

\[
\Theta_{M_R}=\langle S_Rf,c\rangle,
\qquad
\Theta_{M_{R,\mathrm a}}=\langle S_Rf,c_{\mathrm a}\rangle.
\tag{13}
\]

Since $S_Rf$ is also $\tau$-invariant, (10) proves that the difference in (13) is divisible by nine, with quotient $\langle S_Rf,z\rangle$. Subtraction proves the second identity in (4). Both quotients in (4) are full-level modular cusp forms because they are differences of rank-$24n$ even unimodular theta series with vanishing constant; the argument above supplies their integral Fourier coefficients.

When $3\nmid n$, both neighbors split the same $J$ and have lattice-character polynomial divisible by $j$. Therefore the top $\Delta$ coefficient of the second form in (4) is exactly

\[
\frac{P_L(0)-P_{L_{\mathrm a}}(0)}9.
\tag{14}
\]

The missing factor three is now a well-defined condition on an integral modular form. This normalization has no $3^{-r}$ denominator. It does not prove that (14) vanishes modulo three.

## Integral operator boundary

The identity $S_R^2=3^rS_R$ gives the exact inverse

\[
\boxed{(1-S_R)^{-1}
=1+\frac{S_R}{1-3^r}\quad\text{over }\mathbb Z_3.}
\tag{15}
\]

The denominator is a three-adic unit since $r>0$. In particular, modulo three, $S_R^2=0$ and the inverse is $1+S_R$. Thus the integral correction $1-S_R$ is not a projection onto a smaller residual space. It retains every direction of $\mathcal M\otimes\mathbb Z_3$, and of its $\tau$-invariant submodule, up to an invertible change of coordinates.

The frozen finite-Fourier calculation proves that $P_R$, and hence $S_R$, commutes with the rational Weil operators. Formula (15) is consequently valid on every three-adic lattice in that representation which is preserved by $S_R$; both it and its inverse preserve such a lattice. One may work over the ring of integers of a finite extension of $\mathbb Q_3$ containing the Weil phases. This statement does not assume that the raw permutation basis $\mathbb Z_3[A]$ is itself stable under the normalized finite Fourier transform.

There is also a direct coefficientwise witness to the limitation of the norm condition alone. In the regular-triple model, take a label $a$ having a single $1$ in the first coordinate of each of three distinct triples and zeros elsewhere. Its quadratic numerator is zero, but $a\notin R^\perp$. Its three-element $\tau$-orbit $O$ is disjoint from $-O$. Set $f^{\mathrm{test}}=\mathbf1_{O\cup(-O)}$ and $c^{\mathrm{test}}=3\mathbf1_{O\cup(-O)}$. These data obey the label invariance, antipodal symmetry, quadratic matching, and divisibility pattern (9), and $S_Rf^{\mathrm{test}}=0$. Nevertheless

\[
\frac{\langle f^{\mathrm{test}},c^{\mathrm{test}}\rangle}{9}=2\not\equiv0\pmod3.
\tag{16}
\]

These test vectors are not asserted to be theta vectors or modular forms. They show exactly that the elementary orbit/norm constraints do not supply the extra factor three. The invertibility statement (15) is integral, while the actual example (6)–(8) independently refutes division by nine for the uncorrected neighbor. Neither statement excludes a further identity using the full actual theta series, their modular transformation laws, or additional integral Hermitian geometry. That is the remaining research question.

## Review

The author derived and read back the complete note, including the actual fixed-lattice model, every normalization in (9)–(15), and the scope of the test in (16). The [independent complete review](2026-10-07-cubic-integral-neighbor-review.md) passes all sixteen equations and the final saved scope; the author read that complete review. The supervising arithmetic reviewer independently read the entire note and the actual pure-ninth source and also passed all sixteen equations. Final author, independent, and supervisory mathematical status: **PASS**. This bounded note is frozen with the top-coefficient congruence in (14) unresolved. No canonical file or frozen predecessor proof was changed.
