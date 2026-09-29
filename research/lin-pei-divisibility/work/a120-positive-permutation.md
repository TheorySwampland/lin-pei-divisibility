# Positive permutation on the rank-120 seed

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill is applied. This note checks the shift-kernel cases omitted from the original full-fixed-content exclusion for the actual seed in [the theta obstruction](seed-theta-obstruction.md).

## Result

Let

\[
L=A_{120}+\mathbb Z\lambda_{11},\qquad
\lambda_{11}=\sum_{i=1}^{11}e_i-\frac1{11}\sum_{i=1}^{121}e_i.
\]

Suppose \(g=\widehat\sigma e^{2\pi i h_0}\) has actual order four and type zero, where \(\sigma\) is a coordinate permutation of order four and \(h\in L^\sigma\otimes\mathbb Q\). Then its actual canonical orbifold \(W\) satisfies

\[
\boxed{12\mid\dim W_5.}
\]

In particular positive coordinate permutations cannot turn this seed, whose \(P_L(0)\equiv24\pmod{48}\), into a counterexample through a content-one shift kernel. This statement does not analyze an underlying isometry \(-\sigma\); that case is separate.

## Fixed determinant including the glue

Let \(f,b,c\) be the numbers of cycles of lengths one, two, and four. Then

\[
f+2b+4c=121,\qquad f\text{ positive and odd}.
\]

The eigenvalue multiplicities on the zero-sum hyperplane are

\[
r=f+b+c-1,\qquad t=b+c,\qquad s=c.
\tag{1}
\]

Put \(D=A_{120}^{\sigma}\), \(K=L^\sigma\). Choose one fixed coordinate and eliminate it using the zero-sum equation. The remaining cycle constants form an integral basis of \(D\). If their lengths are \(\ell_1,\ldots,\ell_r\), its Gram matrix is

\[
G=\operatorname{diag}(\ell_1,\ldots,\ell_r)+\ell\ell^T.
\]

The matrix determinant lemma gives

\[
\det D=\left(1+\sum_i\ell_i\right)\prod_i\ell_i
=121\cdot2^b4^c.
\tag{2}
\]

The fixed lattice does retain the full index-eleven glue. If \(e_0\) is a fixed coordinate, the vector

\[
x=11e_0-\frac1{11}\sum_{i=1}^{121}e_i
\]

is fixed by \(\sigma\), lies in \(\lambda_{11}+A_{120}\), and generates the quotient of order eleven. Thus \([K:D]=11\), and

\[
\boxed{\det K=2^{b+2c},\qquad
\delta:=2r-v_2(\det K)=2f+b-2.}
\tag{3}
\]

Because \([K:D]\) is odd, the two lattices agree over \(\mathbb Z_2\). Their pairing divisibility by any power of two is the same.

For completeness, the minus-one eigenlattice is exactly

\[
N=\langle2\rangle^{\perp b}\perp\langle4\rangle^{\perp c}.
\tag{4}
\]

Indeed every vector in \(L\) has the same fractional part on all 121 coordinates. A minus-one eigenvector vanishes on each fixed coordinate, forcing that fractional part to be zero. The two-cycle and four-cycle alternating vectors then give (4). In particular every pairing on \(N\) is even, as required in the candidate residual branch.

## Three or more fixed coordinates

Define \(\chi(k)=e^{2\pi iB(h,k)}\) and \(K_0=\ker\chi\). The fixed lattice has discriminant exponent dividing four; the actual-order condition makes \(K/K_0\) cyclic of order dividing four. The discriminant of \(K_0\) is a power of two, so its pairing content is a power of two. If that content is one or two, the established integral-current theorem already gives \(12\mid\dim W_5\).

Suppose its pairings are divisible by four. For \(f\ge3\), the fixed coordinates give a root sublattice \(A_{f-1}\subset K\), and \(K\) has pairing content one. The [kernel classification](lattice-kernel-jump.md), with the [extension to divisible kernel content](lattice-square-current.md#divisible-kernel-content), then forces

\[
[K:K_0]=4,\qquad
K\otimes\mathbb Z_2\cong H\perp4T,
\qquad \delta=4.
\tag{5}
\]

For \(f\ge5\), the Gram matrix of \(A_{f-1}\) has determinant \(f\), which is odd. Its reduction modulo two has rank \(f-1\ge4\). This contradicts the rank two of the reduction of the Gram matrix in (5).

For \(f=3\), the coordinate count gives

\[
b+2c=59,\qquad b\text{ odd},\qquad b\ge1.
\]

Equation (3) gives \(\delta=b+4\ge5\), contradicting \(\delta=4\). Equivalently, the actual fixed determinant has valuation 59, whereas the required valuation \(2r-4\) is even. Therefore the content-one residual case with three fixed coordinates is impossible, before imposing any further shift or type constraint.

## One fixed coordinate

Now let \(f=1\). In the basis used for (2), a two-cycle vector has norm six, a four-cycle vector has norm twenty, and pairings of distinct such vectors are respectively four, sixteen, or eight. Hence all pairings on \(D\), and therefore on \(K\), are even.

If \(b>0\), the norm-six vector shows that \(K\) has pairing content two and has a norm congruent to two modulo four. When \(K_0\) has pairings divisible by four, the [square-current theorem](lattice-square-current.md#result) applies and proves \(12\mid\dim W_5\). It allows arbitrary fixed-space shifts and does not require the minus-one lattice condition. If the kernel has smaller content, integral currents give the same conclusion directly.

If \(b=0\), then \(c=30\), and the Gram entries in (2) have gcd four. The odd-index glue preserves this content, so \(K\) has full pairing content four. Equation (1) gives

\[
(r,t,s)=(30,30,30).
\]

The [characteristic-shift theorem](lattice-order-four-shift.md#type-congruence), including cancellation of an order-eight standard lift, makes actual type zero equivalent to

\[
2t+3s+r\equiv0\pmod8.
\]

Here its left side is 180, congruent to four modulo eight. Thus no actual order-four type-zero lift with a fixed-space shift exists in this final case. This completes the positive-permutation result.

## Review

The focused `jump_square_review` agent independently passed the fixed determinant including its exact index-eleven glue, the modulo-two rank obstruction for \(f\ge5\), the \(f=3\) discriminant contradiction, and both \(f=1\) alternatives. No mathematical gap was found. The proof uses the actual fixed lattice, not only the root sublattice or the full-content-four hypothesis.
