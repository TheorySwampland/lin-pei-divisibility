# Exact Pauli replication review

Reviewer: Lacia, geometry. Date: 2026-10-06. The complete [entry](../ENTRY.md) and all ten equations and intervening arguments of the [replication candidate](root-pauli-untwisted-replication-2026-10-06.md) were read. The Markdown style skill is applied. **Verdict: PASS with no mathematical correction.** The proof establishes
\[
D_{2n}-D_n\in4096\mathbb Z\qquad(n\equiv2\pmod4)
\]
and the stated four-divisibility of the actual untwisted coefficient once its displayed group average applies. No frozen R16 script, coefficient survey, or numerical baseline was run.

## Product and constant term

Write \(\varphi(q)=\prod_{j\ge1}(1-q^j)\). Then
\[
f(q)=\frac{\varphi(q^2)^2}{\varphi(q)\varphi(q^4)},
\qquad
\prod_{j\text{ odd}}(1-q^j)\prod_{j\ge1}(1+q^j)=1.
\tag{1}
\]
Separating odd and even factors in \(t(-q)\) gives exactly
\(-t(-q)=q^{-1}f(q)^{24}\). Substitution \(q\mapsto-q\) preserves the Laurent constant, so
\[
\operatorname{CT}t^m=(-1)^m[q^m]f(q)^{24m}=(-1)^mD_m.
\tag{2}
\]
For \(m>0\), the exact logarithmic-derivative identity makes \(D_m\) a multiple of 24. This is cancellation in an integer identity, not division of a congruence. For \(m<0\), \(t^m\in q^{-m}\mathbb Z[[q]]\), so its constant is zero; for \(m=0\), the constant is one.

With \(Q=q^{1/2}\), the two products for \(x=t(\tau/2)\) and \(y=t((\tau+1)/2)\) use \(Q\) and \(-Q\). Their product is
\[
xy=-q^{-1}\!
\prod_{j\text{ odd}}(1-q^j)^{-24}
\prod_{j\ge1}(1+q^j)^{-48}
=-t(\tau),
\tag{3}
\]
where (1) gives the last equality. Both the sign and the Laurent degree agree with candidate equation (3).

## Modularity and both cusps

The quotient \(t=\Delta(\tau)/\Delta(2\tau)\) is invariant under \(\Gamma_0(2)\): if \(\gamma=(\begin{smallmatrix}a&b\\c&d\end{smallmatrix})\) has even \(c\), the denominator transforms using the integral determinant-one matrix \((\begin{smallmatrix}a&2b\\c/2&d\end{smallmatrix})\), with the same weight factor as the numerator. The function is holomorphic and nonzero in the upper half-plane. The weight-twelve inversion of \(\Delta\) gives exactly
\[
t\!\left(-\frac1{2\tau}\right)=2^{12}/t(\tau).
\tag{4}
\]

The stated generators \(T:\tau\mapsto\tau+1\), \(U:\tau\mapsto\tau/(2\tau+1)\), and \(-I\) do generate \(\Gamma_0(2)\). For completeness, on a first column \((a,c)\) with \(a\) odd and \(c\) even, left multiplication by a power of \(U\) makes \(|c|<|a|\); parity excludes equality after choosing the nearest multiple of \(2a\). A power of \(T\) then reduces \(a\) modulo \(c\). Repetition ends at \(c=0,a=\pm1\), leaving a translation and a central sign.

Translation interchanges \(x,y\). Under \(U\), their arguments transform respectively by
\[
\begin{pmatrix}1&0\\4&1\end{pmatrix},
\qquad
\begin{pmatrix}3&-1\\4&-1\end{pmatrix}.
\tag{5}
\]
Both matrices have determinant one and belong to \(\Gamma_0(2)\), proving the required invariance of \(x+y\).

There are precisely two cusp classes. A reduced rational cusp with even denominator is in the orbit of infinity; one with odd denominator is in the orbit of zero, by a Bézout matrix with even lower-left entry. The parity distinction is preserved by \(\Gamma_0(2)\). Thus checking the two displayed cusps is sufficient.

