# Two-adic trace obstruction for an order-eight action

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this continuation. The Markdown style skill is applied. This note separates a useful local splitting theorem from the integrality needed for a quadratic VOA insertion. It gives an actual obstruction to copying the [three-adic projector route](order-nine-local-projector.md) without modification.

## Local splitting

Let \(L\) be an even unimodular lattice over \(\mathbb Z_2\), with an isometry \(\nu\) of order eight. Suppose its fixed lattice \(K=L^\nu\), of rank \(r\), has Gram form \(8C\), where \(C\) is integral unimodular. Write \(R=\mathbb Z_2[C_8]\), with generator \(g\) acting as \(\nu\). Then there is an orthogonal integral decomposition

\[
\boxed{L=M\perp T,\qquad M\cong R^r,\qquad T^\nu=0.}
\tag{1}
\]

Both summands are even unimodular and stable under \(\nu\). In the content-eight minus branch, where the minus-one multiplicity equals \(r\), the complement \(T\) also has no minus-one eigenspace. Its rational constituents then have types \(\Phi_4\) and \(\Phi_8\) only.

To prove (1), let \(\mathcal N=1+\nu+\cdots+\nu^7\). Since \(K\) is primitive and \(L\) is unimodular, orthogonal projection gives \(\pi_K L=K^*\). Hence

\[
\mathcal N L=8K^*=K.
\]

Choose a basis \(k_1,\ldots,k_r\) of \(K\), and lifts \(x_i\in L\) with \(\mathcal N x_i=k_i\). Form the group Gram matrix

\[
A_{ij}=\sum_{a=0}^7 B(x_i,\nu^a x_j)g^a\in R.
\]

Its augmentation is

\[
A_{ij}(1)=B(x_i,k_j)=\frac{B(k_i,k_j)}8=C_{ij}.
\]

The group ring \(R\) is local, with maximal ideal \((2,g-1)\). Since \(C\) is unimodular, \(A\) is invertible over \(R\). Pairing any proposed relation among the \(8r\) orbit vectors with all orbit vectors and using \(A^{-1}\) proves that those vectors are linearly independent. The coefficient pairing on \(R\) is perfect; invertibility of \(A\) therefore also says that their span \(M\) is unimodular for \(B\). Thus \(L=M\perp M^\perp\) integrally. The fixed vectors of \(M\) include the displayed basis of \(K\), so \(T^\nu=0\). A free regular summand contributes \(r\) minus-one directions, which proves the last assertion.

Every \(R\)-linear endomorphism \(P\) of \(M\cong R^r\) has trace

\[
\boxed{\operatorname{Tr}_{\mathbb Z_2}P\in8\mathbb Z_2.}
\tag{2}
\]

Indeed, multiplication by \(\sum_a c_a g^a\) on \(R\) has trace \(8c_0\), and the matrix trace reduces to its diagonal entries. This statement does not require self-adjointness.

## Quadratic integrality

For a self-adjoint endomorphism \(S\) of a Heisenberg space, the quadratic vector \(a_S\) has momentum zero mode \(\tfrac12B(p,Sp)\) and oscillator action induced by \(S\). Ordinary integral entries of \(S\) do not by themselves ensure that the first quantity is integral. A sufficient lattice condition is

\[
S(L)\subseteq L,\qquad S=S^*,\qquad B(x,Sx)\in2\mathbb Z_2\quad(x\in L).
\tag{3}
\]

If \(P\) is any integral endomorphism commuting with \(\nu\), then

\[
S=P+P^*
\tag{4}
\]

is integral, self-adjoint, commutes with \(\nu\), and satisfies (3), since \(B(x,Sx)=2B(x,Px)\). Its trace is \(2\operatorname{Tr}P\). There is no need to divide the symmetrization by two. If an appropriate twisted-sector calculation also made the critical quadratic trace integral, an odd value of \(\operatorname{Tr}P\) would be sufficient for the desired factor four. Equation (2) shows why a regular order-eight summand cannot supply such \(P\).

