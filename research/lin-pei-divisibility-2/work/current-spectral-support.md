# Current spectral support

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full for the continuation from `9e0a74f`. This note sharpens [finite current compression](finite-current-compression.md): the projection cost is the number of distinct nonzero operator Casimir components, rather than the largest state weight. It gives an exact finite moment criterion, but does not prove that density supplies representatives meeting it. These are author deductions, not a separately commissioned review.

## Operator support

Let \(H=\bigoplus_{n\geq0}H_n\) have finite-dimensional grades, write \(T=L_{-1}\), \(L=L_1\), and set

\[
\mathcal C(A)=[T,[L,A]]
\tag{1}
\]

on grade-preserving operators. For a finite state \(f\) whose zero mode kills the vacuum, its weight-zero part vanishes. The positive-weight Möbius decomposition from the preceding note gives

\[
A=o(f)=u_0+\sum_{j\geq2}A_j,
\qquad A_j=o(q_j),\qquad q_j\in H_j,\quad Lq_j=0,
\tag{2}
\]

with only finitely many nonzero terms. Its operator components satisfy

\[
\mathcal C(u_0)=0,
\qquad \mathcal C(A_j)=c_jA_j,
\qquad c_j=-j(j-1).
\tag{3}
\]

Define

\[
J(A)=\{j\geq2:A_j\ne0\},
\qquad \sigma(A)=|J(A)|.
\tag{4}
\]

The condition in (4) concerns the actual zero-mode operator, so a nonzero state \(q_j\) with \(o(q_j)=0\) contributes nothing. The numbers \(0,c_2,c_3,\ldots\) are distinct. Their eigenspaces in the operator space are linearly independent, so the components in (2), including \(u_0\) as an operator, are uniquely determined by \(A\). Thus \(\sigma(A)\) is independent of the chosen state representative and of any state-level ambiguity in the Möbius decomposition.

This does not count the homogeneous weights visible before decomposition. Indeed, for a positive-weight homogeneous state \(x\in H_h\),

\[
o(T^rx)=(-1)^r h(h+1)\cdots(h+r-1)o(x).
\tag{5}
\]

By translating and rescaling each positive-weight component, any finite state representative can be replaced by one homogeneous representative of sufficiently large weight, without changing its zero-mode operator. This operation leaves (4) unchanged and does not make its support equal to one.

## Sparse finite projection

For the finite set \(J=J(A)\), put

\[
P_J(x)=\prod_{j\in J}\left(1+\frac{x}{j(j-1)}\right),
\qquad P_\varnothing(x)=1.
\tag{6}
\]

Equations (2)–(3) give

\[
P_J(\mathcal C)A=u_0,
\qquad \deg P_J=\sigma(A).
\tag{7}
\]

Suppose that homogeneous states in grades at most \(s\) generate \(H\) as a vertex algebra, with the conformal vector included, and let \(E\) be a conformal derivation. Assume

\[
A|_{H_{\leq N}}=E|_{H_{\leq N}}.
\tag{8}
\]

Equality on the vacuum supplies the hypothesis for (2). If an operator vanishes through grade \(N\), its image under \(\mathcal C\) vanishes through grade \(N-1\), as proved in the preceding note. Moreover \(\mathcal C(E)=0\). Applying (6) to \(E-A\) therefore gives

\[
(E-u_0)|_{H_{\leq N-\sigma(A)}}=0.
\tag{9}
\]

**Proposition.** A finite representative satisfying (8) and

\[
\boxed{\qquad \sigma(A)\leq N-s\qquad}
\tag{10}
\]

forces \(E=u_0\) on all of \(H\).

Indeed, (9) gives equality on the generating states. Both \(E\) and \(u_0\) are derivations of every vertex product, so their agreement extends to the entire vertex algebra. In particular, the constructed current zero mode preserves the conformal vector. The proof imposes no upper bound on the weights belonging to \(J(A)\).

## A finite moment formulation

Let \(S\subset H_{\leq s}\) be a homogeneous generating space. For \(1\leq k\leq N-s\), applying \(\mathcal C^k\) to (8) and restricting to \(S\) gives the exact vector-valued moment identities

\[
\sum_{j\in J(A)}c_j^k A_j|_S=0.
\tag{11}
\]

If \(r=|J(A)|\leq N-s\), the first \(r\) equations have coefficient matrix \((c_j^k)_{1\leq k\leq r,\,j\in J(A)}\). Its determinant is a nonzero product of the \(c_j\)'s and a Vandermonde determinant. Consequently every \(A_j|_S\) vanishes. The zeroth equation (8) then says \(E|_S=u_0|_S\), yielding the proposition again.

These are operator identities on a generating space, not just scalar graded trace identities. No nondegeneracy of a trace pairing is needed.

The moment count cannot be improved by these linear equations alone. For any \(M\geq0\) and any \(M+1\) distinct nonzero numbers \(c_1,\ldots,c_{M+1}\), the Lagrange coefficients

\[
\alpha_j=\prod_{i\ne j}\frac{-c_i}{c_j-c_i}
\tag{12}
\]

satisfy

\[
\sum_j\alpha_j=1,
\qquad \sum_j\alpha_jc_j^k=0
\quad(1\leq k\leq M).
\tag{13}
\]

Thus \(M+1\) nonzero eigencomponents can imitate the first \(M\) moments of a zero eigencomponent in abstract linear algebra. This does not construct a VOA representative; it identifies why a further support bound or structural restriction is needed. The coefficients in a state representative are complex and are not made positive by positivity of the ordinary character coefficients.

## Cost of the forced outer direction

Whenever local finite representatives exist, define

\[
\sigma_N(E)=\min\{\sigma(o(f)):
f\text{ finite},\ o(f)|_{H_{\leq N}}=E|_{H_{\leq N}}\}.
\tag{14}
\]

The rational higher-Zhu density input used in [finite current compression](finite-current-compression.md#linear-growth-forced-by-an-outer-torus-direction) makes these minima finite in the present setting. The feasible sets decrease as \(N\) grows, so \(\sigma_N(E)\) is nondecreasing.

For an outer conformal derivation, (10) implies

\[
\boxed{\qquad
\sigma_N(E)\geq N-s+1
\qquad(N\geq s).
\qquad}
\tag{15}
\]

In particular,

\[
E\text{ is a weight-one current zero mode}
\iff \sup_N\sigma_N(E)<\infty.
\tag{16}
\]

For the forward implication, take \(f=u\), giving \(\sigma_N(E)=0\). For the reverse implication, choose one sufficiently large \(N\) and apply (10). More generally, any sublinear support bound along an unbounded sequence of cutoffs gives the lift, even if the representative weights themselves grow arbitrarily rapidly.

The integral torus derivation with nonzero form character from [joint current charge](joint-current-charge.md#canonical-charge-torus) is forced to be outer by the real-spectrum anomaly theorem. A surviving anomalous completion must therefore meet both (15) and the earlier weight bound. The new condition excludes approximations whose weight runs to infinity while the number of active operator Casimir components stays small. It does not establish a density construction with bounded support, so the actual complementary-current construction remains open.
