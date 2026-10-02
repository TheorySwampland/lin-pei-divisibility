# Genus-three Witt arithmetic for odd n

Status: a constant-term argument proves the required two-adic Witt-image divisor in every weight \(12n\) with \(n\) odd. The proof uses scalar Siegel modularity and Fourier integrality. Independent identity audit and whole-note review passed.

## Theorem

Write \(R=\mathbb Z_{(2)}\), let \(n\) be a positive odd integer, and let
\[
F\in M_{12n}(\operatorname{Sp}_6(\mathbb Z))_R.
\]
The subscript means that every Siegel Fourier coefficient belongs to \(R\). Set \(W=W_3(F)\), the restriction to the full diagonal. There is a unique polynomial
\[
W=(\Delta_1\Delta_2\Delta_3)^nP(j_1,j_2,j_3),
\qquad P\in R[j_1,j_2,j_3],\qquad \deg_{j_i}P\le n.
\tag{1}
\]
Define \(\lambda_n(F)=P(0,0,0)\). Then
\[
\boxed{\lambda_n(F)\in16R.}
\tag{2}
\]
Indeed, the elliptic basis \(E_4^{3m}\Delta^{n-m}\), \(0\le m\le n\), has an integral unit-triangular matrix of initial Fourier coefficients when ordered by vanishing order. Applying this basis in each variable proves the integrality assertion in (1).

## Taylor coefficient

Put \(k=12n\), write \(Z_{ii}=\tau_i\), \(Z_{ij}=z_{ij}\), and use \(x_{ij}=2\pi i z_{ij}\). Define
\[
A_{ij}=[x_{ij}^2]F,
\qquad C=[x_{12}x_{13}x_{23}]F,
\qquad D_i=q_i\frac{\partial}{\partial q_i}.
\tag{3}
\]
All unlisted off-diagonal exponents in these coefficients are zero. In the Fourier convention
\[
F(Z)=\sum_{T\ge0}a(T)e^{2\pi i\operatorname{tr}(TZ)},
\qquad r_{ij}=2T_{ij}\in\mathbb Z,
\]
one has
\[
C=\sum_T r_{12}r_{13}r_{23}a(T)
q_1^{T_{11}}q_2^{T_{22}}q_3^{T_{33}}.
\tag{4}
\]
The four coordinate-sign transformations, modulo the simultaneous sign change, act freely on the terms with \(r_{12}r_{13}r_{23}\ne0\). Their product and \(a(T)\) are invariant, since \(k\) is even. Thus
\[
\boxed{C/4\in R[[q_1,q_2,q_3]].}
\tag{5}
\]

For distinct \(i,j,l\), define
\[
H_{ij}=A_{ij}-\frac1kD_iD_jW,
\qquad
B=C-\frac2k\sum_iD_iA_{jl}+\frac4{k^2}D_1D_2D_3W,
\tag{6}
\]
where \(\{j,l\}\) is the complement of \(\{i\}\) in the sum. The form \(H_{ij}\) is separately modular of weights \(k+2,k+2\) in variables \(i,j\) and weight \(k\) in the remaining variable. The form \(B\) is separately modular of weight \(k+2\) in all three variables.

Here is a direct normalization check. For a partial elliptic transformation in variable \(i\), put \(J_i=c\tau_i+d\) and \(u_i=c/(2\pi iJ_i)\). After dividing by the relevant weight factor, the anomalies are
\[
A_{ij}\longmapsto A_{ij}+u_iD_jW,
\qquad
C\longmapsto C+2u_iA_{jl}.
\tag{7}
\]
These follow by expanding the Siegel transformation: \(x_{ij}\mapsto x_{ij}/J_i\), while \(x_{jl}\mapsto x_{jl}-u_ix_{ij}x_{il}\). The second term in (7) comes from the square in \(A_{jl}x_{jl}^2\). The derivative of a modular form of weight \(k\) in variable \(i\) has anomaly \(ku_i\) times that form. Substitution in (6) cancels every anomaly, proving the stated modularity. Rearranging (6) gives
\[
C=B+\frac2k\sum_iD_iH_{jl}
+\frac2{k^2}D_1D_2D_3W.
\tag{8}
\]

## Constant term

Every weakly holomorphic elliptic modular form of weight two has zero Fourier constant term. In fact,
\[
M_2^!=\frac{E_4^2E_6}{\Delta}\,\mathbb Q[j]
=D\mathbb Q[j],
\qquad Dj=-\frac{E_4^2E_6}{\Delta},
\tag{9}
\]
where equality is as vector spaces. The same assertion holds after scalar extension.

