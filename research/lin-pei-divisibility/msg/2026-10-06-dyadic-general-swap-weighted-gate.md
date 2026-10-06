# General exchange weighted coset gate

This bounded audit treats an actual factorization \(P=P_0\perp P_0\) in the [ordinary even residue branch](../work/order-eight-even-fourth-residue.md), with the involution exchanging the factors, where \(P_0\) is positive definite even unimodular of rank \(r>0\), \(8\mid r\). It verifies the precise theta reduction and its direct opposite-cusp transform. It does not establish cancellation for arbitrary \(P_0\), and does not address a specific rank-sixteen lattice.

Retain the [actual equivariant quadratic coupling](2026-10-06-even-fourth-finite-coupling.md)

\[
U=P_0/2P_0,\qquad
f:U\perp U\xrightarrow{\sim}E_1\perp E_2\subset J/2J,
\qquad J/2J=E_1\perp E_2\perp H,
\]

where \(J\) is even unimodular of rank \(24m\), \(\iota^2=-1\), and \(\bar\iota\) exchanges the two factors. The actual branch has \(m>0\) odd and \(r\le12m\). Since \(8\mid r\), equality is impossible, so \(r<12m\).

Write

\[
\Theta=\Theta_{P_0},\qquad
\theta_a(\tau)=\sum_{x\in a+2P_0}q^{x^2/2},\qquad
\Gamma_{ab}(\tau)=\vartheta_{J,f(a,b)}(\tau),
\]

and define

\[
W(\tau)=\sum_{a\ne0}\theta_a(\tau)\Gamma_{a0}(\tau),
\qquad \beta=W/4.
\tag{1}
\]

The coordinate identification makes \(\Gamma_{ab}=\Gamma_{ba}\) under the actual \(\iota\). Every nonzero \(\theta_a\) and \(\Gamma_{a0}\) has even coefficients by antipodal pairing, and their norm parities agree. Consequently \(\beta\in\mathbb Z[[q^2]]\), with zero constant coefficient.

## Exact layer reduction

The exact dual formula is

\[
\Theta_{Q^*}(\tau)
=\sum_{a,b\in U}
\theta_a(\tau/4)\theta_b(\tau/4)\Gamma_{ab}(\tau/4).
\tag{2}
\]

All terms with \(a,b\ne0\) vanish modulo sixteen, without any uniformity assumption on the \(\theta_a\). Indeed write \(\theta_a=2\alpha_a\), with integral \(\alpha_a\). For a nonzero vector \(y\) in the union of these \(J\)-cosets, its \(\iota\)-orbit has four elements, and its labels alternate between \((a,b)\) and \((b,a)\). The formal weight \(\alpha_a\alpha_b\) is unchanged along that orbit. Thus the weighted sum is divisible by four, and the two extracted factors of two give sixteen.

Equivalently, an off-diagonal pair of labels contributes \(2\theta_a\theta_b\Gamma_{ab}\), with divisors \(2\), \(4\), and \(2\), while a diagonal label has \(\theta_a^2\in4\mathbb Z[[q]]\) and an individually \(\iota\)-stable coset theta series in \(4\mathbb Z[[q]]\). Both cases give the same divisor.

The zero-zero term in (2) is exactly \(\Theta(\tau)^2\Theta_J(\tau)\). The two single-nonzero families combine by exchange. Therefore

\[
\Theta_{Q^*}-\Theta_J
\equiv(\Theta^2-1)\Theta_J+2\Theta W(\tau/4)
\pmod{16}.
\tag{3}
\]

There is a further coefficientwise simplification. Antipodal pairing gives \(\Theta\equiv1\pmod2\), hence \(\Theta^2-1\in4\mathbb Z[[q]]\). The free fourvolution orbits give \(\Theta_J\equiv1\pmod4\), and (1) gives \(W\in4\mathbb Z[[q^2]]\). Thus

\[
\boxed{
\Theta_{Q^*}-\Theta_J
\equiv\Theta^2-1+2W(\tau/4)\pmod{16}.
}
\tag{4}
\]

