# A mixed matrix realization for a Moonshine tensor power

Status: a concrete complex normalization for every actual Moonshine tensor power has even scalar traces at every contributing grade. Higher Zhu interpolation and the square-span theorem then complete the finite matrix decomposition. This realizes the weaker mixed-bracket criterion despite the failure of its earlier all-weight-seven arithmetic specialization at charge 24. Both the construction and its tensor-power extension passed independent review. The universal divisibility problem remains open.

This note uses the [Moonshine contraction span](contraction-span.md), [higher Zhu realization](higher-zhu-realization.md), [mixed bracket criterion](mixed-bracket-moment.md), and the separately proved [skew square-span theorem](skew-square-span.md). The VOA is the actual \(V^\natural\), with character \(J=j-744\), central charge 24, and \(V_1=0\). The invariant form is complex bilinear; no integral form of the VOA is assumed.

## An exact quadratic trace identity

For an ordinary primary \(a\) of weight seven, write

\[
Q_a=o(a),\qquad
T_a=\operatorname{Tr}_V Q_a^2q^{L_0-1},\qquad
A_a=Z(a[1]a),\qquad
t_a=\operatorname{Tr}_{V_2}Q_a^2.
\]

The established contraction formula is

\[
A_a=\Delta\bigl(\alpha_a H(j)+12t_a\bigr),
\quad
\alpha_a=-\frac{\langle a,a\rangle}{12012},
\quad
H(j)=j^2-1464j+142560.
\tag{1}
\]

Choose the two states already constructed in the contraction-span note:

* \(a_0\) has \(Q_{a_0}|_{V_2}=0\) and \(\alpha_0\ne0\).
* \(a_1\) is the explicit real even-Heisenberg primary, with \(t_1\ne0\).

The existence of \(a_0\) follows from the dimension of the primary space and nondegeneracy of its invariant form. The explicit state \(a_1\) acts nontrivially on an even Fock subspace of \(V_2\); Moonshine unitarity makes its full squared trace strictly negative. These are actual VOA inputs, not formal choices of modular forms. Set

\[
\rho=\frac{\alpha_1}{\alpha_0},
\qquad U=T_{a_1}-\rho T_{a_0}.
\]

**Proposition.** The full quadratic trace difference is

\[
\boxed{U=t_1E_2\Delta.}
\tag{2}
\]

**Proof.** Equation (1) gives \(A_{a_1}-\rho A_{a_0}=12t_1\Delta\). Zhu recursion therefore puts \(U-t_1E_2\Delta\) in \(M_{14}^!\). Both zero modes kill the vacuum, and \(V_1=0\), so \(U=O(q)\). The other term is also \(O(q)\). Thus the difference lies in \(S_{14}\), which is zero: the graded ring \(\mathbb C[E_4,E_6]\) has \(M_{14}=\mathbb C E_4^2E_6\), whose nonzero elements have nonzero constant term. ∎

