# Full genus-two Witt image for balanced order nine

The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this bounded continuation. The Markdown style skill is applied. This note determines the entire \(3\)-local Witt image at weight \(12n\), including mixed coefficients, and applies it to the actual [cube-fixed companion](order-nine-cube-companion.md). Its conclusion is an obstruction to this arithmetic test: the full genus-two image condition and both standard boundary restrictions allow every integral elliptic cusp perturbation at the prime three.

The modular models constructed below are not asserted to be actual lattices or compatible lifts in every genus. The residual divisibility problem in the [shell criterion](order-nine-balanced-shell.md) remains open.

## Exact image

Put \(R=\mathbb Z_{(3)}\), \(A=E_4^3\), and define

\[
X=A\otimes A,\qquad
Y=A\otimes\Delta+\Delta\otimes A,\qquad
Z=\Delta\otimes\Delta.
\tag{1}
\]

Regard all three symbols as having degree one. The symmetric tensor space \(\operatorname{Sym}^2 M_{12n}(\mathrm{SL}_2(\mathbb Z))_R\) identifies with \(R[X,Y,Z]_n\). Under this identification,

\[
\boxed{
W\!\left(M_{12n}(\mathrm{Sp}_4(\mathbb Z))_R\right)
=
\left\{F\in R[X,Y,Z]_n:
\overline{F}(0,Y,Z)\in\mathbb F_3[Y,Z^3]\right\}.}
\tag{2}
\]

The bar denotes reduction modulo three. In particular, the full cokernel is

\[
\boxed{\operatorname{coker}W
\cong (R/3R)^{\,n-\lfloor n/3\rfloor}.}
\tag{3}
\]

Thus there are mixed congruences, but no further powers of three occur in the integral image obstruction.

## Tensor coordinate

The forms \(A^{n-i}\Delta^i\), \(0\leq i\leq n\), are an integral triangular basis of \(M_{12n}\): their leading terms are \(q^i\), and the usual rational dimension is \(n+1\). Successively subtracting the leading coefficients proves the same assertion over \(R\).

Write \(A_1,A_2,\Delta_1,\Delta_2\) for the two factors. A symmetric off-diagonal basis tensor, with \(i<j\), is

\[
X^{n-j}Z^i\left(s^{j-i}+t^{j-i}\right),
\qquad
s=A_1\Delta_2,\quad t=\Delta_1A_2,\quad
s+t=Y,\quad st=XZ.
\tag{4}
\]

The power sums in (4) belong to \(R[X,Y,Z]\), by the recurrence \(p_d=Yp_{d-1}-XZp_{d-2}\), starting with \(p_0=2\) and \(p_1=Y\). The diagonal basis tensors are \(X^{n-i}Z^i\). These expressions prove surjectivity from \(R[X,Y,Z]_n\) onto the symmetric tensor space. The two free modules have the same rank \((n+1)(n+2)/2\), and the coordinate substitution is injective over the fraction field. This proves the identification used in (2). In particular, the coefficients in (2) are exact integral tensor coordinates, not a specialization of analytic values.

## Generator proof

