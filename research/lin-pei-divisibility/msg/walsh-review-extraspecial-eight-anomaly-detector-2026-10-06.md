# Extraspecial eight anomaly detector

**Verdict: PASS for the requested cohomology and Boolean-polynomial gate.** For \(A=C_2^6\), the restriction map

\[
H^3(A,U(1))\cong H^4(BA,\mathbb Z)
\longrightarrow
\prod_{0\neq v\in A}H^4(B\langle v\rangle,\mathbb Z)
\]

is injective. Its source is \((\mathbb Z/2)^{41}\), and its restriction functions are precisely the squarefree Boolean polynomials with no constant term and degree at most three. For the proposed cyclic-type function

\[
T_\ell(v)=(\bar n+\ell(v))q(v),
\qquad
q(x,z)=x_1z_1+x_2z_2+x_3z_3,
\qquad \bar n=n\bmod2,
\]

one has \(T_\ell=0\) exactly when \(n\) is even and \(\ell=0\).

This note addresses only the detector and the classification of this supplied function from [the eight-dimensional assignment](root-extraspecial-eight-next-2026-10-06.md), under the full [ENTRY](../ENTRY.md). Identifying \(T_\ell\) with the actual cyclic types of the normalized representation remains the parent gate; this note does not assume that identification has already been proved.

## Integral exponent and dimension

Let \(X_s=(BC_2)^s\). The integral homology of \(BC_2=\mathbb{RP}^{\infty}\) is \(\mathbb Z\) in degree zero, \(\mathbb Z/2\) in positive odd degree, and zero in positive even degree. The split integral Künneth theorem inductively makes every positive-degree homology group of \(X_s\) a finite direct sum of \(\mathbb Z/2\)'s. The split conclusion excludes hidden order-four extensions. See [Hatcher, Theorem 3B.6, printed p. 275](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=284).

In particular,

\[
H_1(X_s,\mathbb Z)\cong(\mathbb Z/2)^s,
\qquad
H_2(X_s,\mathbb Z)\cong(\mathbb Z/2)^{\binom{s}{2}}.
\]

Writing \(d_s=\dim_{\mathbb F_2}H_3(X_s,\mathbb Z)\), the tensor summands for \(X_s\times BC_2\) have total dimension \(d_s+1+\binom{s}{2}\), and the only additional nonzero Tor term has dimension \(s\). Therefore

\[
d_{s+1}=d_s+1+s+\binom{s}{2},\qquad d_1=1,
\qquad
d_s=s+\binom{s}{2}+\binom{s}{3}.
\]

Since \(H_4(X_s,\mathbb Z)\) is finite, the integral universal coefficient theorem gives

\[
H^4(X_s,\mathbb Z)
\cong\operatorname{Ext}(H_3(X_s,\mathbb Z),\mathbb Z)
\cong(\mathbb Z/2)^{\,s+\binom{s}{2}+\binom{s}{3}}.
\]

The applicable statement is [Hatcher, Theorem 3.2 and Corollary 3.3, printed pp. 195–196](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=204). At \(s=6\), the exponent is exactly two and the dimension is \(6+15+20=41\). The natural identification with \(H^3(A,U(1))\) follows from \(0\to\mathbb Z\to\mathbb R\to U(1)\to0\) and finite-group averaging.

## Bockstein basis and line restriction

Write

\[
H^*(BA,\mathbb F_2)=\mathbb F_2[y_1,\ldots,y_6],
\qquad |y_i|=1,
\]

and let \(\beta\) denote the integral Bockstein. The coefficient exact sequence, together with \(2H^4(BA,\mathbb Z)=0\), makes \(\beta:H^3(BA,\mathbb F_2)\to H^4(BA,\mathbb Z)\) surjective and the reduction \(r:H^4(BA,\mathbb Z)\to H^4(BA,\mathbb F_2)\) injective. The composite \(r\beta=\mathrm{Sq}^1\) is the mod-two Bockstein, a derivation satisfying \(\mathrm{Sq}^1(y_i)=y_i^2\); see [Hatcher, Section 3.E, printed pp. 303–304](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=312), and Section 4.L.

The following \(41\) integral classes form a basis:

\[
\beta(y_i^3),\qquad
\beta(y_i^2y_j)\ (i<j),\qquad
\beta(y_iy_jy_k)\ (i<j<k).
\tag{1}
\]

Indeed their reductions are respectively

\[
y_i^4,\qquad y_i^2y_j^2,\qquad
y_i^2y_jy_k+y_iy_j^2y_k+y_iy_jy_k^2.
\]

They are independent by their distinct variable supports, and their number equals the integral dimension.

For a nonzero vector \(v\in\mathbb F_2^6\), pullback to its line sends \(y_i\) to \(v_it\), where \(t\) generates \(H^1(BC_2,\mathbb F_2)\). With \(\eta=\beta(t^3)\neq0\), the restrictions of (1) are

\[
v_i\eta,\qquad v_iv_j\eta,\qquad v_iv_jv_k\eta.
\tag{2}
\]

The type-III reduction has three terms, and all three restrict to the same monomial. Their sum remains that monomial over \(\mathbb F_2\); type III is therefore detected.

If a linear combination of the functions in (2) vanishes on all nonzero vectors, evaluation on vectors of weight one first kills the linear coefficients. Evaluation on vectors of weight two then kills the quadratic coefficients, and evaluation on vectors of weight three kills the cubic coefficients. This proves injectivity. The \(41\) lines of weights one, two, and three already suffice, although the full detector uses all \(63\) lines.

## Explicit lift coefficient

Now use the six coordinate functions \(x_1,z_1,x_2,z_2,x_3,z_3\), and write an arbitrary linear form as

