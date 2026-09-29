# Arithmetic obstruction for weight-seven contraction

Status: an exact obstruction to the arithmetic higher-primary criterion, valid at both relevant primes and for arbitrarily large multiplier poles. It applies to every strongly rational holomorphic VOA of central charge 24 with zero weight-one space, including the actual Moonshine VOA. It does not contradict Lin–Pei divisibility, which holds for these examples, and does not exclude higher or mixed primary weights.

This note uses [the second-moment criterion](intrinsic-second-moment.md) and [the contraction identity](contraction-span.md). The complex span in the latter note does not need to be calculated again: its arithmetic normalization is impossible under the stated integral-characteristic-polynomial hypothesis. The proof does not require a Moonshine integral form, a positive definite form, or any integrality of primary-state norms.

## Setup

Let \(V\) satisfy [the fixed problem](../input/problem.md), with central charge 24 and \(V_1=0\). Scalar modularity gives

\[
Z_V=J=j-744.
\]

For an ordinary Virasoro-primary state \(a\in V_7\), set

\[
A_a=Z(a[1]a,\tau),\qquad
Q_a=o(a)|_{V_2},\qquad
t_a=\operatorname{Tr}Q_a^2,\qquad
\alpha_a=-\frac{\langle a,a\rangle}{12012}.
\]

The contraction calculation gives

\[
\frac{A_a}{\Delta}
=\alpha_a H(j)+12t_a,
\qquad H(X)=X^2-1464X+142560.
\tag{1}
\]

Although the earlier note states (1) in its Moonshine section, its derivation uses only the hypotheses above. In particular, \(A_a\) has modular weight 12, at most a simple cusp pole, and zero constant coefficient. These facts put \(A_a/\Delta\) in the span of \(j^2-1464j\) and 1. Its leading coefficient is \(\alpha_a\). Zhu recursion and the vanishing constant term of a weight-two weakly holomorphic modular form give

\[
\operatorname{CT}\left(E_2\frac{A_a}{\Delta}\right)=12t_a.
\]

Finally, \(\operatorname{CT}(E_2(j^2-1464j))=-142560\), yielding (1). No identification of \(V\) with Moonshine is used.