These are coefficientwise congruences in the common fractional-power series ring.

## Pure critical term

The pure term in (4) has zero critical contribution modulo sixteen throughout the actual parameter range:

\[
\operatorname{CT}\bigl[\Delta^{-m}(\Theta^2-1)\bigr]
\equiv0\pmod{16}.
\tag{5}
\]

To verify this independently, \(\Theta^2\) is the theta series of the even unimodular lattice \(P_0^2\), of rank \(2r\). Its triangular expansion is

\[
\Theta^2=E_4^{r/4}
+\sum_{i=1}^{\lfloor r/12\rfloor}
a_iE_4^{r/4-3i}\Delta^i,
\qquad a_i\in4\mathbb Z.
\]

The four-divisibility follows by triangular induction from \(\Theta^2\equiv1\pmod4\). Modulo sixteen, the \(E_4\) factors may be replaced by one. Since \(r<12m\), every surviving \(i\) is strictly smaller than \(m\). Each constant \(\operatorname{CT}\Delta^{i-m}\) is divisible by twenty-four, by exact logarithmic differentiation. Multiplication by \(a_i\) proves (5).

For the [actual critical dual difference](2026-10-06-arithmetic-even-dual-theta-gate.md)

\[
\mathcal D=\operatorname{CT}\bigl[\Delta^{-m}(\Theta_{Q^*}-\Theta_J)\bigr],
\]

equations (1), (4), and (5) give

\[
\boxed{
\mathcal D/8\equiv
\operatorname{CT}\bigl[\Delta(4\tau)^{-m}\beta(\tau)\bigr]
\pmod2.
}
\tag{6}
\]

In particular \(\mathcal D\) is divisible by eight. The replacement \(\tau\mapsto4\tau\) preserves the constant coefficient.

## Integral weighted coefficient

Put \(\kappa=r/8\) and \(L_0=\kappa+3m\). The form \(\beta\) has weight \(r/2+12m=4L_0\) on \(\Gamma_0(4)\), only even powers of \(q\), and zero constant term. Using the established weight-two forms \(B,C\), its unique integral triangular expansion is

\[
\beta=\sum_{a=1}^{L_0}b_{2a}C^{2L_0-2a}B^{2a},
\qquad b_{2a}\in\mathbb Z.
\tag{7}
\]

Modulo two, \(C\equiv1\), \(B\equiv\Delta\), and \(\Delta(4\tau)\equiv\Delta^4\). Positive powers of \(\Delta\) have zero constant, while negative powers have even constant. Consequently (6) becomes

\[
\boxed{
\mathcal D/8\equiv b_{4m}\pmod2.
}
\tag{8}
\]

The target index \(2m\) lies in the allowed range of (7). This is the precise remaining weighted-coset coefficient. No equality among the individual nonzero \(\theta_a\) has been used.

## Direct opposite cusp

Identify \(E_1\) with \(U\), and let \(p_1:J/2J\to U\) be its orthogonal projection under this identification. Define the actual matching lattice

\[
M=\{(x,y)\in P_0\perp J:\bar x=p_1\bar y\}.
\tag{9}
\]

It is an even integral lattice of index \(2^r\) in \(P_0\perp J\). Its matching condition is not assumed invariant under \(\iota\) on the \(J\)-coordinate alone.

The Poisson transform of a coset on \(P_0\) has factor \(2^{-r}\), and that on \(J\) has factor \(2^{-24m}\). Their signature phases are both one, since the respective weights are multiples of four. Summing over all labels in \(U\) gives

\[
\sum_{a\in U}(-1)^{b(a,\bar x+p_1\bar y)}
=2^r\mathbf1_{\{\bar x=p_1\bar y\}}.
\]

Subtracting the zero label therefore proves the exact transformation

\[
W|_{r/2+12m}S
=2^{-r-24m}
\left(2^r\Theta_M(\tau/4)
-\Theta(\tau/4)\Theta_J(\tau/4)\right).
\tag{10}
\]

