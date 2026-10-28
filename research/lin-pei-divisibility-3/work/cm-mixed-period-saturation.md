# An exact mixed CM cap and its remaining residue

The first resonant mixed channel of an actual weight-four primary vanishes before any Gram inverse is applied. Its full torus two-point function against an arbitrary current is identically zero at the equianharmonic point. There is also an integral reduction of every weight-four/current cap to three current-descendant channels, retaining the original physical dual.

This ninth-batch calculation uses the [primal multipoint extension](wild-evaluated-obstruction.md#integral-evaluation-of-every-primal-collision-block), the original marked cover and node coordinates, and the full finite sphere source. The [entry](../ENTRY.md) was reread in full. No unitarity, perfect pairing, primary-map surjectivity, or integral primary decomposition is assumed. The universal Lin–Pei assertion remains open.

## The exact mixed slot

Let \(R\) be the retained DVR above three, \(S\) the actual conformal seed, and \(B\) the normalized invariant form. For an integral true-primary state \(b\in S_4\), the resonant generator slot is
\[
Q(b,2;\varphi),\qquad
\varphi\in S_1^\vee=\operatorname{Hom}_R(S_1,R).
\tag{1}
\]
Choose a basis \(e_1,\ldots,e_d\) of \(S_1\), and put
\[
\Gamma_1=(B(e_i,e_j))_{i,j},\qquad
a_\varphi=\sum_i(\Gamma_1^{-1}\varphi)_i e_i\in V_1.
\tag{2}
\]
The vector \(a_\varphi\) is the original physical-dual current. It is not assumed to lie in \(S_1\).

The finite fused row has the form
\[
\left(
\epsilon_{\mathrm{CM}}(c_k(b,e_1)),\ldots,
\epsilon_{\mathrm{CM}}(c_k(b,e_d))
\right)\Gamma_1^{-1}\varphi,
\tag{3}
\]
where \(c_k\) is the complete coordinate-corrected OPE coefficient. The task is to evaluate this row with its original dual, rather than replace \(\Gamma_1^{-1}\) by an integral matrix.

## Full two-point vanishing

**Mixed-cap theorem.** For every strongly rational holomorphic complex VOA of central charge \(24n\), every true Virasoro-primary \(b\in V_4\), and every \(a\in V_1\), the actual flat-coordinate torus two-point function satisfies
\[
\boxed{F_{a,b}(\rho,z)=0}
\tag{4}
\]
as a meromorphic function of the insertion separation. No arithmetic membership of \(a\) is required.

Use the ordinary geometric square-bracket VOA over the fraction field. Both \(a\) and \(b\) are primary for that VOA, of weights one and four. The actual OPE is
\[
F_{a,b}(\tau,z)
=\sum_{j\in\mathbb Z}Z_V(a[j]b,\tau)\,z^{-j-1}.
\tag{5}
\]
The analytic convergence, ellipticity, and OPE identities are the ordinary vacuum-field case of [Huang, arXiv:math/0303049v4](https://arxiv.org/abs/math/0303049v4), and are also recorded in [Mason–Tuite, Theorem 5.7 and equations (196)–(197)](https://library.slmath.org/books/Book57/files/40mason.pdf).

For a square-bracket homogeneous state \(v\in V_{[k]}\), holomorphic genus-one modularity makes \(Z_V(v,\tau)\) a scalar weakly holomorphic modular form of weight \(k\), with trivial multiplier when \(c=24n\). This applies to arbitrary square-bracket homogeneous states; primary status of the fused state is unnecessary. See [Mason–Tuite, Theorem 9.3](https://library.slmath.org/books/Book57/files/40mason.pdf).

For \(j=0,1,2,3\), the state \(a[j]b\) has weight \(4-j\). None of the weights \(1,2,3,4\) admits a nonzero value at \(\rho\): odd weights vanish by the central involution, and weights two and four vanish under the order-three elliptic stabilizer. Hence
\[
Z_V(a[j]b,\rho)=0\qquad(0\le j\le3).
\tag{6}
\]
The possible remaining vacuum coefficient is also zero. Since \(a[3]b\in V_{[1]}\), strong CFT type gives \(L[1]a[3]b=0\). Current primarity and primary status of \(b\) give
\[
0=L[1]a[3]b=-3a[4]b,
\]
so \(a[4]b=0\) over the original characteristic-zero VOA. Higher \(j\) have negative weight and vanish. This removes every polar term in (5), without an integral division by three.

The resulting function of \(z\) is holomorphic on the compact elliptic curve and therefore constant. Its Laurent constant is \(Z_V(a[-1]b,\rho)\), where \(a[-1]b\) has square-bracket weight five. That one-point function is zero by modularity. This proves (4).

## Original Gram denominator and coordinate transport

Both external states in (4) are primary, so changing either local coordinate multiplies its value by the corresponding tangent factor. The zero survives every retained original attachment frame, including \(q=2u^3Y\), even though that coordinate change is not integral. The central determinant and cap multiplier do not change zero.

Consequently every coefficient in the good-coordinate OPE is zero. For every retained Laurent or Hasse index \(k\), the row preceding \(\Gamma_1^{-1}\) in (3) is zero, and the actual mixed evaluation is
\[
\boxed{0\cdot\Gamma_1^{-1}\varphi=0.}
\tag{7}
\]
No denominator is cleared, canceled, or replaced by a unit. Equation (7) holds for the original physical dual of every conformal order.

The entire meromorphic function is zero, so multiplication by an allowed polar kernel, extraction of a diagonal coefficient, a residue at a cubic torsion section, and position/Hasse differentiation preserve this zero. The full collective pole divisor remains when sections collide.

This statement does not authorize differentiating in the elliptic modulus and declaring the result zero at \(\rho\). A modular derivative of a function vanishing at a single CM point can be nonzero. Negative Virasoro descendants such as \(L_{-2}^2b\) retain their additional Ward and endpoint terms.

## Integral reduction of the full weight-four mixed cap

Define three actual integral descendant maps on \(S_1\) and three positive-mode maps \(S_4\to S_1\):
\[
\begin{aligned}
D_1x&=L_{-3}x,&
D_2x&=L_{-2}L_{-1}x,&
D_3x&=T^{[3]}x,\\
P_1&=L_3,&P_2&=L_1L_2,&P_3&=L_1^{[3]}.
\end{aligned}
\tag{8}
\]
Both divided operators are part of the retained full Hasse and positive-coordinate action.

The actual Virasoro commutators give
\[
(P_iD_j)_{i,j}
=M=
\begin{pmatrix}
48n+6&10&4\\
10&24n+16&8\\
4&8&4
\end{pmatrix},
\qquad
\boxed{\det M=16(12n+1)(24n-1)\in R^\times.}
\tag{9}
\]
For example, \(L_3L_{-3}x=(6+48n)x\), and \(P_3D_3=4\) retains both divided translation factors. Omitting those factors would introduce an artificial power of three.

For every actual \(g\in S_4\), put
\[
\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix}
=M^{-1}
\begin{pmatrix}L_3g\\L_1L_2g\\L_1^{[3]}g\end{pmatrix}
\in S_1^{\oplus3},
\qquad
\Pi_{\mathrm{cur}}g=\sum_iD_ix_i.
\tag{10}
\]
This is an integral projection onto the current-descendant summand. It uses no inverse of the current Gram matrix.

Over \(K\), the remaining weight-four summands are primary weight four, translations of primary weight three, Virasoro descendants of primary weight two, and vacuum Virasoro descendants. This finite decomposition follows by successively splitting the nondegenerate low-weight descendant Gram blocks; their scalar determinants are nonzero for \(c=24n>0\). No integral splitting of those other summands is required.

Each remaining summand has zero current two-point block at CM. The weight-three primary case follows by the same pole-and-constant argument as (4), and its position descendants preserve the zero. For a weight-two primary \(c\), there is the stronger identity
\[
\boxed{F_{a,c}(\tau,z)=0\quad\text{for every }\tau.}
\tag{11}
\]
The possible \(a[0]c\) trace is a current zero-mode commutator, \(a[1]c\) is a current with zero trace, the vacuum coefficient vanishes, and the constant has odd weight three. The full Virasoro Ward identity therefore kills every Virasoro descendant of \(c\), including \(L_{-2}c\), with all outgoing-current contacts retained. The same Ward argument starts from the identically zero current one-point function for the vacuum Virasoro summand.

It follows that the full mixed CM cap has the actual reduction
\[
\boxed{
F_{a_\varphi,g}(\rho,z)
=\sum_{i=1}^3F_{a_\varphi,D_ix_i}(\rho,z),
\qquad x_i\in S_1.
}
\tag{12}
\]
The retained physical pairing is
\[
\kappa(a_\varphi,x_i)=-B(a_\varphi,x_i)=-\varphi(x_i).
\tag{13}
\]
This is a contraction through the original Gram inverse, not a perfect-pairing premise.

## The remaining scalar and an evaluated saturation

The coordinate-fixed calculation in [the full mixed collision comparison](mixed-chiral-collision-evaluation.md#exact-global-mixed-block) gives an explicit form of (12). Write
\[
A_g=L_1^{[3]}g,\qquad C_g=L_1L_2g,
\qquad a=P_V(0).
\]
In its retained translated good frames, with the \(B\)-current convention of (2), the full block is
\[
F_{\mathrm{CM}}(a_\varphi(P),g(O))
=aY\left(X\varphi(A_g)
-\frac{\varphi(A_g+C_g)}{\beta}\right).
\tag{16}
\]
The [original resonant OPE residue](mixed-chiral-collision-evaluation.md#the-original-resonant-residue), including its differential and state-frame correction, is
\[
\boxed{
\epsilon_{\mathrm{CM}}(g_2a_\varphi)
=-\frac a\beta\,\varphi(C_g-2A_g).
}
\tag{17}
\]
The coefficient of an unframed scalar Laurent series is not substituted for (17).

Equations (9), (16), and (17) give the exact three rows:

| \(g\) | Full good-coordinate block | Original \(j=2\) residue |
| --- | --- | --- |
| \(L_{-3}x\) | \(aY(4X-14/\beta)\varphi(x)\) | \(-2a\varphi(x)/\beta\) |
| \(L_{-2}L_{-1}x\) | \(aY(8X+8\beta(n+1))\varphi(x)\) | \(8n\beta a\varphi(x)\) |
| \(T^{[3]}x\) | \(aY(4X+4\beta)\varphi(x)\) | \(0\) |

The last two blocks and their good-coordinate jets are integral after contraction with the original physical dual. This is an evaluated saturation of actual mixed caps. The first block retains its literal \(1/\beta\) term. Extra polar kernels and the original node tangent factors remain separate operations; the table does not remove their denominators.

There is also a collective saturation for products of these blocks. The [complete CM orbit calculation](ternary-resonant-return.md#complete-mixed-cm-orbit) retains both the zero jet and the first derivative:
\[
\operatorname{Tr}_{\mathrm{orb}}(F_1F_2F_3)
=a^3Y^3\left(3Y^2\prod_i u_i+
\frac{\prod_i u_i+\prod_i w_i}{\beta}\right),
\]
\[
\operatorname{Tr}_{\mathrm{orb}}
\partial_\eta(F_1F_2F_3)
=-a^3Y^2(11Y^2-\beta)
\sum_i u_i\prod_{j\ne i}w_j,
\tag{18}
\]
where \(u_i=\varphi_i(A_{g_i})\), \(w_i=\varphi_i(C_{g_i})\). The derivative trace is integral, but a simple-pole or differential-frame contact can still use the fractional zero jet. This is a good-CM orbit identity, not an identification with separately expanded Tate \(\mu_3\) discs.

## An actual integral primitive for the current-descendant slot

The nonzero first residue in the table is an individual face. Its finite sphere source has an explicit integral primitive with all endpoints retained.

Fix \(x\in S_1\), \(\varphi\in S_1^\vee\), and let \(\varphi_0\) be the vacuum dual. Put
\[
J=Q(\omega,0;\varphi\circ x_0),\qquad
r=\varphi(x),\qquad
q_\omega=Q(\omega,1;\varphi_0).
\]
Use the complete raw two-current source of [the finite sphere presentation](holomorphic-cycle-period.md#reducing-the-inserted-state-to-strong-generators). Define
\[
\begin{aligned}
\mathcal A&=x\otimes\omega\otimes\varphi\otimes\mathbf1,\\
\mathcal B&=z_2^2\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1,\\
\mathcal C_1&=\frac{z_2^2}{z_1-z_2}
\,T\omega\otimes x\otimes\varphi\otimes\mathbf1,\\
\mathcal C_2&=\frac{z_2^2}{z_1-z_2}
\,\omega\otimes Tx\otimes\varphi\otimes\mathbf1.
\end{aligned}
\tag{19}
\]
The constant-kernel boundary is \(d_2\mathcal A=J\): \(x_0\omega=0\), both vacuum-zero contacts vanish, and \(\varphi\circ T\) vanishes on \(S_0\). The retained translation row gives \(d_2\mathcal B=2q_\omega\).

The full strong-word collision identity, together with the exact Hasse relation, gives
\[
\begin{aligned}
d_2\mathcal C_1
&=-Q(L_{-3}x,2;\varphi)-J-2r q_\omega,\\
d_2\mathcal C_2
&=-Q(L_{-2}Tx,2;\varphi)-J.
\end{aligned}
\tag{20}
\]
For the first line, the two nonzero endpoint terms are
\[
Q(T\omega,1;\varphi x_0)=-J,\qquad
Q(T\omega,2;\varphi x_{-1})=-2r q_\omega.
\]
For the second line, \((Tx)_1=-x_0\) and \((Tx)_0=0\). All omitted terms have negative literal-dual grade and are zero, rather than discarded.

Consequently the actual integral primitives are
\[
\boxed{
\begin{aligned}
Q(L_{-3}x,2;\varphi)
&=d_2(-\mathcal C_1-\mathcal A-r\mathcal B),\\
Q(L_{-2}Tx,2;\varphi)
&=d_2(-\mathcal C_2-\mathcal A),\\
Q(T^{[3]}x,2;\varphi)&=0.
\end{aligned}}
\tag{21}
\]
The last equality is \(\binom23=0\) in the full Hasse relation. No division by two or three occurs in (21).

The integral projection (10) therefore replaces every weight-four resonant sphere slot by a CM-zero complement and explicit actual boundaries. The established cyclic boundary homotopy annihilates the corresponding sphere-period variations with their original normalization.

This does not set the isolated scalar \(-2a\varphi(x)/\beta\) to zero. A nonconstant global kernel does not commute with \(d_2\): its diagonal, marking, and node residue commutator must be applied to the concrete primitives (19)–(21). Their surviving endpoint contacts are exactly the additional terms needed to compare this source relation with the fixed marked obstruction.

## The critical primary functional is a different cap

The [actual divided-descendant calculation](cm-primary-evaluation-ideal.md) gives, for \(F_b=c_4G_b\),
\[
\epsilon_{\mathrm{CM}}\!\left(\frac{L_{-2}^4b}{3}\right)
\equiv2nG_b(E,\eta)\pmod{3R},
\]
with an integral value on every actual integral primary \(b\). This critical trace cap and the dual-grade-one sphere cap (1) are different source maps.

The complementary [critical-primary cap calculation](cm-critical-primary-cap.md) supplies an exact bridge to the critical-grade trace. Write
\[
Z_b=c_4P_b(j),\qquad
P_b(j)=\sum_{m=0}^{n-1}p_m(b)j^m.
\]
The fixed integers \(C_m=\frac13\operatorname{CT}(c_4j^m)\) give
\[
G_b(E,\eta)
=16^n\left(
\operatorname{Tr}_{V_n}o(b)
-3\sum_{m=1}^{n-1}C_mp_m(b)
\right).
\tag{14}
\]
Consequently the evaluated divided descendant obeys
\[
\boxed{
\epsilon_{\mathrm{CM}}\!\left(\frac{L_{-2}^4b}{3}\right)
\equiv2n\operatorname{Tr}_{V_n}o(b)
=2nB(t_4,b)\pmod{3R}.
}
\tag{15}
\]
Here \(t_4\) is the primary component of the complete physical weight-four trace state. The companion note retains both divided-\(L_1\) coevaluation corrections, the vacuum Gram denominators, and the lower-grade primary-weight-two descendant.

Equation (15) is an equality of integral functionals on the primal primary lattice. Its physical representing vector \(t_4\) lies in the dual of that lattice. Substituting \(b=t_4\), or closing a second physical leg, is still an additional unproved step.

The remaining universal problem is to control the current-descendant scalars in (12), the higher physical-dual grades, and their complete kernel/coordinate transport, or construct a full holomorphic relation sending their evaluated sum to \([8nP_V(0)]\).
