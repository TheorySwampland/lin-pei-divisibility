# Arithmetic review of the balanced residue continuation

The full [entry](../ENTRY.md), [fixed problem](../input/problem.md), and current research status govern this bounded continuation. Lacia applies the Markdown style skill and records a complete supervisory mathematical review of the five new arguments below. Every saved argument was read in full, including its numbered equations, actual-lattice hypotheses, and limitation. Their existing independent reviews were also read in full. The verdict is **PASS** throughout.

The missing universal condition remains unproved. The new results establish exact limitations of proposed methods and two equivalent conditions on actual data; none constructs an actual counterexample to the Lin–Pei conjecture. No frozen Pauli proof, finite certificate, predecessor shell inventory, canonical result, or status file was changed or rerun for this review.

## Actual input

The frozen [balanced neighbor](../work/order-nine-balanced-neighbor.md), [quadratic reduction](../work/order-nine-balanced-quadratic.md), and [shell criterion](../work/order-nine-balanced-shell.md) were read in full. The relevant companion is the actual [cube-fixed companion](../work/order-nine-cube-companion.md). The parameters are

\[
r=8a>0,\qquad t=r+4c,\qquad n=3a+c,\qquad c>0,\qquad c\equiv a\pmod3,
\]

and this review concerns \(3\nmid n\). The companion shares the embedded cube-fixed lattice \(F\) and its action with \(L\), so

\[
H=\frac{\Theta_L-\Theta_{L_{\mathrm a}}}{9}
=\sum_{i=1}^n h_iE_4^{3(n-i)}\Delta^i\in S_{12n}(\mathbb Z),
\qquad
h_n=\frac{P_L(0)-P_{L_{\mathrm a}}(0)}9.
\]

Since \(27\mid P_{L_{\mathrm a}}(0)\), the target is exactly \(h_n\equiv0\pmod3\). The diagonal neighbor \(M_R\) is a different actual lattice. Its character constant vanishes, but its cube-fixed lattice is \(F_R\), so it cannot replace the companion in the integral divided difference.

## Integral neighbor comparison

The complete sixteen-equation [comparison note](2026-10-07-dyadic-order-nine-integral-neighbor-comparison.md) and its [independent review](2026-10-07-cubic-integral-neighbor-review.md) pass. Lacia also read the frozen [pure-ninth construction](../work/order-nine-pure-ninth.md) supplying the actual example.

The order-nine orbit decomposition gives exactly

\[
\Theta_L-\Theta_{M_R}=\Theta_F-\Theta_{F_R}+9(U_L-U_{M_R}).
\]

For the actual rank-168 example \(L=E_8^9\perp C^2\), the new fixed-lattice calculation is
\(F_R=E_8\perp\sqrt3(E_8\otimes A_2)^*\). Orthogonal projection gives the second factor's squared norm as \(\sum_{i<j}\|x_i-x_j\|^2\), with minimum four. Thus \(F_R\) has 240 roots, while \(L\) has 2160. All other neighbor roots occur in nine-element orbits, proving that the coefficient of \(q\) in \(\Theta_L-\Theta_{M_R}\) is three modulo nine. This is an actual sharp failure of coefficientwise division by nine, without a new shell enumeration.

For the true companion, the pure ninth-cyclotomic moving actions give the exact integral norm lift \(c-c_{\mathrm a}=3(1+\tau+\tau^2)z\). Fixed labels require divisibility by nine, and three-element label orbits require divisibility by three; these are precisely the norm-image conditions. The zero-vector contributions cancel. Since the fixed theta vector \(f\) is invariant, the scalar quotient is \(\langle f,z\rangle\), independently of the chosen lift.

The actual graph formula uses the integral operator \(S_R=3^rP_R\), with no omitted averaging factor. Its square is \(3^rS_R\), and the corrected divided neighbor comparison is \(\langle(1-S_R)f,z\rangle\), with the same target top coefficient. The identity

\[
(1-S_R)^{-1}=1+\frac{S_R}{1-3^r}
\]

