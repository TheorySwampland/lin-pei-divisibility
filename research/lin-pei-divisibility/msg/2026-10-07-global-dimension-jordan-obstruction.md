# Global dimension does not determine the elliptic Jordan type

Date: 2026-10-07. This bounded gate follows the [entry](../ENTRY.md) and [fixed problem](../input/problem.md). The Markdown style skill is applied. It tests one proposed categorical premise for extending the [Fibonacci transfer](2026-10-07-nonpointed-transfer-gate.md); no category-family sweep was performed.

**Result.** The proposed implication “global categorical dimension is a unit at three, therefore the elliptic order-three modular operator is projective or has just one nonprojective Jordan block” is false. The actual unitary modular category

\[
\mathcal C=\operatorname{Rep}(L_{\mathfrak{sl}_4}(3,0)),
\qquad\text{the WZW category }SU(4)_3,
\tag{1}
\]

has global dimension a unit at every prime above three, but its modular operator \(U=(ST)^2\), reduced at the explicit prime below, has Jordan form

\[
\boxed{U\cong J_3^{\oplus6}\oplus J_1^{\oplus2}.}
\tag{2}
\]

Here \(S,T\) are the genuine affine-character modular matrices, including the central-charge factor in \(T\), and \(J_s\) is the unipotent Jordan block of size \(s\) in characteristic three. This counterexample concerns a categorical mechanism. The VOA in (1) has central charge \(45/7\) and is not holomorphic; it is not a counterexample to Lin–Pei.

## Actual category and normalization

The simple objects are indexed by

\[
\Lambda=\{(a,b,c)\in\mathbb Z_{\ge0}^3:a+b+c\le3\},
\qquad |\Lambda|=20.
\tag{3}
\]

