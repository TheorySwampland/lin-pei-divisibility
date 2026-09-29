# Intrinsic second moment

Status: a finite-insertion obstruction, an arithmetic criterion weaker than integral charge spectrum, and a conditional construction from higher-weight primary fields. These results do not prove the universal conjecture. They refine the missing mechanism in [the signed-refinement analysis](signed-refinement.md), without assuming TMF or a perfect integral invariant form.

The later [contraction-span analysis](contraction-span.md) proves that the simple weight-seven normalization below is impossible whenever \(V_1=0\). More strongly, the [arithmetic obstruction](contraction-arithmetic.md) excludes every all-weight-seven realization of this criterion at central charge 24 with \(V_1=0\), regardless of multiplier pole order. The general conditional criterion remains valid; that specialization cannot provide a universal construction.

The newer [mixed bracket criterion](mixed-bracket-moment.md) extends the skew-field class and allows complex modular multipliers, placing the finite arithmetic condition on coefficient matrices and combined operators. It is a sufficient construction with unresolved existence hypotheses, rather than a consequence of finite-grade skew realization alone.

Throughout, \(V\) satisfies [the fixed problem](../input/problem.md), \(c=24n\), \(f=Z_V\), and \(E_2=1-24\sum_{r\geq1}\sigma_1(r)q^r\). Modular forms have trivial character for \(\mathrm{SL}_2(\mathbb Z)\) and may have poles only at the cusp. The sufficient target is

\[
B-\frac n6E_2f\in M_2^!,
\qquad \operatorname{CT}B\in2\mathbb Z.
\tag{1}
\]

The residue theorem then gives \(12\mid n\operatorname{CT}f\).

## A finite one-point insertion cannot have the required anomaly

For \(v\in V\), extend the ordinary zero mode linearly over its homogeneous components and write

\[
Z(v,\tau)=\operatorname{Tr}_V o(v)q^{L_0-n}.
\]

**Proposition.** No finite, \(\tau\)-independent linear combination of these one-point traces satisfies the modular condition in (1).

**Proof.** Such a combination is \(Z(v,\tau)\) for a single vector \(v\). The ordinary and square-bracket gradings have the same finite filtrations. Thus \(v\) has a finite decomposition into square-bracket homogeneous components. Zhu modularity makes their traces scalar modular forms:

\[
Z(v,\tau)=\sum_{k=0}^{N}F_k(\tau),\qquad F_k\in M_k^!.
\tag{2}
\]

The multiplier is trivial because holomorphicity makes the module representation one-dimensional and \(c=24n\) makes its \(T\)-matrix equal to 1. The modular-group relations then give \(S=1\). In particular, \(F_k=0\) for odd \(k\).

Suppose \(B\) in (2) did satisfy (1). Fix \(\tau\in\mathbb H\) with \(f(\tau)\neq0\). For every integer \(t\), apply the transformation \(\gamma_t=\left(\begin{smallmatrix}1&0\\t&1\end{smallmatrix}\right)\). The exceptional transformation law of \(E_2\) gives

\[
\sum_k\bigl((t\tau+1)^k-(t\tau+1)^2\bigr)F_k(\tau)
=\frac{n}{\pi i}\,t(t\tau+1)f(\tau).
\tag{3}
\]

This is a polynomial identity in \(x=t\tau+1\), since it holds for infinitely many values of \(t\). Its right-hand side is \(nf(\tau)(x^2-x)/(\pi i\tau)\). On the left, every exponent is even, so its coefficient of \(x\) is zero. On the right that coefficient is nonzero. This contradiction proves the proposition. ∎

