# Universal arithmetic in the first genus-three coefficient box

Status: every universally integral polynomial-weighted linear statistic in the first genus-three Fourier box depends only on the elliptic data \(N=\dim V_1\) and \(c\). The same result holds for universal integrality at one fixed prime. The proof uses actual holomorphic VOAs and their now-established [unique genus-three Siegel forms](genus-three-siegel-descent.md). Two independent whole-note reviews passed.

## Coefficient reduction

Let \(V\) range over strongly rational holomorphic VOAs of central charge \(c=24n>0\), and let \(F_V\) be its Heisenberg-normalized genus-three Siegel form. Put
\[
D=N-c,\qquad K_1=\operatorname{Tr}A,\qquad
S=\frac12\operatorname{Tr}(A^2),
\tag{1}
\]
where \(A\) is the Killing form on \(V_1\) with one index raised by the current form, as defined in the [triangle calculation](genus-three-triangle-nonintegrality.md).

Consider all positive-semidefinite half-integral symmetric \(3\times3\) indices \(T\) with \(T_{ii}\in\{0,1\}\). Identifying coefficients under \(\operatorname{GL}_3(\mathbb Z)\) leaves seven orbits, with representatives one half the Gram matrices of
\[
0,\quad A_1\oplus0^2,\quad A_2\oplus0,\quad
A_1^2\oplus0,\quad A_3,\quad A_2\oplus A_1,\quad A_1^3.
\]
Write the corresponding coefficients as
\(a_0,a_1,a_A,a_{11},a_3,a_{21},a_{111}\). Then
\[
\begin{aligned}
a_0&=1,\qquad a_1=D,\\
a_A&=K_1-6D,\\
a_{11}&=D^2+10D-2K_1,\\
a_3&=S-6K_1+24D,\\
a_{21}&=(D+30)K_1-6S-6D^2-108D,\\
a_{111}&=D^3+30D^2+296D-(6D+88)K_1+20S.
\end{aligned}
\tag{2}
\]

The first four formulas are the [genus-two boundary coefficients](genus-two-box-one-obstruction.md), and the fifth is the triangle theorem. The remaining formulas follow from restriction identities, with the following exact orbit counts.

If a diagonal entry of a positive-semidefinite \(T\) is zero, its row is zero. For diagonal \((1,1,1)\), put \(r_{ij}=2T_{ij}\). Positivity requires \(|r_{ij}|\le2\) and
\[
\det(2T)=8-2(r_{12}^2+r_{13}^2+r_{23}^2)
+2r_{12}r_{13}r_{23}\ge0.
\tag{3}
\]
The possibilities are exactly the following; patterns are absolute off-diagonal values up to permutation, with the sign of the product specified when nonzero.

| Orbit | Pattern | Multiplicity |
| --- | --- | ---: |
| \(A_1\oplus0^2\) | \((2,2,2)\), positive product | 4 |
| \(A_1^2\oplus0\) | \((2,0,0)\) | 6 |
| \(A_2\oplus0\) | \((2,1,1)\), positive product; \((1,1,1)\), negative product | 16 |
| \(A_3\) | \((1,1,0)\); \((1,1,1)\), positive product | 16 |
| \(A_2\oplus A_1\) | \((1,0,0)\) | 6 |
| \(A_1^3\) | \((0,0,0)\) | 1 |

Coordinate signs, permutations, and integral basis changes identify each row with its stated representative. With \(r_{12}=1\) fixed, the counts are six occurrences of \(A_2\oplus0\), six of \(A_3\), and one of \(A_2\oplus A_1\). The factorization \(W_{2,1}F_V=F_{V,2}\otimes F_{V,1}\), taking diagonal coefficient \((1,1,1)\) and \(r_{12}=1\), therefore gives
\[
Da_A=6a_A+6a_3+a_{21}.
\tag{4}
\]
Full diagonal factorization gives
\[
D^3=4D+6a_{11}+16a_A+16a_3+6a_{21}+a_{111}.
\tag{5}
\]
Substituting the first five formulas of (2) into (4)–(5) proves the last two.

## Universal arithmetic theorem

Let \(\mathscr R\) be either \(\mathbb Z\) or \(\mathbb Z_{(p)}\) for one fixed prime \(p\). Choose fixed weights
\(\alpha_0,\alpha_1,\alpha_A,\alpha_{11},\alpha_3,\alpha_{21},\alpha_{111}\in\mathscr R[N,c]\), and form
\[
\mathcal L(V)=\sum_j\alpha_j(N,c)a_j(F_V).
\]
Equation (2) reduces this statistic to
\[
\mathcal L(V)=Q(N,c)+P_1(N,c)K_1+P_2(N,c)S,
\tag{6}
\]
with \(Q,P_1,P_2\in\mathscr R[N,c]\), where
\[
\begin{aligned}
P_1&=\alpha_A-2\alpha_{11}-6\alpha_3
+(D+30)\alpha_{21}-(6D+88)\alpha_{111},\\
P_2&=\alpha_3-6\alpha_{21}+20\alpha_{111}.
\end{aligned}
\tag{7}
\]

**Theorem.** The value \(\mathcal L(V)\) belongs to \(\mathscr R\) for every actual VOA in the stated class if and only if \(P_1=P_2=0\) as polynomials. Thus every universal statistic of this kind reduces to a polynomial in \(N,c\) over the same coefficient ring.