There is already a universal parity restriction: every integral self-adjoint endomorphism of an even unimodular \(\mathbb Z_2\)-lattice has even trace, without the last condition in (3). Modulo two, the Gram matrix \(B\) is alternating and invertible. Its inverse is alternating as well, while \(C=BS\) is symmetric. Thus

\[
\operatorname{Tr}S=\operatorname{Tr}(B^{-1}C)=0\quad\text{in }\mathbb F_2,
\]

because the off-diagonal terms cancel in pairs and the diagonal of \(B^{-1}\) is zero. The useful trace target is therefore two modulo four, rather than an odd trace for \(S\).

These assertions concern lattice integrality. Fractional twisted oscillators and shifted momenta can introduce additional denominators, and their canonical projection still needs its own analysis. No unrestricted integral-trace claim for an orbifold follows from (3) alone.

## Rational complex structure

Let \(L\) be an even unimodular \(\mathbb Z_2\)-lattice, and let \(J\) be an orthogonal endomorphism of \(L\otimes\mathbb Q_2\) with \(J^2=-1\). The endomorphism \(J\) need not preserve \(L\). Every integral self-adjoint \(S\) commuting with \(J\) satisfies

\[
\boxed{\operatorname{Tr}_{\mathbb Z_2}S\in4\mathbb Z_2.}
\tag{5}
\]

First consider the rational characteristic polynomial. With \(E=\mathbb Q_2(i)\), the rational bilinear form is the real part of the Hermitian form

\[
H(x,y)=B(x,y)+iB(x,Jy),
\]

where multiplication by \(i\) is \(J\). The \(E\)-linear matrix of \(S\) is Hermitian self-adjoint. Its characteristic polynomial is consequently fixed by conjugation, so it is a monic polynomial \(F\in\mathbb Q_2[X]\). Restricting scalars gives

\[
\chi_S=F^2.
\tag{5a}
\]

This does not require semisimplicity. The roots of \(F\) are roots of the integral polynomial \(\chi_S\), so they are integral. The coefficients of \(F\), being integral elements of \(\mathbb Q_2\), belong to \(\mathbb Z_2\).

We need a rank observation, also valid after any finite unramified extension with valuation ring \(O\). An even unimodular form of rank \(2m\) over \(O\) splits integrally into rank-two planes with Gram matrices

\[
\begin{pmatrix}2a&u\\u&2b\end{pmatrix},\qquad u\in O^\times.
\]

Choose a unit pairing modulo two to obtain the first such plane, and split its orthogonal complement to proceed inductively. Thus its determinant is \((-1)^m\) times a unit square modulo four. If the rational form admits an orthogonal \(J\) with \(J^2=-1\), diagonalizing the associated Hermitian form makes the bilinear determinant an actual square in the fraction field: every diagonal Hermitian entry occurs twice in the bilinear form. Since the determinant is a unit, its square root is integral and a unit. It follows that \((-1)^m\) must be a square modulo four. The value \(-1\) is not a square modulo four in an unramified dyadic ring: \(z^2\equiv-1\pmod4\) would give \(z\equiv1\pmod2\), and hence \(z^2\equiv1\pmod4\). Therefore

\[
\operatorname{rk}_O L\in4\mathbb Z
\tag{5b}
\]

whenever this rational complex structure exists.

Now take a finite unramified extension over which the reduction of \(\chi_S\) splits. Hensel factorization groups \(\chi_S\) into pairwise coprime residue-primary factors, one for each residual eigenvalue. The associated integral spectral idempotents are polynomials in \(S\). They are self-adjoint, so they decompose the extended lattice orthogonally into even unimodular summands. They also commute with \(J\), which preserves each summand rationally. Equation (5b) shows that each residual eigenvalue has multiplicity divisible by four.