At infinity, the exact principal parts are \(t=q^{-1}-24+O(q)\) and \(x+y=-48+O(q)\). At the other cusp use \(W_2\tau=-1/(2\tau)\). The first summand is \(x(W_2\tau)=4096/t(2\tau)\). For the second, set \(z=\tau-1/2\); then
\[
\frac{W_2\tau+1}{2}=\frac{z}{2z+1},
\]
so \(y(W_2\tau)=t(\tau-1/2)\) by \(U\)-invariance. Consequently
\[
(x+y)(W_2\tau)
=\frac{4096}{t(2\tau)}+t(\tau-1/2)
=-q^{-1}-24+O(q).
\tag{6}
\]
The opposing principal part is
\((48+4096/t)(W_2\tau)=48+t(\tau)=q^{-1}+24+O(q)\).
Therefore \(x+y+48+4096/t\) is holomorphic at both cusps and in the upper half-plane, and vanishes at infinity. Compactness of the modular curve proves it is zero. No genus-zero assumption or finite coefficient agreement is substituted for this argument.

## Lucas coefficient and constant extraction

Since \(xy=-t\) and \(x+y=X\), the polynomials \(P_r=x^r+y^r\) obey
\(P_r=XP_{r-1}+tP_{r-2}\), with \(P_0=2,P_1=X\).
Their coefficients at even degree are precisely those in candidate equation (7). In particular the displayed rational expression has the integer form
\[
c_{n,l}
=\binom{n+l}{2l}+\binom{n+l-1}{2l},
\qquad 1\le l\le n.
\tag{7}
\]
This includes \(l=n\), where the second binomial is zero. It also gives
\(c_{n,1}=\binom{n+1}{2}+\binom n2=n^2\); the separate \(l=0\) term has coefficient two.

Both \(x^{2n}\) and \(y^{2n}\) have constant \(C_{2n}\) in their half-integral \(q\)-expansions. Thus their sum has constant \(2C_{2n}\), with no cusp change in the extraction. The leading term \(2t^n\) has constant \(2C_n\). For even \(n\), equation (2) identifies these with \(2D_{2n}\) and \(2D_n\), yielding candidate equation (8) with its exact factor \(1/2\).

## Two-adic valuation and endpoint

The quantity \(X=-48-4096/t\) has coefficients divisible by \(16\). Therefore each \(l\ge2\) contribution after dividing by two lies in \(2^{8l-1}\mathbb Z\), and hence in \(2^{15}\mathbb Z\). The factor \(t^{n-l}\) has integral Laurent coefficients, so it does not reduce this bound.

For \(l=1\), expand its constant coefficient fully:
\[
\frac{n^2}{2}\left(
48^2C_{n-1}
+2\cdot48\cdot4096\,C_{n-2}
+4096^2C_{n-3}\right).
\tag{8}
\]
When \(n\equiv2\pmod4\), \(v_2(n^2/2)=1\). Since \(n-1>0\), \(24\mid C_{n-1}\); the first term therefore has valuation at least \(1+8+3=12\). The remaining terms have valuations at least \(18\) and \(25\), respectively, using only integrality of their constants. These bounds include \(n=2\), where \(C_{n-2}=C_0=1\) and \(C_{n-3}=C_{-1}=0\). No positive-power divisibility is incorrectly applied at those endpoints.

This proves the uniform divisor \(2^{12}\). The asserted sharp case is also exact by two finite binomial expressions, without running a coefficient script:
\[
D_2=\binom{48}{2}=1128,\qquad
D_4=\binom{96}{4}+96^2=3331176,\qquad
D_4-D_2=4096\cdot813.
\tag{9}
\]
The odd quotient proves that \(2^{13}\) cannot replace \(2^{12}\) uniformly.

Finally the proposed actual group average gives
\[
d_n^{\mathrm{untw}}
=D_n+\frac{D_{2n}-D_n}{1024}\in4\mathbb Z.
\tag{10}
\]
The first term is a multiple of 24 and the second a multiple of four. This conclusion is exclusively untwisted. It does not prove the actual normalizer bridge, determine a coherent ground character, or constrain the absolute twisted-sign parity.

## Review

The author checked every equation and both modular cusps, reconstructed the Lucas coefficient from its recurrence, retained the exceptional constant powers, and freshly read this entire saved review. All ten equations of the source pass analytically with no required amendment. The complete [independent review](duality-pauli-untwisted-replication-review-2026-10-06.md) also passes without correction, and the author read that entire saved record. No earlier theorem or computation was reopened.