Use the root-length-two inner product on \(A_3\), with \(\rho^2=5\), dual Coxeter number four, and central charge \(3\cdot15/7=45/7\). The Kac–Peterson affine-character matrices are given by [Gannon, equations (2a)–(2b)](https://arxiv.org/html/q-alg/9502004v1). Thus these are modular data of the actual positive-integral-level affine VOA, not merely candidate matrices satisfying modular relations.

Put \(\zeta=e^{2\pi i/56}\). For \(\lambda=(a,b,c)\), define

\[
r_\lambda=(a+b+c,b+c,c,0),\qquad
x_\lambda=4r_\lambda-\Bigl(\sum_i(r_\lambda)_i\Bigr)(1,1,1,1)
 +(6,2,-2,-6).
\tag{4}
\]

Then \(x_\lambda=4(\lambda+\rho)\) in the standard sum-zero orthogonal coordinates. Specializing the cited formulas gives

\[
S_{\lambda\mu}=-\frac1{14\sqrt7}
 \sum_{w\in S_4}\operatorname{sgn}(w)
 \zeta^{-x_\lambda\cdot w(x_\mu)/2},
\qquad
T_{\lambda\lambda}=\zeta^{x_\lambda^2/4-35}.
\tag{5}
\]

The exponents displayed here are integers. The second formula is exactly \(e^{2\pi i(h_\lambda-c/24)}\), since \(h_\lambda=(x_\lambda^2-80)/224\) and \(c/24=15/56\). Charge conjugation acts by \((a,b,c)\mapsto(c,b,a)\), and is nontrivial. Accordingly,

\[
S^2=(ST)^3=C\ne I,\qquad U=(ST)^2,\qquad U^3=I.
\tag{6}
\]

Using \(ST\) itself as an order-three operator would be incorrect in this example. If one starts with the categorical twist \(\theta\) instead, \(T=\zeta^{-15}\theta\), so \((S\theta)^2=\zeta^{30}U\). The stipulated scalar normalization therefore returns exactly the operator in (6).

## Global dimension at three

Every twist is a 56th root of unity by (5). The fundamental label \((1,0,0)\) has conformal weight \(15/56\), so the twist order is exactly 56. The [Cauchy theorem for spherical fusion categories, Theorem 3.9](https://arxiv.org/html/1310.7050v3#S3.SS1), identifies the prime-ideal divisors of global dimension with those of the Frobenius–Schur exponent; for a modular category this exponent is the twist order. It follows that

\[
\operatorname{Dim}(\mathcal C)\text{ is a unit at every prime above }3.
\tag{7}
\]

All entries of (5) belong to \(R=\mathbb Z[\zeta,1/14]\). For example, the standard quadratic Gauss sum gives

\[
\sqrt7=\zeta^{-14}\sum_{a=1}^{6}
 \left(\frac a7\right)\zeta^{8a}.
\tag{8}
\]

Thus the reduction below uses an actual integral modular lattice at the chosen prime. No change of the simple-character basis involving a denominator divisible by three is made.

## Exact reduction

Take the prime defined by

\[
\mathfrak p=(3,f(\zeta)),\qquad
f(X)=X^6-X^4+X^3+X^2-1.
\tag{9}
\]

The polynomial \(f\) divides \(\Phi_{56}\) modulo three. Since \(\operatorname{ord}_{56}(3)=6\), this degree-six factor is irreducible, and the residue field is \(k=\mathbb F_{3^6}\). Let \(z\) denote the image of \(\zeta\). Reducing (8) gives \(\sqrt7=2\) in this field, so the prefactor \(-1/(14\sqrt7)\) is exactly two. This fixes the reduction of the genuine source formula; no sign is adjusted after computing the modular relations.

The [standalone exact verifier](2026-10-07-global-dimension-jordan-check.py) reconstructs all twenty-by-twenty matrices from (3)–(9), then proves by finite-field elimination that

\[
\operatorname{rank}_k(U-I)=12,\qquad
\operatorname{rank}_k((U-I)^2)=6.
\tag{10}
\]

It also verifies all three equalities in (6), including nontrivial charge conjugation, before computing these ranks. Since \((U-I)^3=0\), if the multiplicities of \(J_1,J_2,J_3\) are \(m_1,m_2,m_3\), then

\[
m_3=6,\qquad m_2+2m_3=12,\qquad
m_1+2m_2+3m_3=20.
\tag{11}
\]

This gives \((m_1,m_2,m_3)=(2,0,6)\), proving (2). The verifier additionally gives

\[
\begin{aligned}
\overline{S}_{00}&=2z+2z^2+z^3+2z^4+2z^5\ne0,\\
\overline{\operatorname{Dim}(\mathcal C)}
 &=\overline{S}_{00}^{-2}=1+z^2+2z^3+z^5\ne0,
\end{aligned}
\tag{12}
\]

which checks (7) locally without replacing its all-prime proof.

## Charge-conjugation check

The argument for \(\gamma=(ST)^2\) alone does not automatically account for all relations imposed by \(ST\) and charge conjugation. Here that additional check can be made within the same twenty-dimensional calculation. Writing \(H_\pm\) for the two eigenspaces of \(C\), the verifier gives

\[
\begin{array}{c|c|c|c|c}
 &\dim H_\pm&\operatorname{rank}(U-I)&\operatorname{rank}((U-I)^2)&\text{Jordan type}\\\hline
H_+&13&8&4&J_3^{\oplus4}\oplus J_1\\
H_-&7&4&2&J_3^{\oplus2}\oplus J_1.
\end{array}
\tag{13}
\]

Thus the two residual lines do have opposite charge-conjugation signs. Put \(M=ST\). Equation (6) gives

\[
M=CU^2.
\tag{14}
\]

Choose a Jordan decomposition of \(U\) separately in \(H_+\) and \(H_-\), and let \(e_+\), \(e_-\) be the projectors onto their respective residual lines. Every summand is stable under both \(C\) and \(U\), hence under \(M\). On \(E=H\otimes H\), set \(X=e_+\otimes e_-\). Although \(X(E)\) has negative eigenvalue for \(C\otimes C\), the projector \(X\), regarded as an element of \(\operatorname{End}(E)\), is fixed by conjugation with \(C\otimes C\). It also commutes with \(M\otimes M\). Finally,

\[
\operatorname{Tr}X=1,\qquad
\operatorname{Tr}(X\,\mathrm{Flip})
=\operatorname{Tr}(e_+e_-)=0.
\tag{15}
\]

In the paired-category character model, total charge conjugation is \(C_{\mathrm{tot}}=\operatorname{Ad}_{C\otimes C}\). Thus \(X\) is a \(C_{\mathrm{tot}}=+1\) trace witness: it annihilates every difference for \(\operatorname{Ad}_{M\otimes M}\), and it pairs to \(-1\) with \(t\,\mathrm{Flip}-I\) for every scalar \(t\). In particular the obstruction survives restriction to the charge-conjugation-even part of the actual character model. The sign of the image of a projector is not its sign as an endomorphism under conjugation.

## Consequence and boundary

The [cyclic Jordan criterion](cyclic-jordan-transfer-criterion-2026-10-07.md) shows that two nonprojective summands already prevent every scalar certificate of the form

\[
t\,\mathrm{Flip}-I\in
\operatorname{im}\bigl(\operatorname{Ad}_{U\otimes U}-I\bigr),
\qquad t\in k.
\tag{16}
\]

Indeed, an invariant projector onto one ordered tensor product of the two surviving \(J_1\) summands pairs nontrivially with \(I\) and trivially with \(\mathrm{Flip}\). It annihilates every conjugation difference. Equations (13)–(15) additionally exclude the corresponding \(ST\) row certificate for every scalar, even after imposing \(C_{\mathrm{tot}}=+1\). Both conclusions concern these specified modular-row certificates; extra VOA-specific linear dependencies among characters are outside the argument.

This does not disprove a divisibility transfer established by some different argument. It supplies no actual common conformal subalgebra, no Lagrangian or character realization for a holomorphic pair, and no VOA violating the fixed conjecture. It decisively rejects global-dimension coprimality as a sufficient replacement for the stable Jordan hypothesis. The frozen Fibonacci result and the conditional linear-algebra criterion remain valid.

## Review

On 2026-10-07, independent reviewer `/root/nonpointed_transfer/fib_transfer_audit` reconstructed this one category using the determinant form of the Kac–Peterson formula and an independent integer-encoded finite-field implementation. The reviewer verified the field, the exact Gauss-sum normalization, the central-charge and charge-conjugation conventions, both ranks in (10), and the exact twist order 56. The independent computation reproduced (12) and returned **PASS**. At root's request, the same reviewer independently computed both sectors in (13) and checked (14)–(15), including the distinction between the negative image of the projector and its positive sign under conjugation. This full \(ST\) and \(C_{\mathrm{tot}}=+1\) scope check also returned **PASS**. The author ran the extended saved verifier successfully and checked the complete displayed derivation against the cited primary formulas. No category-family search or computation beyond this one category was performed.