is valid on every preserved three-adic lattice, including an appropriate coefficient extension for the Weil phases. It need not preserve an uncompleted integer lattice. Thus this correction cannot force a factor three by annihilating integral finite-module directions. The six-label witness satisfies the stated orbit, sign, and quadratic-support conditions and has divided pairing two. Its limitation to finite coefficient data is explicit and correct.

## Divided Hecke condition

The complete nineteen-equation [Hecke note](2026-10-07-balanced-divided-hecke-gate.md) and its [independent review](2026-10-07-balanced-divided-hecke-review.md) pass. The normalization of the [Jacobi identity in Garvan's thesis, printed page 95](https://qseries.org/fgarvan/masters-thesis/msc-ch5.PDF) was checked directly. All subsequent identities follow by symbolic extraction for every exponent.

The Serre derivative kills \(\Delta^n\) exactly. Modulo three, its joint kernel with \(U_3\) contains the entire relevant coefficient block \(\Delta^i\), \(i\equiv n\pmod3\). The divided formulas retain information that these ordinary operators lose:

\[
\frac{U_3(E_4^{3b}\Delta^{3k+1})}{9}\equiv\Delta^{k+1},
\qquad
\frac{U_3(E_4^{3b}\Delta^{3k+2})}{3}\equiv-\Delta^{k+1}\pmod3.
\]

The Jacobi dissection selects the binomial indices two and one, respectively. The Eisenstein factor is retained through division: \(E_4^{3b}\equiv1+18b\sum\sigma_1(m)q^m\pmod{27}\), and divisor pairing gives \(\sigma_1(3m+2)\equiv0\pmod3\). This proves the first correction vanishes after division by nine; the second already vanishes after division by three. No unjustified substitution modulo nine is used.

The projections \(\Pi_1,\Pi_2\) are exact projections on the specified integral modular-form basis, not Fourier residue projections. Therefore \(G_1=T_3\Pi_1H/9\) and \(G_2=T_3\Pi_2H/3\) are integral level-one cusp forms. If \(\alpha\equiv n\pmod3\) and \(d=\lceil n/3\rceil\), their displayed reductions prove

\[
h_n\equiv0\pmod3
\quad\Longleftrightarrow\quad
\deg_{\overline\Delta}\overline{G_\alpha}\le d-1.
\]

The formulas are valid for arbitrary integral input forms. A proof of this degree drop for the actual theta difference remains necessary.

## Higher-genus restriction

The complete fifteen-equation [higher-genus note](../work/order-nine-higher-genus-witt-boundary.md) and its [independent review](2026-10-07-beta-higher-genus-witt-review.md) pass. The common \(F\) cancels every short tuple orbit, proving actual integrality of \(H_g=(\Theta_L^{(g)}-\Theta_{L_{\mathrm a}}^{(g)})/9\) for every genus. The Siegel boundary and block restriction have exactly the stated factor nine.

The theta-constant normalization was checked directly against [Xu, Section 1 and Section 2](https://arxiv.org/html/math/0003200#S1), accounting for the source's discriminant convention. Algebraic specialization at \(E_4=0\) gives the exact all-rank identity \(P_{D_{24n}^+}(0)=3\cdot2^{8n-1}\). The actual genus-\(g\) theta series therefore places \(3^g\mathbb Z_{(3)}\) in the scalar image. On the other hand, for arbitrary \(\eta\) and \(p_{\mathrm a}\in27\mathbb Z_{(3)}\),

\[
\frac{(p_{\mathrm a}+9\eta)^g-p_{\mathrm a}^g}{9}
\in3^{2g-2}\mathbb Z_{(3)}\subset3^g\mathbb Z_{(3)}
\qquad(g\ge2).
\]

Thus all the separate highest-\(\Delta\) scalar image tests, even taken together, allow every residual coefficient. The argument does not construct a compatible arbitrary family in all genera or test all mixed restrictions.

The complete fourteen-equation [full genus-two image](../work/order-nine-genus-two-witt-image.md) and its [independent supervising review](2026-10-07-square-genus-two-witt-review.md) also pass. Lacia read the frozen [genus-two arithmetic note](../work/genus-two-arithmetic.md) and reopened both primary normalizations: [Kikuta, Theorem 2.2](https://arxiv.org/pdf/1903.12036#page=6), for the integral generators, and [Kikuta–Takemori, Section 4.3](https://arxiv.org/html/1508.01610#S4.SS3), for their Witt images.

With \(R=\mathbb Z_{(3)}\), \(A=E_4^3\), and \(X=A\otimes A\), \(Y=A\otimes\Delta+\Delta\otimes A\), \(Z=\Delta\otimes\Delta\), the exact image is

\[
W(M_{12n}(\mathrm{Sp}_4(\mathbb Z))_R)
=\{F\in R[X,Y,Z]_n:\overline F(0,Y,Z)\in\mathbb F_3[Y,Z^3]\}.
\]

The tensor identification is integral; the generator weights prove necessity; the seven explicit lifts prove sufficiency. The cokernel is exactly \((R/3R)^{n-\lfloor n/3\rfloor}\), with no hidden higher power of three. The actual companion's reduction has only indices \(9j\le3a<n\). That support makes \(h\otimes f_{\mathrm a}+f_{\mathrm a}\otimes h+9h\otimes h\) lie in the image for every integral cusp form \(h\), with the required Siegel boundary forced by taking a constant term. This checks every mixed Witt coefficient, not only the top scalar.

The two separate lifts for \(h=\Delta^n\) lie over \(\mathbb Z[1/2]\). A common power of two \(M\), chosen divisible by eight, makes \(MU_1+M^2U_2\) fully integral. Its elliptic character is \(Z_{L_{\mathrm a}}+9M\): it preserves nonnegative character coefficients and the divisor 24, while its divided target is the unit \(M\pmod3\). The genus-two form is congruent to the actual companion modulo nine and satisfies both boundaries. This remains a modular model; actual theta realization, nonnegative genus-two representation counts, and compatible higher-genus realization are not claimed.

## Harmonic condition

The complete seventeen-equation [tuple and harmonic note](2026-10-07-glue-tuple-harmonic-review.md) passes independently. The harmonic-theta weight shift was checked directly in [Nebe, Section 2.3](https://www.math.rwth-aachen.de/~nebe/papers/waall.pdf). The subsequent trace, orbit-division, and constant-term computations were checked from their definitions.

The actual rank-96 example \(E_8^9\perp N(E_6^4)\) gives a free-orbit mixed second moment of 36, so a separate pair of free orbits does not supply the additional factor three. The note correctly makes no claim that this is a nonzero companion difference or that complete-shell cancellation is impossible.

Let \(B_s\) be the divided actual theta difference weighted by \((x,\nu^s x)\), and write \(\ell(A)=\operatorname{CT}(A/\Delta^n)\). The primitive traces vanish, while \(\operatorname{tr}\nu^3=-12c\). Therefore \(B_1,B_2,B_4\), and \(2nB_3+2cDH\), are integral cusp forms of weight \(12n+2\). Every basis form of that weight becomes \(-Dj\) times a polynomial after division by \(\Delta^n\), proving the exact constant-term identities. As \(n,c\) are units modulo three, the new actual weighted criterion is

\[
\ell(B_3)\equiv-c h_n\pmod3.
\]

The normalization \((1+\nu+\cdots+\nu^8)L=K\), followed by division by three into the embedded \(J\), gives the projection norm identity without a denominator. Its weighted series \(A_J=DH+B_1+B_2+B_3+B_4\) has
\(\ell(A_J)\equiv(n-c)h_n=3a h_n=0\pmod3\). This automatic cancellation does not prove vanishing of \(\ell(B_3)\). The weighted criterion remains equivalent to the open top-coefficient condition.

## Review boundary

All five arguments and all four separate saved reviews pass as written. The final normalization \(8\mid M\), the explicit definition \(P_M=f_M/\Delta^n\), and the restriction of the inverse operator to three-adic lattices were included in the complete reads. Lacia read back this complete review after saving.

The bounded continuation has two exact actual-data targets: the divided-Hecke degree drop and the harmonic weighted count. The neighbor normalization, elementary norm data, every separate scalar higher-genus image test, and the entire genus-two Witt-image test do not by themselves supply the missing factor three. Additional actual theta, inner-product, or integral Hermitian information remains available. No universal divisibility theorem or counterexample is promoted by this batch.