The needed recursion is [Dong–Mason, equation (3.7)](https://arxiv.org/html/math/0201318). The two actual states and their unitary source audit are recorded in the [contraction-span proof](contraction-span.md#the-actual-moonshine-contraction-space); this argument adds no assumption about their characteristic polynomials.

## Modular normalization and its finite scalar trace

On the initial pair of states, take the symmetric diagonal multiplier matrix

\[
C_{00}=-\rho\frac{J}{6t_1\Delta},
\qquad C_{11}=\frac{J}{6t_1\Delta},
\qquad C_{01}=C_{10}=0.
\tag{3}
\]

Every nonzero entry has weight \(-12\), is holomorphic on the upper half-plane, and has cusp pole two. Equations (1) and (2) give the exact identities

\[
\sum_{i,j}C_{ij}A_{ij}=2J,
\qquad
B:=\sum_{i,j}C_{ij}T_{ij}=\frac16E_2J.
\tag{4}
\]

For the finite matrix condition, only grades \(0\le s\le3\) contribute. Put

\[
\beta_s=\sum_{i,j}[q^{1-s}]C_{ij}\,
\operatorname{Tr}_{V_s}(Q_iQ_j).
\tag{5}
\]

The vacuum and missing grade give \(\beta_0=\beta_1=0\). The expansions

\[
\frac{J}{\Delta}=q^{-2}+24q^{-1}+197208+O(q),
\qquad
\frac{U}{t_1}=E_2\Delta=q-48q^2+O(q^3)
\]

then give

\[
\boxed{(\beta_0,\beta_1,\beta_2,\beta_3)=(0,0,4,-8).}
\tag{6}
\]

In particular, every individual contributing scalar is even. Their sum is \(-4\), in agreement with \(\operatorname{CT}(E_2J)/6=-4\). The constant coefficient of \(E_2J\) is \(-24\), despite the zero constant coefficient of \(J\). Formula (6) does not use the Lin–Pei conclusion, and neither \(t_1\) nor \(\rho\) needs an arithmetic normalization.

## Completion by additional odd bracket states

The initial two-state family need not satisfy the matrix decomposition. Enlarge it by finitely many odd bracket-homogeneous states whose combined zero modes span

\[
\mathfrak{so}(V_2)\oplus\mathfrak{so}(V_3).
\tag{7}
\]

Such a finite enlargement exists: choose higher Zhu representatives of a finite basis of the two skew matrix blocks, antisymmetrize under \(\phi=e^{L(1)}(-1)^{L(0)}\), and split each resulting state into odd bracket weights using \(\phi=(-1)^{L[0]}\). This is the [reviewed finite-grade realization](higher-zhu-realization.md) followed by the [bracket-parity identity](mixed-bracket-moment.md#square-bracket-parity-equals-transpose-parity). The primary higher Zhu sources are [Dong–Li–Mason, Theorems 2.3, 3.2 and 4.10](https://arxiv.org/html/q-alg/9612010v2) and [Dong–Jiang, Theorem 4.16](https://arxiv.org/html/math/0601626v2). No assertion that a single bracket weight suffices is needed.

Extend \(C\) by zero rows and columns for these new states. Zero is a modular form of every required weight, so (3)–(6) and the pole bound remain unchanged. For the enlarged finite parameter space \(\mathbb C^m\), the maps

\[
\mathcal Q_s:\mathbb C^m\longrightarrow\mathfrak{so}(V_s),
\qquad v\longmapsto\sum_i v_iQ_i|_{V_s}
\]

are surjective for \(s=2,3\). Since \(\dim V_2=196884\) and \(\dim V_3=21493760\), both grades lie in the dimension-at-least-five case of the square-span theorem.

That theorem states that, for a surjective \(\mathcal Q:\mathbb C^m\to\mathfrak{so}(W)\) with \(\dim W\ge5\), a symmetric matrix \(D\) has a finite decomposition

\[
D=\sum_\ell b_\ell v_\ell v_\ell^{\mathsf T},
\qquad b_\ell\in\mathbb Z,
\qquad \chi_{\mathcal Q(v_\ell)}\in\mathbb Z[x]
\tag{8}
\]

if and only if \(\sum_{i,j}D_{ij}\operatorname{Tr}(Q_iQ_j)\in2\mathbb Z\). Necessity is Newton's identity. Sufficiency uses nilpotent squares to span the trace-zero hyperplane and a two-dimensional block with an integral characteristic polynomial to supply any prescribed even trace. The separate proof includes the kernel of \(\mathcal Q\); it is not assuming this map injective.

Apply (8) to the coefficient matrices \(D=C^{(s)}=[q^{1-s}]C\). Equation (6) supplies its exact arithmetic hypothesis for \(s=2,3\). At \(s=0,1\), every zero mode in the enlarged family acts by zero: skewness kills the one-dimensional vacuum, and \(V_1=0\). Every complex symmetric coefficient matrix is a sum of complex rank-one squares, absorbing each scalar into a square root. The corresponding combined operator is zero, with integral characteristic polynomial. Thus the decomposition also exists on these two grades.

**Theorem.** The actual Moonshine VOA admits odd bracket-homogeneous states and a complex modular multiplier matrix satisfying both the global normalization and every finite integral-characteristic-polynomial decomposition in the mixed-bracket criterion. The multiplier matrix has pole two, and its only nonzero entries can be confined to the original pair of weight-seven primary states.

The extra states enter the rank-one decompositions, where their mixed terms cancel in the coefficient matrix. They may have higher odd bracket weights, with no effective weight bound asserted; their characteristic polynomials are not asserted to be integral separately. The integral characteristic polynomials belong only to the combined operators at the grade specified by each decomposition.

## Extension to every tensor power

Let \(V=(V^\natural)^{\otimes n}\), so its central charge is \(24n\) and its character is \(J^n\). Put the same two primary states in the first tensor factor, tensored with the vacuum elsewhere. Their zero modes act on that factor, giving

\[
A_i^{(n)}=A_iJ^{n-1},\qquad T_i^{(n)}=T_iJ^{n-1}.
\]

Multiply the two nonzero entries in (3) by \(n\). The resulting pole-two matrix satisfies

\[
\sum_{i,j}C_{ij}^{(n)}A_{ij}^{(n)}=2nJ^n,
\qquad
B_n=\frac n6 E_2J^n.
\tag{9}
\]

**Proposition.** Every finite grade contribution to \(\operatorname{CT}B_n\) from this matrix is even, for every positive integer \(n\).

**Proof.** Normalize the integral series by

\[
D=q^{-1}\Delta,\qquad I=D^{-1},\qquad p=qJ,
\qquad c=pI,\qquad w=E_2D p^{n-1}.
\]

Write \(c_k=[q^k]c\) and \(w_l=[q^l]w\). Then

\[
\frac J\Delta=q^{-2}c,
\qquad E_2\Delta J^{n-1}=q^{2-n}w.
\]

The contributions at grades zero and one vanish. For \(2\le s\le n+2\), the separate grade contribution is

\[
\beta_s^{(n)}=\frac n6 c_k w_l,
\qquad k=n-s+2,\quad l=s-2,\quad k+l=n.
\tag{10}
\]

We prove \(12\mid n c_k w_l\) term by term. Modulo three, the product \(D=\prod_{m\ge1}(1-q^m)^{24}\) and its inverse belong to \(\mathbb F_3[[q^3]]\). Also \(E_4\equiv E_2\equiv1\pmod3\) and

\[
p=E_4^3I-744q\equiv I\pmod3.
\]

Thus \(c,w\in\mathbb F_3[[q^3]]\). If \(3\nmid n\), the equation \(k+l=n\) makes at least one index indivisible by three, so \(3\mid c_kw_l\). If \(3\mid n\), the factor \(n\) supplies three.

Modulo four, the identity

\[
(1-x)^8\equiv1+2x^4+x^8\pmod4
\]

gives \(D,I\in(\mathbb Z/4\mathbb Z)[[q^4]]\). Again \(E_4\equiv E_2\equiv1\pmod4\) and \(p\equiv I\pmod4\), so both \(c,w\) belong to this same series subring. If \(4\nmid n\), at least one of \(k,l\) is not divisible by four, and \(4\mid c_kw_l\). If \(4\mid n\), the factor \(n\) supplies four. Combining the coprime factors proves the claim. ∎

For every grade \(s\ge2\), \(\dim V_s\ge196884\). Indeed, the Moonshine unitary form gives

\[
\|L(-1)v\|^2=2h\|v\|^2+\|L(1)v\|^2>0
\qquad(0\ne v\in V_h^\natural,\ h>0).
\]

Thus iterates of \(L(-1)\) embed the Moonshine weight-two space into every later grade of the first factor. The same injection also follows from the quasiprimary string decomposition in the [higher Zhu note](higher-zhu-realization.md#transpose-and-odd-quasiprimary-representative). The zero and first grades of the tensor power still have dimensions one and zero. Consequently the same higher Zhu enlargement, now through grade \(n+2\), and the square-span theorem apply without a dimension-four exception.

**Theorem.** Every actual tensor power \((V^\natural)^{\otimes n}\) admits the modular normalization and all finite coefficient-matrix decompositions required by the mixed-bracket criterion. The nonzero multiplier entries can remain confined to two primary states of weight seven in one tensor factor, and the maximum cusp pole remains two.

For an example with nonzero character constant, take \(n=2\). Then

\[
\operatorname{CT}J^2=393768,
\qquad
(\beta_0^{(2)},\ldots,\beta_4^{(2)})
=(0,0,65736,-384,65880).
\tag{11}
\]

The separate contributions are even, and their sum is \(131232=\operatorname{CT}(E_2J^2)/3\). The Fourier check verifies these values directly.

## Scope

This supplies an actual family realizing the weaker criterion. Its divisibility was already covered by the charge-24 theorem and tensor closure; no new VOA family is claimed for the original divisibility problem. The new information is that the all-weight-seven denominator obstruction does not extend to the finite matrix criterion with complex multipliers and arithmetic only on combined operators. The termwise congruence proof establishes the finite arithmetic directly rather than deriving it from tensor closure.

The construction cannot be used to infer general multiplier existence from higher Zhu surjectivity. Its decisive extra input is the exact modular normalization (3) with the individually even finite scalars (6). For an arbitrary VOA, the sum of those scalars is already fixed modulo \(2\mathbb Z\) by the character and the anomaly; higher Zhu enlargement does not change that sum or force its summands to be even. A universal argument still needs a noncircular source of compatible modular normalization and finite scalar arithmetic.

## Verification

Run the new exact Fourier check from the repository root:

```sh
uv run research/lin-pei-divisibility/work/moonshine_matrix_check.py
```

It builds \(E_2,E_4,\Delta,J\) by integer arithmetic, checks the two Laurent expansions used above, and verifies the separate grade contributions for tensor powers one through twelve, including (6) and (11). The proof for every \(n\) is the congruence argument, not this finite check. The script does not purport to construct the higher Zhu representatives or enumerate their very large matrix blocks. The actual primary witness and Moonshine dimensions are checked by the earlier `contraction_check.py`.

## Review

A focused independent review passed the weight-fourteen cusp argument, actual-state hypotheses, both finite grade calculations, zero-row augmentation, and the application of the separately reviewed square-span theorem. A second focused check of the extension confirmed tensor factorization, the index relation \(k+l=n\), the support congruences modulo three and four, and the positive-grade dimension bound. The requested distinction between \(\dim V_s\) and \(\dim\mathfrak{so}(V_s)\) has been made explicit. No universal multiplier-existence claim or integral form is used.