Divide (8) by \((\Delta_1\Delta_2\Delta_3)^n\) and take the constant term in all three variables. The term involving \(B\) vanishes by (9). Each term involving \(D_iH_{jl}\) also vanishes, because it has weak modular weight two in variable \(j\). Finally, integration by parts in formal Laurent series gives
\[
\operatorname{CT}\!\left(\frac{Df}{\Delta^n}\right)
=n\operatorname{CT}\!\left(\frac{E_2f}{\Delta^n}\right),
\tag{10}
\]
using \(D\Delta=E_2\Delta\).

Let \(L:\mathbb Q[j]\to\mathbb Q\) be the linear functional
\[
L(j^m)=\operatorname{CT}(E_2j^m).
\]
Equations (1), (5), (8), and (10) give the exact identity
\[
\boxed{
\operatorname{CT}_{q_1,q_2,q_3}
\frac{C}{4(\Delta_1\Delta_2\Delta_3)^n}
=\frac n{288}L^{\otimes3}(P)\in R.
}
\tag{11}
\]
The left side belongs to \(R\) because \(\Delta^{-n}\) is an integral Laurent series. No integrality is asserted for \(H_{ij}\) or \(B\).

Now \(L(1)=1\), and
\[
L(j^m)\in720\mathbb Z\qquad(m\ge1).
\tag{12}
\]
To prove (12), note that \(E_4^3-1\in720\mathbb Z[[q]]\), so \(U=D(E_4^3)/720\) is integral. The Ramanujan identities give
\[
E_2j^m+\frac1mD(j^m)
=720U\frac{E_4^{3m-3}}{\Delta^m}.
\tag{13}
\]
The right side has integral Laurent coefficients after division by 720, while the derivative on the left has zero constant term. This proves (12).

Every nonconstant monomial of \(P\) therefore contributes a multiple of 720 to \(L^{\otimes3}(P)\), with coefficients in \(R\). Consequently
\[
L^{\otimes3}(P)\equiv P(0,0,0)\pmod{16R}.
\tag{14}
\]
Since \(n\) is odd, (11) forces \(L^{\otimes3}(P)\in32R\). Combining this with (14) proves (2).

## Scope

If \(W_3(F)=f^{\otimes3}\), where \(f=\Delta^nQ(j)\) and \(Q\in\mathbb Z[j]\), then \(\lambda_n(F)=Q(0)^3\). For odd \(n\), the theorem implies \(4\mid Q(0)\).

For every positive \(n\), full Fourier integrality at both two and three of an actual normalized genus-three VOA form, together with its usual genus-two boundary and diagonal factorization, therefore implies the complete Lin–Pei divisor
\[
\frac{12}{\gcd(12,n)}\mid\dim V_n.
\]
Indeed, the Siegel boundary inherits Fourier integrality at these primes. The [genus-two theorem](genus-two-arithmetic.md#conditional-theorem) supplies the full divisor for even \(n\), and its three-part for odd \(n\); the present theorem supplies \(4\mid Q(0)\) when \(n\) is odd. The [character constant-term lemma](modular-route.md#constant-term-lemma) transfers these divisors from \(Q(0)\) to \(\dim V_n\).

The theorem is unconditional for scalar Siegel modular forms with the stated Fourier integrality. Applying it to a normalized genus-three VOA form still requires that arithmetic premise and diagonal factorization. It does not establish Fourier integrality for actual VOAs. The stronger divisors \(32\) in [weight 12](genus-three-arithmetic.md) and [weight 36](genus-three-weight36.md) remain separate refinements; the present argument proves the divisor 16 uniformly for every odd \(n\).

The [actual nonintegrality theorem](genus-two-nonintegrality.md) proves that this full Fourier-integrality premise is false universally, already on the genus-two boundary, with unbounded denominators at two and three. Thus the corollary is conditional and does not settle the original VOA problem.

## Review

Independent audit checked the coordinate-sign orbit, every partial-transformation factor, the elliptic integral basis, and the constant-term identity (13). A second derivation identifies the top \(E_{2,1}E_{2,2}E_{2,3}\) coefficient of \(C\) as \(nW/72\); lower-depth terms vanish under the same constant-term operation and give (11). Whole-note review passed the complete proof, the derivative weights in (6)–(8), and the stated scope. The integrating reviewer independently passed the full proof, including the diagonal period shifts in the partial Siegel transformation.
