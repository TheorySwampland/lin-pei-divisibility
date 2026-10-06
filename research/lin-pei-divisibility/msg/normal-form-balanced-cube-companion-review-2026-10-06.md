# Same-fixed-lattice companion review

Lacia independently audited the [cube-companion candidate](literature-balanced-cube-companion-2026-10-06.md), restricted to its equivariant discriminant isometry, actual gluing construction, and exact character comparison. The mathematical argument passes: the Hermitian reduction produces the required finite isometry, the companion retains the actual lattices $K$ and $F$ with their action, and the canonical character difference is exactly the seed-character difference divided by nine. The final theta-difference congruence remains an additional unresolved requirement.

The full entry, resumption instruction, and balanced seed assignment govern this review. The [frozen balanced reduction](../work/order-nine-balanced-quadratic.md) and [regular splitting criterion](../work/order-nine-fixed-trace.md#regular-splitting-criterion) are reused as established inputs; no old certificate is rerun. The Markdown style skill is applied. This review does not claim a global orthogonal splitting of the original regular summand.

## Finite equivariant form

Let $R=\mathbb Z_3$, let $\tau=\nu|_F$, and write $F=B(3)$ as in the frozen proof. That proof gives $B_R$ as a free $R[C_3]$ module of rank $r$ with a perfect invariant pairing. The fixed lattice satisfies $B^\tau=J(3)$ because the same underlying fixed subgroup has form $J(9)$ in $F$.

Choose a free orbit basis $e_1,\ldots,e_r$ and let $\mathcal N=1+\tau+\tau^2$. The vectors $\mathcal N e_i$ form an $R$-basis of $B_R^\tau$. For the Hermitian group-Gram matrix $H$, its augmentation satisfies

\[
\operatorname{aug}(H)_{ij}
=B_B(e_i,\mathcal N e_j)
=\frac13B_B(\mathcal N e_i,\mathcal N e_j).
\]

Thus the augmentation is a Gram matrix of $J_R$. This is a local basis statement, which is sufficient; no chosen global basis of $J$ is needed.

Reduce modulo three and put $A=\mathbb F_3[C_3]$, with involution $z\mapsto z^{-1}$ and maximal ideal $\mathfrak m=(z-1)$. The augmentation form is nonsingular and its determinant is a square, since $J$ is unimodular. Hence it is isometric to the identity form over $\mathbb F_3$. One can see this directly by diagonalizing: the number of diagonal entries $-1$ is even, and $\operatorname{diag}(-1,-1)$ is isometric to $\operatorname{diag}(1,1)$ over $\mathbb F_3$.

After the constant basis change, write $H=I+T$ with all entries of $T$ in $\mathfrak m$. Because $\mathfrak m^3=0$, every entry of the matrix $T^3$ vanishes. The binomial identity with the identity matrix then gives

\[
H^3=(I+T)^3=I.
\]

This step does not assert that arbitrary matrices commute: only $I$ and $T$ enter the binomial expansion. Since $H^*=H$, the $A$-linear basis change $P=H$ satisfies

\[
P^*HP=H^*HH=H^3=I.
\]

It is invertible, with inverse $H^2$. Therefore the ordinary reduced bilinear form is equivariantly the coefficient pairing on $A^r$. In the basis $1,z,z^2$ this pairing is the ordinary dot product, and $z$ cyclically permutes the three basis elements in each summand.

The displayed congruence uses the pairing convention $f^*Hg$. If one retains the frozen group-Gram coordinate convention $f^{\mathsf T}H\bar g$, the corresponding column basis matrix is $P=\bar H$, giving $P^{\mathsf T}H\bar P=H^3=I$. This is a convention clarification, not an obstruction to the finite isometry.

The quadratic sign also agrees. Identify $A_F=F^*/F$ with $B/3B$ by $x\mapsto x/3$. Then

\[
q_F(x)=Q_B(x)/3\pmod{\mathbb Z}.
\]

The reduced quadratic numerator is one half of the reduced bilinear norm. After changing sign, its coefficient is $-1/2=1$ in $\mathbb F_3$. This matches the discriminant generator of $A_2$, whose quadratic value is $1/3$. Thus there is an equivariant isometry

\[
(A_F,-q_F,\tau)
\cong (A_{A_2^{3r}},q_{A_2^{3r}},\text{$r$ three-cycles}).
\]

The statement is vacuous and valid when $r=0$.

## Actual gluing

On each triple of $A_2$ factors, the map $(x_0,x_1,x_2)\mapsto(cx_2,x_0,x_1)$ has characteristic polynomial $\Phi_9$. The Coxeter element $c$ acts trivially on $A_2^*/A_2$, so the discriminant action is exactly the required three-cycle. The already constructed rank-24 lattice $N(E_6^4)$ is unimodular and has the pure $\Phi_9^4$ action. Therefore

\[
C_{\mathrm a}=A_2^{3r}\perp N^c
\]

has characteristic polynomial $\Phi_9^{r+4c}=\Phi_9^t$, and its complete discriminant form with action is the right-hand side of the displayed isometry.

The graph of the resulting equivariant anti-isometry is a maximal isotropic subgroup of $A_F\oplus A_{C_{\mathrm a}}$. Its corresponding overlattice is even and unimodular: both discriminant groups have order $3^{3r}$, and the graph has that same order. Positivity follows from the positive definite rational orthogonal sum. Equivariance makes the specified isometry preserve the actual graph and hence the actual lattice.

Both embeddings are primitive. For example, if a vector of the overlattice lies in $F_{\mathbb Q}$, its $C_{\mathrm a}$ discriminant coordinate is zero; the graph condition forces its $F$ discriminant coordinate to be zero as well. Hence its intersection with $F_{\mathbb Q}$ is exactly $F$.

On the rational space, the cube fixes all of $F$ and no nonzero vector of $C_{\mathrm a}$. Primitivity therefore gives

\[
L_{\mathrm a}^{\nu_{\mathrm a}^3}=F,
\qquad
L_{\mathrm a}^{\nu_{\mathrm a}}=F^\tau=K.
\]

These are equalities of the embedded actual lattices, and the action on $F$ is the original $\tau$. Since $c>0$, the isometry has exact order nine even in the boundary case $r=0$.

The standard lift is type zero because its unshifted conformal minimum depends only on the unchanged rational profile. Its twisted momentum cosets contain zero. The nonidentity powers have positive moving oscillator energy, so the actual canonical orbifold exists under the same frozen cyclic-orbifold input. For the original automorphism, the frozen shift-removal argument first identifies its orbifold character with that of the standard lift; the comparison does not assume an unproved disappearance of an original shift.

This type-zero assertion concerns the complete companion action. It does not require the action on each separate $N(E_6^4)$ factor to be type zero or form a separate holomorphic orbifold.

Since $N^c$ has zero discriminant group, no part of the graph couples to it. Consequently it splits off globally, leaving an actual positive even unimodular lattice $L_{\mathrm{reg}}$ of rank $9r=72a$. The resulting character factorization is exact:

\[
P_{L_{\mathrm a}}(j)
=P_{L_{\mathrm{reg}}}(j)(j-432)^c.
\]

Here $c\ge1$ and $432=16\cdot27$, so $27\mid P_{L_{\mathrm a}}(0)$. The frozen balanced theorem then proves $24\mid\dim(W_{\mathrm a})_n$. This conclusion also holds when $3\mid n$; the frozen theorem states its stronger factor-24 equivalence for every balanced input.

## Exact canonical comparison

For an odd-order standard lift, the phase on a fixed momentum of any power is trivial. For primitive powers this follows from the standard lift on $K$; for the cube powers the phases are signs and the operator has odd order. Thus no additional fixed-lattice character enters the ordinary twining functions.

In the balanced profile, their two formulas are

\[
T_{01}=\Theta_K\frac{\eta(3\tau)^{t-r}}{\eta(9\tau)^t},
\qquad
T_{03}=\Theta_F\frac{\eta(\tau)^{3(t-r)}}{\eta(3\tau)^{3t}}.
\]

All six primitive powers have the first function and both nonidentity cube powers have the second. The actual equality of $K$, $F$, and the profile therefore proves equality of these functions for the original lattice and the companion.

The nonzero label pairs in $(\mathbb Z/9)^2$ form exactly two $\mathrm{SL}_2(\mathbb Z)$ orbits, distinguished by $\gcd(i,j,9)=1$ or $3$, with representatives $(0,1)$ and $(0,3)$. Type-zero canonical modular covariance has no residual phase at central charge $24n$. Applying the same modular transformation to the equal representative functions therefore gives equality at every nonzero pair. The zero pair is the ordinary seed character.

Canonical projection averages all nine insertions in each of the nine twisted sectors. Accordingly

\[
Z_W=\frac19\sum_{i,j\bmod9}T_{ij},
\qquad
Z_W-Z_{W_{\mathrm a}}
=\frac{P_L(j)-P_{L_{\mathrm a}}(j)}9.
\]

Both actual holomorphic orbifold characters belong to $\mathbb Z[j]$. Hence every coefficient of $P_L-P_{L_{\mathrm a}}$ is divisible by nine. This is the exact integrality consequence; it supplies no further factor of three by itself.

## Remaining condition

The frozen theorem gives $24\mid\dim W_n$ if and only if $27\mid P_L(0)$. Since the companion has $27\mid P_{L_{\mathrm a}}(0)$, the original factor-three question is equivalent to

\[
27\mid P_L(0)-P_{L_{\mathrm a}}(0).
\]

The construction and the character identity establish an actual companion for every input under the stated hypotheses, but they leave this theta-difference congruence open. No invariance modulo 27 under the gluing change is inferred from the finite discriminant isometry, the common fixed lattices, or the common local module.

The [finite discriminant review](rank120-cube-companion-discriminant-review-2026-10-06.md) passes the augmentation, Hermitian normalization, and quadratic sign, with the coordinate-convention clarification recorded above. Its additional independent finite-form reader agrees. The [actual gluing and character review](triple-leech-balanced-cube-companion-review-2026-10-06.md) passes the graph completion, exact fixed lattices, type zero, canonical orbit comparison, and companion divisor, conditional only on the finite isometry now independently established.

Final whole-candidate review status: **PASS**, with all focused checks complete. The review is frozen. No old certificate was rerun, and the modulo-27 theta-difference requirement remains explicitly open.