Use the primitive integral Igusa generators of the [genus-two arithmetic note](genus-two-arithmetic.md). Their definitions and integral generation are given in [Kikuta, Section 2.4 and Theorem 2.2](https://arxiv.org/pdf/1903.12036#page=6). Put \(u=E_4\otimes E_4\) and \(v=E_6\otimes E_6\). The Witt formulas in [Kikuta–Takemori, Section 4.3](https://arxiv.org/html/1508.01610#S4.SS3), together with those definitions, give:

| Generator | Witt image |
| --- | --- |
| \(X_4,X_6,X_{10}\) | \(u,v,0\) |
| \(Y_{12}\) | \(Y\) |
| \(X_{12},X_{24},X_{36},X_{48}\) | \(12Z,6Z^2,4Z^3,3Z^4\) |
| \(X_{16},X_{28},X_{40}\) | \(uZ,uZ^2,uZ^3\) |
| \(X_{18},X_{30},X_{42}\) | \(vZ,vZ^2,vZ^3\) |

The elliptic relation gives

\[
u^3=X,\qquad v^2=X-1728Y+1728^2Z.
\tag{5}
\]

A surviving generator monomial has image equal to an integer coefficient times \(u^\alpha v^\beta Y^bZ^c\). Its weight condition is \(4\alpha+6\beta+12(b+c)=12n\); hence \(\beta\) is even and \(\alpha\) is divisible by three. Modulo three, (5) turns any monomial containing \(u\) or \(v\) into a multiple of \(X\). A monomial containing neither can survive modulo three only through \(Y\) and \(4Z^3\): the other pure \(Z\) generators have a factor of three. This proves the inclusion from left to right in (2).

For the reverse inclusion, the following are explicit \(R\)-integral lifts:

\[
\begin{array}{c|c}
\text{tensor}&\text{Siegel lift}\\ \hline
X&X_4^3\\
Y&Y_{12}\\
Z^3&X_{36}/4\\
XZ&X_4^2X_{16}\\
XZ^2&X_4^2X_{28}\\
3Z&X_{12}/4\\
3Z^2&X_{24}/2.
\end{array}
\tag{6}
\]

Multiplication by \(Z^3\) lifts \(XZ^c\) for every \(c\geq0\), and also \(3Z^c\) for every \(c\geq0\). Multiplication by \(X\) and \(Y\) then lifts every monomial containing \(X\), every \(Y^bZ^{3c}\), and three times every monomial. These are exactly the coefficient conditions on the right of (2).

The missing residue classes have independent representatives \(Y^{n-c}Z^c\) for \(1\leq c\leq n\) and \(3\nmid c\). Each is killed by three in the cokernel. Their count proves (3). This is an exact image calculation over \(R\), so it excludes additional higher \(3\)-adic restrictions from Witt-image membership.

## Actual companion input

Retain the actual balanced parameters

\[
n=3a+c,\qquad c>0,\qquad
K=J(9),\qquad \operatorname{rank}J=8a.
\tag{7}
\]

Let \(f_{\mathrm a}=\Theta_{L_{\mathrm a}}\). Every nonfixed vector of \(L_{\mathrm a}\) has orbit length three or nine under its order-nine isometry, so
\(f_{\mathrm a}\equiv\Theta_J(q^9)\pmod3\).
Write

\[
f_{\mathrm a}=\sum_{i=0}^{n}a_i A^{n-i}\Delta^i,
\qquad
\Theta_J=\sum_{j=0}^{\lfloor a/3\rfloor}
d_jE_4^{a-3j}\Delta^j.
\tag{8}
\]

Both expansions are integral. Since \(E_4\equiv1\pmod3\) and \(\Delta(q^9)\equiv\Delta(q)^9\pmod3\), their reductions give

\[
\sum_i\overline a_i\Delta^i
=\sum_j\overline d_j\Delta^{9j},
\qquad
\overline a_i=0\ \text{unless }9\mid i
\text{ and }i\leq 9\lfloor a/3\rfloor\leq3a<n.
\tag{9}
\]

Coefficient comparison is valid because \(\Delta=q+O(q^2)\): distinct polynomials in \(\Delta\) have distinct formal \(q\)-series. In particular, \(\overline a_n=0\), and every nonzero index appearing modulo three is divisible by three. This uses the actual fixed-lattice input, beyond the single fact that \(P_{L_{\mathrm a}}(0)\) is divisible by 27.

For the original actual lattice, equality of the embedded cube-fixed lattice gives
\(H_2=(\Theta_L^{(2)}-\Theta_{L_{\mathrm a}}^{(2)})/9\) with integral Fourier coefficients. Indeed, a pair outside \(F^2\) has a nine-element diagonal orbit, while the pairs in the common \(F^2\) cancel. Thus the test studied here applies to a genuinely integral genus-two form.

## Full boundary obstruction

Now let \(h\) be any integral elliptic cusp form of weight \(12n\), with

\[
h=\sum_{i=0}^{n}b_iA^{n-i}\Delta^i,\qquad b_0=0,
\qquad
S_h=h\otimes f_{\mathrm a}+f_{\mathrm a}\otimes h+9h\otimes h.
\tag{10}
\]

The target coefficient of \(h/\Delta^n\) at \(j^0\) is \(b_n\). Modulo \(X\), a symmetric pair tensor vanishes unless at least one factor has index \(n\). Indeed, otherwise both factors contain a positive power of \(A\). Also, for \(i<n\),
\(A_1^{n-i}\Delta_1^i\Delta_2^n+\Delta_1^nA_2^{n-i}\Delta_2^i\)
reduces to \(Y^{n-i}Z^i\), by (4).

Using \(\overline a_n=0\) and the factor nine in the last term of (10), we obtain

\[
S_h\pmod{(3,X)}
=
\overline b_n\sum_{i<n}\overline a_iY^{n-i}Z^i
\in\mathbb F_3[Y,Z^3].
\tag{11}
\]

Equation (2) therefore proves the exact assertion

\[
\boxed{\text{For every such }h,\quad
\exists\,U_h\in M_{12n}(\mathrm{Sp}_4(\mathbb Z))_R:
\quad W(U_h)=S_h,\quad \Phi(U_h)=h.}
\tag{12}
\]

Here the Siegel-operator identity is forced by the Witt identity: take the constant term in the second elliptic variable. The companion theta has constant term one, while \(h\) has constant term zero. Consequently

\[
\mathcal F_h=\Theta_{L_{\mathrm a}}^{(2)}+9U_h,
\qquad
W(\mathcal F_h)=(f_{\mathrm a}+9h)\otimes(f_{\mathrm a}+9h),
\qquad
\Phi(\mathcal F_h)=f_{\mathrm a}+9h.
\tag{13}
\]

This \(3\)-integral genus-two model exists even for \(h=\Delta^n\), where the divided character difference has target coefficient one modulo three. Thus the complete Witt image, all its mixed coefficient restrictions, and the Siegel boundary together impose no condition on \(b_n\bmod3\) for the balanced companion.

The explicit lift also provides the ordinary derivative restrictions possessed by a genus-two modular form. Derivative values depending on additional actual inner-product counts have not been prescribed here; this argument does not rule out using such additional lattice data.

## Integral Fourier model

The arbitrary-\(h\) assertion in (12) is \(3\)-local. A related countermodel can be made integral at every prime while retaining a nonzero target coefficient modulo three.

Set \(h_*=\Delta^n\). The two tensors
\(S_1=h_*\otimes f_{\mathrm a}+f_{\mathrm a}\otimes h_*\)
and \(S_2=9h_*\otimes h_*\) separately satisfy (2). The first does so by (11); the second belongs to three times the target lattice. The lifts in (6) use only powers of two as denominators. Since the tensor coordinates of \(S_1,S_2\) are integers and every required division by three is of an already divisible integer coefficient, these tensors admit lifts \(U_1,U_2\) with Fourier coefficients in \(\mathbb Z[1/2]\).

Choose a positive power of two \(M\), additionally divisible by eight, clearing both denominators, and define \(P_M(j)=f_M/\Delta^n\), with \(f_M\) as below. Then

\[
\begin{gathered}
V=M U_1+M^2U_2\in M_{12n}(\mathrm{Sp}_4(\mathbb Z))_{\mathbb Z},\\
\mathcal F_M=\Theta_{L_{\mathrm a}}^{(2)}+9V,\qquad
f_M=f_{\mathrm a}+9M\Delta^n,\\
W(\mathcal F_M)=f_M\otimes f_M,\qquad
\Phi(\mathcal F_M)=f_M,\qquad
\frac{P_M(0)-P_{L_{\mathrm a}}(0)}9=M\not\equiv0\pmod3.
\end{gathered}
\tag{14}
\]

The boundary identities follow from \(\Phi(U_1)=\Delta^n\) and \(\Phi(U_2)=0\). Moreover, \(f_M/\Delta^n=Z_{L_{\mathrm a}}+9M\) increases only the nonnegative critical coefficient, by a multiple of 72, preserving the seed's divisor 24. Thus even full integral Siegel Fourier coefficients and both genus-two boundary identities do not, by themselves, supply the missing factor of three for these companion perturbations.

For the actual balanced pair, \(h=(\Theta_L-\Theta_{L_{\mathrm a}})/9\), so its target coefficient is the original \((P_L(0)-P_{L_{\mathrm a}}(0))/9\). Equation (14) is a modular obstruction model for the proposed method. It supplies neither an actual balanced lattice with that coefficient nor compatible higher-genus theta series, and makes no claim against the original VOA divisibility conjecture.

## Review

The author checked the complete generator normalization against the two primary sources, proved the tensor-coordinate identification, and derived the exact image rather than a truncated Fourier test. The author then read the entire saved fourteen-equation source. The existing independent algebra reviewer also read the entire source, including the definition of \(P_M\) and the integral Fourier model, and returned **PASS** without correction. The [supervising review](../msg/2026-10-07-square-genus-two-witt-review.md) independently rederived the image and read the complete saved proof, also returning **PASS**. The author then made the requested scope clarification \(8\mid M\) and read the complete source again. Local links, equation numbering, and whitespace passed verification.

The author separately read the complete fifteen-equation [higher-genus boundary note](order-nine-higher-genus-witt-boundary.md); its whole-file **PASS** is recorded in the [durable review](../msg/2026-10-07-beta-higher-genus-witt-review.md). No frozen Pauli file, established computation, status document, or result index was changed. No staging or commit was performed.