The primary-source input is [Dong–Mason, equations (3.4) and (3.7)](https://arxiv.org/html/math/0201318), for trace modularity and Zhu's two-zero-mode recursion. The adjoint identity for an odd quasiprimary is \(Q_a^*=-Q_a\), from [Mason–Tuite, §4.2](https://arxiv.org/pdf/0912.0117v1). The coefficient computation and its normalization are written out in [the preceding note](contraction-span.md).

## Integral Fourier coefficient and polynomial coefficient

Let \(R\) be \(\mathbb Z\), \(\mathbb Z_{(2)}\), or \(\mathbb Z_{(3)}\), regarded as subrings of \(\mathbb C\). If \(C\) is a weakly holomorphic scalar modular form of weight \(-12\), holomorphic throughout the upper half-plane, then

\[
C=\frac{P(j)}{\Delta},\qquad P\in\mathbb C[X].
\tag{2}
\]

Moreover,

\[
C\in R((q))\quad\Longleftrightarrow\quad P\in R[X].
\tag{3}
\]

Indeed, \(\Delta C\) is a modular function with no interior poles, hence a polynomial in \(j\). If its polynomial degree is \(d\), the coefficient of \(q^{-d}\) is exactly its leading polynomial coefficient, because \(j=q^{-1}+744+\cdots\). That coefficient belongs to \(R\). Subtract it times \(j^d\) and proceed downwards. Conversely, \(j\) and \(1/\Delta\) have integral Laurent expansions.

There is no restriction on \(\deg P\). Thus this observation treats every permitted cusp pole order, rather than only the order-two complex construction.

## Denominator theorem

**Theorem.** Fix \(R\) as above. Let \(a_1,\ldots,a_s\in V_7\) be ordinary Virasoro-primary states such that the characteristic polynomial of each \(Q_{a_i}\) belongs to \(R[X]\). Let \(C_i\in M_{-12}^!\cap R((q))\). If, for \(m\in R\),

\[
\sum_i C_iA_{a_i}=2mJ,
\tag{4}
\]

then

\[
\boxed{m\in12R.}
\tag{5}
\]

In particular, the normalization with \(m=1\) is impossible over \(\mathbb Z_{(2)}\) and over \(\mathbb Z_{(3)}\).

**Proof.** Skew-adjointness makes \(Q_{a_i}\) similar to \(-Q_{a_i}^{\mathsf T}\), so its trace is zero. If \(e_2(Q_{a_i})\in R\) denotes the second elementary symmetric coefficient of its characteristic polynomial, Newton's identity gives

\[
t_{a_i}=-2e_2(Q_{a_i})\in2R.
\tag{6}
\]

Write \(t_{a_i}=2u_i\), with \(u_i\in R\), and \(C_i=P_i(j)/\Delta\), with \(P_i\in R[X]\) by (3). Substituting (1) into (4) gives the polynomial identity

\[
H(X)\sum_i\alpha_{a_i}P_i(X)
+24\sum_i u_iP_i(X)
=2m(X-744).
\tag{7}
\]

Take the remainder after division by the monic polynomial \(H\). Monic division preserves \(R[X]\), and the first term has remainder zero even when its coefficients \(\alpha_{a_i}\) are arbitrary complex numbers. Therefore

\[
2m(X-744)\in24R[X]/(H).
\tag{8}
\]

As an \(R\)-module, \(R[X]/(H)\) is free with basis \(1,X\). Comparing the \(X\) coefficient in (8) gives \(2m\in24R\), which is exactly (5). ∎

The proof requires characteristic-polynomial integrality only on \(V_2\). Any application of the sufficient criterion with weight-seven primaries requires it on this grade, because a nonzero multiplier of weight \(-12\) has cusp pole at least one. Imposing integrality on additional grades cannot repair the obstruction.

**Corollary.** Suppose each \(Q_{a_i}\) has characteristic polynomial in \(\mathbb Z[X]\), the multipliers \(C_i\) have rational Fourier coefficients, and \(\sum_i C_iA_{a_i}=2J\). If a positive integer \(D\) makes every \(DC_i\) integral, then

\[
\boxed{12\mid D.}
\tag{9}
\]

This follows by applying the theorem to \(DC_i\) and \(m=D\). Equivalently, denominators must contain at least \(2^2\) at the prime 2 and at least \(3\) at the prime 3. The theorem does not assert that denominator 12 is sufficient: the available states may force further denominators.

## Why the norm and the witness cannot remove the obstruction

The explicit Heisenberg witness from [contraction_check.py](contraction_check.py) has

\[
\langle a,a\rangle=11\,377\,920
=2^8\cdot3\cdot5\cdot2963,
\qquad
\alpha_a=-\frac{948160}{1001}.
\]

Thus its norm coefficient is already integral at both 2 and 3. This does not supply an arithmetic normalization: after reduction modulo \(H\), every norm coefficient disappears. The remaining coefficient is \(12t_a\), and the skew integral-characteristic-polynomial condition makes it divisible by 24. The coefficient 2 of \(j\) in the target cannot be obtained in that quotient.

The witness has integer coefficients only in a chosen orthonormal Heisenberg oscillator basis. This note does not promote it to a state in a full Moonshine integral form. Even if that stronger statement and all the required characteristic-polynomial conditions were proved, the theorem would still forbid integral multipliers for an all-weight-seven construction.

Rescaling a primary therefore creates a precise tradeoff. It changes both \(\alpha_a\) and \(t_a\) quadratically. If the rescaled zero mode retains the characteristic-polynomial condition on \(V_2\), (6) remains true and the obstruction survives. If it does not, the sufficient arithmetic criterion is no longer available. Clearing a multiplier denominator multiplies the desired anomaly by the same denominator; it cannot prove the original divisibility without an additional arithmetic argument.

## Boundary of the conclusion

This is an obstruction to the particular sufficient construction, not to the desired signed second moment itself. The actual Moonshine coefficient is \(\dim V_1=0\), so it satisfies the central-charge-24 divisibility statement. The result instead shows that complex generation of the unit ideal by contraction traces is not enough to recover the arithmetic criterion, even on this actual example.

The proof depends on the common polynomial \(H\) for primary weight seven. It does not establish an obstruction for weight thirteen, for combinations of different primary weights, or for a construction whose even trace follows after cancellation despite nonintegral individual multipliers. These possibilities require new arithmetic control. In particular, increasing the cusp pole while keeping every primary at weight seven cannot help.

## Review

A focused independent review passed the characteristic-polynomial implication, integral polynomial-coefficient argument, monic-division proof with arbitrary complex norms, all-pole-order scope, and global denominator corollary. It also independently checked the coefficients 1464 and 142560 in (1). The exact contraction formula and complex-span calculation passed a separate review in the preceding note; the argument here uses only (1), not the span assertion or the Heisenberg witness calculation.