The source inputs are [Dong–Mason, *Rational Vertex Operator Algebras and the Effective Central Charge*, §3, equation (3.4) and Proposition 3.1](https://arxiv.org/html/math/0201318). The finite-filtration equality immediately precedes (3.4). The argument above extends the weight-two anomaly contradiction used in their §4 to an arbitrary finite sum of insertion weights.

This excludes a single higher-weight state, any finite state obtained by OPE contractions, and a finite linear combination of their one-point functions. It does not exclude a trace of a product of zero modes: \(o(a)o(b)\) is generally not the zero mode of a single state as an operator on every grade. Zhu recursion measures precisely this difference.

## Self-duality gives a transpose but not arithmetic

Let \(\langle\ ,\ \rangle\) be the normalized invariant symmetric form on \(V\). Its restriction to each \(V_r\) is nondegenerate. If \(a\) is quasiprimary of ordinary weight \(k\), invariance gives

\[
o(a)^*=(-1)^k o(a).
\tag{4}
\]

For the primary-source normalization, see [Mason–Tuite, *Free Bosonic Vertex Operator Algebras on Genus Two Riemann Surfaces I*, §4.2, equations (60), (62), and (63)](https://arxiv.org/pdf/0912.0117v1). Thus odd-weight quasiprimary states supply skew-adjoint operators without requiring a positive definite form.

**Lemma.** Let \(A\) be skew-adjoint for a nondegenerate symmetric bilinear form on a finite-dimensional complex vector space. If its characteristic polynomial belongs to \(\mathbb Z[x]\), then

\[
\operatorname{Tr}A^2\in2\mathbb Z.
\tag{5}
\]

**Proof.** Skew-adjointness makes \(A\) similar to \(-A^{\mathsf T}\), so \(\operatorname{Tr}A=0\). Writing the characteristic polynomial as \(x^d-e_1x^{d-1}+e_2x^{d-2}-\cdots\), Newton's identity gives \(\operatorname{Tr}A^2=e_1^2-2e_2=-2e_2\). The result follows; in dimensions zero or one the same conclusion is immediate. ∎

Neither diagonalizability nor integral eigenvalues is needed. Applied to \(o(a)|_{V_n}\), this gives exactly the even constant term required for the unweighted trace \(\operatorname{Tr}_V o(a)^2q^{L_0-n}\), conditional on the anomaly. A lattice preserved by this operator would suffice for its characteristic polynomial to be integral; that lattice need not have a unimodular invariant form or be closed under all VOA products.

The arithmetic hypothesis is substantive. With the standard symmetric form on \(\mathbb C^2\), the matrix

\[
A=\begin{pmatrix}0&1/2\\-1/2&0\end{pmatrix}
\]

is skew-adjoint but has \(\operatorname{Tr}A^2=-1/2\). Pairing the eigenvalues with their negatives does not make their squares integral.

There is also a naturality obstruction to obtaining a distinguished skew operator from the graded pairing alone. On any finite-dimensional orthogonal space \(W\), an operator natural under every isometry commutes with \(O(W)\), so it is scalar. In an orthonormal basis, sign changes eliminate off-diagonal entries and permutations make all diagonal entries equal. A scalar skew-adjoint operator is zero. Consequently a construction using only the graded vector spaces and their symmetric forms cannot select the nonzero skew operator needed here. Full VOA products or other extra data would have to enter. This statement does not replace \(\operatorname{Aut}(V)\) by the generally much larger product of orthogonal groups when the OPE is retained.

A Pfaffian would require an alternating pairing or an identified skew operator. The supplied form is symmetric. Its determinant exists in every dimension and gives no even-rank condition; the one-dimensional orthogonal space is already a counterexample to such an inference.

## A higher-primary quadratic criterion

The following construction escapes the one-point obstruction and identifies a concrete normalization problem beyond weight-one currents.

For an ordinary Virasoro-primary state \(a\) of odd positive weight \(k\), put

\[
T_a(\tau)=\operatorname{Tr}_V o(a)^2q^{L_0-n},\qquad
A_a(\tau)=Z(a[1]a,\tau).
\]

Primary here means \(L_j a=0\) for every \(j>0\). In particular, \(a\) is square-bracket homogeneous of weight \(k\), and it is quasiprimary for (4). Zhu's two-zero-mode recursion, [Dong–Mason, equation (3.7)](https://arxiv.org/html/math/0201318), gives

\[
T_a-\frac1{12}E_2A_a\in M_{2k}^!,
\qquad A_a\in M_{2k-2}^!.
\tag{6}
\]

Indeed, its normalized Eisenstein series of weight two is \(-E_2/12\); every remaining summand is a product of genuine modular forms of total weight \(2k\). The sign in (6) therefore agrees with the current trace identity.

**Proposition.** Suppose there are finitely many odd-weight Virasoro-primary states \(a_i\), of weights \(k_i\), and scalar forms

\[
C_i\in M_{2-2k_i}^!\cap\mathbb Z((q))
\]

such that

\[
\sum_i C_i A_{a_i}=2n f.
\tag{7}
\]

Choose \(r_i\geq0\) so that \(C_i\in q^{-r_i}\mathbb Z[[q]]\). Assume the characteristic polynomial of \(o(a_i)|_{V_s}\) is integral for every \(0\leq s\leq n+r_i\). Then \(12\mid n\dim V_n\).

**Proof.** Set \(B=\sum_i C_iT_{a_i}\). Multiplying (6) by \(C_i\) and summing gives

\[
B-\frac1{12}E_2\sum_i C_i A_{a_i}\in M_2^!.
\]

Equation (7) supplies the anomaly in (1). Moreover,

\[
\operatorname{CT}(C_iT_{a_i})
=\sum_{s=0}^{n+r_i}[q^{n-s}]C_i\,
\operatorname{Tr}_{V_s}o(a_i)^2.
\tag{8}
\]

Every summand is even by (4), (5), and the finite set of characteristic-polynomial hypotheses. Thus \(\operatorname{CT}B\) is an even integer. Applying (1) finishes the proof. ∎

This requires arithmetic data at only finitely many grades. It requires neither a VOA integral form nor a charge grading, and it uses no spectral-flow law. For weight one it recovers a version of the existing current criterion. For higher odd weights, (7) is an additional modular-form identity that has not been proved universally. No universal choice of the \(a_i\), the integral coefficients \(C_i\), or the characteristic polynomials is claimed.

Holomorphy in the upper half-plane matters. Formally dividing by \(A_a\) to set \(C=2nf/A_a\) can introduce interior poles, and its Fourier coefficients need not be integral. Either failure invalidates the proposition. Rescaling a complex primary rescales \(T_a\) and \(A_a\) quadratically; that cannot be used to force (7) while silently retaining the characteristic-polynomial hypothesis.

## Elliptic evaluation restricts the usable primary weight

Let \(\rho=e^{2\pi i/3}\). Every scalar modular form \(F\) of weight \(w\) that is holomorphic at \(\rho\) satisfies

\[
F(\rho)=(\rho+1)^wF(\rho).
\]

Thus \(F(\rho)=0\) unless \(6\mid w\). If an odd weight \(k\) is congruent to 3 or 5 modulo 6, neither \(2k-2\) nor \(2-2k\) is divisible by 6. Both \(A_a\) and its permitted modular multiplier \(C\) vanish at \(\rho\). Their weight-zero product is a polynomial in \(j\) divisible by \(j\).

Consequently, if every primary in (7) has weight 3 or 5 modulo 6, then (7) requires \(f(\rho)=0\). This fails for every actual VOA \((V^\natural)^{\otimes n}\), whose character has value \((-744)^n\) at \(\rho\). A construction covering these examples must use an odd weight congruent to 1 modulo 6, or leave the stated multiplier construction. Since their weight-one space is zero, the first possible weight in this construction is 7. This restriction is independent of the characteristic-polynomial hypotheses.

At weight 7, a particularly simple sufficient datum is a finite set of primaries \(a_i\in V_7\) and integers \(b_i\) such that

\[
\sum_i b_i Z(a_i[1]a_i,\tau)=2n\Delta(\tau)f(\tau).
\tag{9}
\]

Indeed, \(C_i=b_i/\Delta\) has weight \(-12\), integral Fourier coefficients, and cusp pole order 1. The proposition therefore applies if the characteristic polynomial of each \(o(a_i)\) is integral on grades \(0\) through \(n+1\). The candidate is

\[
B=\frac1\Delta\sum_i b_i\operatorname{Tr}_V o(a_i)^2q^{L_0-n}.
\tag{10}
\]

This finite-grade, weight-seven condition is strictly a sufficient target. Neither (9) nor those characteristic-polynomial conditions follows from strong rationality by any argument supplied here. It isolates OPE-dependent data that can be examined in an explicit VOA without choosing an integral invariant metric or proving an entire Jacobi transformation law.

## The remaining intrinsic datum

The anomaly condition alone is easy: \((n/6)E_2f\) has exactly the required transformation law. Its constant-term parity is the original problem. Adding a weight-two modular correction cannot change that constant coefficient, because every element of \(M_2^!\) has zero constant term. Thus modular counterterms cannot repair the missing arithmetic after the anomaly has been fixed.

The higher-primary proposition separates two concrete tasks: produce finitely many arithmetic skew zero modes and show that their bracket-one contraction traces satisfy (7) with integral modular multipliers. Self-duality supplies skewness for odd primaries; Zhu recursion supplies (6). The simultaneous arithmetic and normalization step remains absent for arbitrary strongly rational holomorphic VOAs.

## Review

An independent focused review checked the finite-insertion obstruction, scalar multiplier, bracket weights, transpose sign, Eisenstein normalization, characteristic-polynomial argument, exact finite-grade bound, elliptic-point restriction, and weight-seven specialization. It found no substantive error. A separate exploratory source audit verified the invariant-form and adjoint formulas in Mason–Tuite. No reviewed statement supplies the universal existence hypotheses of the higher-primary criterion.