In particular, for \(q'=e^{2\pi i\tau/4}\), the normalized opposite cusp of \(\beta\) is

\[
\mathcal R:=2^{r+24m+2}(\beta|S)
=2^r\Theta_M(\tau/4)
-\Theta(\tau/4)\Theta_J(\tau/4),
\tag{11}
\]

with constant \(2^r-1\). The immediate orbit congruence is

\[
\mathcal R\equiv-\Theta(\tau/4)\pmod4.
\tag{12}
\]

In particular \(\mathcal R\in(2^r-1)+2q'\mathbb Z[[q']]\); its positive coefficients are not being asserted divisible by four. Antipodal pairing alone gives only \(\Theta\equiv1\pmod2\).

This is a matching-condition theta transform. The [proved eight-dimensional quadratic-sign transform](../work/order-eight-even-rank-eight.md#actual-opposite-cusp) does not follow for general nonuniform coset weights.

One can track the difference in the same cusp basis. Put \(K_0=C^2-64B^2\) and expand

\[
\beta=\sum_{a=1}^{L_0}c_aB^{2a}K_0^{L_0-a},
\qquad c_a\in\mathbb Z,
\qquad c_a\equiv b_{2a}\pmod2.
\]

With \(B'=B(\tau/4)\), \(C'=C(\tau/4)\), and
\(z=B'(C'+8B')/(C'-8B')^2\), equation (11) has prefactor \((C'-8B')^{2L_0}\) and transformed coefficients

\[
d_t=2^{12t-4\kappa-12m+2}c_{L_0-t},
\qquad 0\le t\le L_0-1.
\tag{13}
\]

The desired coefficient \(c_{2m}\) occurs at \(t=\kappa+m\), where

\[
d_{\kappa+m}=2^{r+2}c_{2m}.
\tag{14}
\]

The low-order congruence (12) does not supply the additional factor of two needed in (14). This observation identifies a limit of the direct calculation, not a proof that no stronger cusp constraint exists.

## Formal quotient limitation

A natural normalization is

\[
\gamma(\tau)=\frac{\beta(\tau)}{\Theta(4\tau)}.
\]

As a formal series, \(\gamma\) is integral and even in \(q\); its denominator has constant coefficient one. Also \(\gamma\equiv\beta\pmod2\), and its modular weight is \(12m\). The exact transformation is

\[
2^{24m+2}(\gamma|_{12m}S)
=\frac{2^r\Theta_M(\tau/4)
-\Theta(\tau/4)\Theta_J(\tau/4)}{\Theta(\tau/4)}
\in(2^r-1)+4q'\mathbb Z[[q']].
\tag{15}
\]

This is a valid formal cusp identity. However, \(\gamma\) is a quotient of modular forms and may have poles at zeros of \(\Theta(4\tau)\). Holomorphic divisibility of \(\beta\) by that denominator has not been proved. Thus one cannot conclude that \(\gamma\) belongs to the finite holomorphic \(C,B\) polynomial space, or apply the earlier finite-basis argument to it on that basis alone.

The present audit stops at the actual weighted condition (8). It neither substitutes the uniform \(E_8\) coset identities for a general \(P_0\), nor claims that the formal quotient proves or disproves cancellation.

## Review

The author independently derived the complete layer reduction, the pure critical divisor, the weighted coefficient and both exact transforms, then read back the entire saved note. The general_swap_coset_check agent separately verified the weighted four-orbit divisor without uniform coset series, recomputed (10) and (15), and identified the same unproved holomorphic-divisibility step. The arithmetic supervisor independently derived the pure-term cancellation and the remaining weighted constant, then freshly read and passed the complete saved note, including all fifteen numbered displays. The final explicit \(r>0\) and prerequisite links clarify the existing scope without changing the mathematics. Mathematical status: **PASS** for the reductions and identities above; the parity in (8) remains open for arbitrary \(P_0\). This bounded audit is complete and frozen.