\[
\ell=\sum_{i=1}^3(a_ix_i+b_iz_i),
\qquad a_i,b_i\in\mathbb F_2.
\]

Compute in the Boolean polynomial ring, where each variable squares to itself. Expanding and reducing gives

\[
\boxed{
T_\ell=
\sum_{i=1}^3(\bar n+a_i+b_i)x_iz_i
+
\sum_{\substack{1\leq i,j\leq3\\i\neq j}}
\bigl(a_ix_ix_jz_j+b_iz_ix_jz_j\bigr).
}
\tag{3}
\]

There are no linear terms. Each displayed cubic monomial contains exactly one complete pair \(\{x_j,z_j\}\), plus one variable from another pair. Its complete pair uniquely determines \(j\), so distinct displayed cubic monomials cannot cancel.

For each \(i\), choose any \(j\neq i\). The coefficients of \(x_ix_jz_j\) and \(z_ix_jz_j\) are respectively \(a_i,b_i\). Hence vanishing of \(T_\ell\) forces every \(a_i,b_i\) to vanish. The remaining quadratic coefficients then all equal \(\bar n\). Conversely, \(\bar n=0\) and \(\ell=0\) plainly make (3) zero. Thus among the \(64\) linear forms:

* For even \(n\), exactly the zero linear form gives zero.
* For odd \(n\), no linear form gives zero.

The unique integral degree-four class with this restriction function is explicitly

\[
\begin{aligned}
\mathcal A_{\bar n,\ell}
={}&\sum_{i=1}^3(\bar n+a_i+b_i)\,\beta(x_i^2z_i)\\
&+\sum_{i\neq j}
\left(a_i\,\beta(x_ix_jz_j)+b_i\,\beta(z_ix_jz_j)\right).
\end{aligned}
\tag{4}
\]

Here \(x_i,z_i\) in (4) denote the corresponding degree-one mod-two cohomology classes. Formula (2) proves that (4) restricts to (3), and injectivity proves uniqueness. Accordingly, once the actual cyclic-type formula is established, full anomaly vanishing has exactly the classification above.

## Finite verification and boundary

An exact calculation constructed the \(63\times41\) evaluation matrix for the monomials of degrees one through three and obtained rank \(41\) over \(\mathbb F_2\). It also enumerated both parities of \(n\), all \(64\) linear forms, and all \(64\) vectors: (3) agreed with direct multiplication in every case. The zero-lift output was \(\{0\}\) for even \(n\) and the empty set for odd \(n\). These checks supplement the all-parameter proofs above.

No descendant was used. This note contains no calculation of an integral Pontryagin class, String obstruction, trace, extension, current algebra, or sigma comparison. The bounded detector gate is complete and ready for the parent's constituent review.

## Whole-file constituent review

Independently read the entire [bosonic anomaly constituent](fusion-review-extraspecial-eight-bosonic-anomaly-2026-10-06.md), including its later whole-file-review addition. **Verdict: PASS; no mathematical correction required.** The actual normalized cyclic-type formula, initially supplied as a premise for the detector above, is now independently checked in that constituent.

The tensor Pauli matrices give exactly \(128\) group elements \(\pm M(v)\), with nondegenerate commutator form and square \(M(v)^2=(-1)^{q(v)}\). Every nonidentity quotient label has zero trace. The character sum gives precisely \(28\) labels with \(q=1\) and \(35\) nonzero labels with \(q=0\). An exact check of all \(64\) matrices separately verified distinctness up to sign, every square, every nonidentity trace, and these counts.

The paired complexification has determinant one and the stated real orientation: the interleaving exponent is \(28\), which is even. Its canonical parity correction is \((-1)^{N/2}=1\). The opposite-angle path for \(q=1\) is already special unitary; the \(q=0\) path correction has determinant winding \(6n\), hence also contributes no quantum sign. The modification by a character is therefore exactly the stated \(\tau^{\ell(v)}\), including its action on the spinor summand. All \(64\) characters kill parity.

The appended connected-lift argument also passes: the diagonal \(\operatorname{Spin}(8)\) map over \(6n\) real copies kills its covering kernel, and the resulting \(SO(8)\) lift agrees with paired complexification by connectedness and equality of the orthogonal projections. The exact kernel of the Spin action on the positive GSO VOA is \(\{1,\omega_{48n}\}\): the current action first confines the kernel to the center, and the spinor summand distinguishes the scalar kernel element from positive volume. This confirms faithfulness of every stated quotient action.

For the quarter chart, the even number of negative coordinates permits the stated Weyl transformation to the all-positive chart. Its two shifted cosets have minimum squared norm \(N/16+\ell(v)/2\), giving \(\rho_\ell(v)=(3n+\ell(v))/4\). For the reflection chart, the half-coordinate sign choice repairs either old-label parity at the same norm in both lattice cosets, giving \(\rho_\ell(v)=3n/2\) for either character value. A separate exact parity calculation checked both charts, both signs, and both old-label cosets at \(n=1,2,3\); all values agreed with these direct all-\(n\) arguments.

The resulting types are exactly \(T_\ell=(n+\ell)q\). The solvable fixed-point and twisted-category theorems cited in the constituent legitimately identify them as restrictions of its actual associator class. Its integral cup-product basis agrees with the Bockstein basis above because reduction is injective and \(r(\beta(x_i)\beta(z_i))=x_i^2z_i^2=r\beta(x_i^2z_i)\). Its complete class formula, the distinctness of all \(64\) classes at each parity, and the unique zero case \(n\) even with \(\ell=0\) therefore pass.

This read concerns the constituent, including the mathematical connected-lift and Spin-kernel statements in its addition. The parent retains the separate whole-file review of the combined main note. No descendant or additional branch was used.