Use the actual family \(V_{\ell,m,k}\) constructed and audited in the genus-two box note, for every \(\ell\ge1,m\ge2,k\ge0\). Its currents and charge are
\[
(V_{\ell,m,k})_1=A_{1,4m}^{12\ell},\qquad
N=36\ell,\qquad c=24(\ell m+k).
\]
On each simple summand, \(A\) has eigenvalue \(1/m\). Therefore
\[
K_1=\frac{36\ell}{m},\qquad
S=\frac{18\ell}{m^2}.
\tag{8}
\]
The descent lemma ensures that all these actual VOAs have the genus-three forms used in (6).

First take \(\mathscr R=\mathbb Z_{(p)}\). Since \(Q(N,c)\) is already \(p\)-integral, universal integrality and (8), with \(m=p^a\), imply
\[
36\ell mP_1\bigl(36\ell,24(\ell m+k)\bigr)
+18\ell P_2\bigl(36\ell,24(\ell m+k)\bigr)
\in m^2\mathbb Z_{(p)}.
\tag{9}
\]
Reducing modulo \(m\mathbb Z_{(p)}\), and using polynomial evaluation at \(c\equiv24k\pmod m\), gives
\[
18\ell P_2(36\ell,24k)\in p^a\mathbb Z_{(p)}
\qquad\text{for every }a\ge1.
\tag{10}
\]
For fixed \(\ell,k\), the left side is independent of \(a\), so it is zero. Varying \(k\ge0\), then \(\ell\ge1\), proves \(P_2=0\) by polynomial vanishing on the infinite grid. This argument does not divide modulo \(p\) by \(18\ell\); it uses its nonzero value only after the intersection of all \(p^a\mathbb Z_{(p)}\) has forced an exact zero.

With \(P_2=0\), the same argument at order \(m\) gives
\[
36\ell P_1(36\ell,24k)\in p^a\mathbb Z_{(p)}
\qquad(a\ge1),
\]
and hence \(P_1=0\). Conversely, these two polynomial identities reduce (6) to \(Q(N,c)\in\mathbb Z_{(p)}\). This proves the local theorem. For integer weights, universal integer integrality implies integrality at any fixed prime, so the same necessity applies; the converse follows because \(Q\in\mathbb Z[N,c]\).

For constant weights, (7) vanishes precisely when
\[
\alpha_{21}=6\alpha_{111},\qquad
\alpha_3=16\alpha_{111},\qquad
\alpha_A=2\alpha_{11}+4\alpha_{111}.
\tag{11}
\]
The resulting universal statistics are exactly the \(\mathscr R\)-span of \(1,D,D^2,D^3\).

## Individual coefficient at fixed charge

Suppose an integer multiplier \(f(n)\) makes the individual coefficient \(a_3(F_V)\) integral for every actual VOA of charge \(24n\). The same conclusion below holds if it instead clears the individual triangle coefficient \([q_1q_2q_3]\mathcal C_V/4\), where \(\mathcal C_V=[x_{12}x_{13}x_{23}]F_V\).

For each \(2\le m\le n\), use \(V_{1,m,n-m}\). Equations (2) and (8), and the triangle theorem, give
\[
a_3=\frac{18}{m^2}-\frac{216}{m}+24D,
\qquad
[q_1q_2q_3]\frac{\mathcal C_V}{4}
=\frac{18}{m^2}-\frac{36}{m}+2D.
\tag{12}
\]
Each rational number has exact reduced denominator \(m^2/\gcd(m^2,18)\): its nonintegral numerator is respectively \(18(1-12m)\) or \(18(1-2m)\), and the parenthesized factor is coprime to \(m\). Taking the least common multiple over \(2\le m\le n\) proves
\[
\boxed{
\frac{L_n^2}{\gcd(L_n^2,18)}\mid f(n),
\qquad L_n=\operatorname{lcm}(1,\ldots,n).
}
\tag{13}
\]
For \(n=1\), this is the vacuous divisor one. For \(n\ge4\), it forces \(8\mid f(n)\); for \(n\ge9\), it also forces \(3\mid f(n)\). This is a necessary denominator cost for either individual statistic. It is not a bound on multipliers for arbitrary linear combinations, whose denominators can cancel.

## Scope

The universal theorem concerns fixed linear statistics supported in the box \(T_{ii}\le1\), with weights polynomial in \(N,c\) over the stated ring, required to be integral across all positive charges \(24n\). It includes the positive-definite genus-three indices in that box. It does not exclude useful larger-box statistics, nonpolynomial weights, nonlinear combinations, or additional arithmetic confined to a fixed central charge. The fixed-charge conclusion (13) concerns only its two specified individual statistics. These results obstruct arithmetic premises for a proposed proof; they neither prove nor disprove Lin–Pei.

## Review

Two independent reviewers passed the complete saved universal theorem. Both checked the orbit counts, coefficient reduction, exact factorization, actual family, prime-local proof at two and three as well as other primes, constant-weight corollary, and all-charge scope. One exhaustive integer audit found all 68 positive-semidefinite indices in seven classes and checked an explicit unimodular congruence to a representative for each index. The other independently enumerated the same box and both restriction slices, then separately passed the added fixed-charge section (12)–(13), its exact denominators, and its restricted scope. No mathematical correction was required.