It follows that \(\chi_S\) modulo two is a fourth power. By (5a), \(F\) modulo two is a square, and its coefficient of degree \(\deg F-1\) vanishes modulo two. Thus its trace coefficient is even, and \(\operatorname{Tr}S\), which is twice that coefficient up to sign, is divisible by four. This proves (5).

The divisor four is sharp locally. On a rank-four lattice with Gram matrix \(\left(\begin{smallmatrix}0&I_2\\I_2&0\end{smallmatrix}\right)\), take \(J=\operatorname{diag}(J_0,J_0)\), where \(J_0=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\). The identity endomorphism satisfies (3) and has trace four.

## Full-content obstruction

Return to (1) and suppose that both the fixed and minus-one lattices have full pairing content eight. The [fixed-lattice calculation](order-eight-fixed-lattice.md) gives equality of their ranks. The complement \(T\) therefore has only \(\Phi_4\) and \(\Phi_8\) constituents. Define \(J\) rationally to be \(\nu\) on the \(\Phi_4\) constituent and \(\nu^2\) on the \(\Phi_8\) constituent. These constituents are orthogonal, so \(J\) is an orthogonal rational complex structure. Every endomorphism commuting with \(\nu\) commutes with \(J\).

Let \(S\) be any integral self-adjoint endomorphism of \(L\) commuting with \(\nu\). Its diagonal blocks relative to \(M\perp T\) remain integral, self-adjoint and commuting with the respective actions, even if its off-diagonal blocks are nonzero. Equation (2) makes its \(M\)-trace divisible by eight; equation (5) makes its \(T\)-trace divisible by four. Consequently

\[
\boxed{\operatorname{Tr}S\in4\mathbb Z_2
\quad\text{throughout the full-content-eight fixed and minus branch}.}
\tag{6}
\]

In particular, the trace-two-modulo-four target is unavailable in this entire branch. No classification of the integral \(\Phi_4/\Phi_8\) glue is needed for this conclusion. The complex structure used in the proof is deliberately rational; asserting that it always preserves the lattice would be false without further glue analysis.

## Actual family

Apply these facts to the actual [shifted odd-neighbor family](order-eight-odd-neighbor.md), with \(L=L_{96}\perp B\). The first summand has rank ninety-six and fixed rank twelve with full pairing content eight. Equation (1) therefore uses its entire rank:

\[
L_{96}\otimes\mathbb Z_2\cong R^{12}.
\]

The remaining summand \(B\) already has an integral fourvolution. Thus (6) also follows directly from the displayed global orthogonal decomposition. This realizes the obstruction in an actual order-eight type-zero family, including the Leech specialization, for which the separate exact character calculation proves \(24\mid\dim W_5\). It obstructs this particular integral quadratic strategy, not the divisibility conclusion itself.

In this family the admissible local trace ideal is exactly \(4\mathbb Z_2\), even with condition (3) imposed. Indeed, \(B\otimes\mathbb Z_2\) is a free Gaussian module with unimodular Hermitian form \(H\) and even diagonal. Its reduction modulo \(1+i\) is alternating and nondegenerate. Choose a unit off-diagonal entry; the corresponding rank-two Gaussian submodule has Hermitian Gram matrix with even diagonal and unit determinant, and therefore splits orthogonally. Its underlying lattice is an integral, even unimodular, fourvolution-stable summand of rank four. Orthogonal projection onto it, extended by zero on the rest of \(L\), is integral and self-adjoint, commutes with \(\nu\), satisfies (3), and has trace four.

## Review

The order_four_extension reviewer independently verified the group-Gram splitting and trace formula, and independently proved the integral-fourvolution special case of the trace obstruction. Its separate four_cusp reviewer independently checked the rational-complex-structure argument, including the Hensel projection and dyadic determinant step. A separate dyadic_trace_audit reviewer also independently passed that full argument, without assuming semisimplicity or integrality of \(J\). The universal parity calculation was checked on both sides. A fresh assembled review passed the complete final note, including the strengthened full-content conclusion and sharp family ideal. Final review status: **PASS**.
