# Genus-three arithmetic

Status: a sharp, conditional charge-24 arithmetic theorem. The unique genus-three form with character boundary \(J+d\) has integral Siegel Fourier coefficients exactly when \(12\mid d\). In particular, the integral genus-two countertest \(J+6\) from [genus-two arithmetic](genus-two-arithmetic.md) has no integral genus-three lift. No universal genus-three Fourier-integrality theorem for VOAs, or conclusion at every odd \(n\), is assumed. Independent whole-note review passed.

## Exact family

Write
\[
f_d=e_4^3+(d-744)\Delta,\qquad d\in\mathbb Z,
\]
so that \(f_d/\Delta=J+d\). Let \(W_3\) denote restriction to the full diagonal \(\operatorname{diag}(\tau_1,\tau_2,\tau_3)\).

There is a unique form
\[
G_d\in M_{12}(\operatorname{Sp}_6(\mathbb Z))_{\mathbb Q},
\qquad W_3(G_d)=f_d^{\otimes3}.
\tag{1}
\]
It satisfies
\[
\boxed{
G_d\text{ has integral Siegel Fourier coefficients}
\quad\Longleftrightarrow\quad 12\mid d.
}
\tag{2}
\]
Consequently an integral genus-three form with the character boundary of an actual charge-24 VOA implies its full Lin–Pei divisor. This is an implication from an additional integrality premise, not a replacement for the established charge-24 classification argument.

## Uniqueness from theta series

The complex space \(M_{12}(\operatorname{Sp}_6(\mathbb Z))\) has dimension four. One way to see the upper bound is that the Siegel operator has kernel
\[
S_{12}(\operatorname{Sp}_6(\mathbb Z))=\mathbb C H_{12},
\]
where \(H_{12}\) is Miyawaki's cusp form, while the genus-two target has dimension three. The cusp-space statement is used in [Nagaoka–Takemori, Section 4.2, proof of Theorem 6](https://arxiv.org/html/1504.06715#S4.SS2). Alternatively, the low-weight generators in [Lercier–Ritzenthaler, Theorem 3.1](https://arxiv.org/html/1907.07431#S3) give the same upper bound.

Take the four Niemeier lattices whose root systems are
\[
\varnothing,\quad A_1^{24},\quad A_2^{12},\quad A_3^8,
\]
with Coxeter parameters \(h=0,2,3,4\), respectively; the first is the Leech lattice. Their elliptic theta series are
\[
\theta_h^{(1)}=e_4^3+24(h-30)\Delta,
\tag{3}
\]
as in [Nagaoka–Takemori, equation (4)](https://arxiv.org/html/1504.06715#S3.SS2). Their degree-three theta series satisfy
\[
W_3(\theta_h^{(3)})=(\theta_h^{(1)})^{\otimes3}.
\]
These four tensors are linearly independent: expansion in the symmetric tensor basis of \(\mathbb C e_4^3+\mathbb C\Delta\) gives a Vandermonde matrix at four distinct values of \(24(h-30)\). They therefore form a basis of the four-dimensional genus-three space, and \(W_3\) is injective in weight 12.

Lagrange interpolation in
\[
h=\frac d{24}-1
\tag{4}
\]
now constructs (1). Every Fourier coefficient of \(G_d\) is a polynomial of degree at most three in \(h\), with rational coefficients. This is also the uniqueness and cubic dependence in [Gaberdiel–Volpato, Section 4.2.2, equation (4.42)](https://arxiv.org/html/0903.4107#S4.SS2.SSS2).

## A coefficient detecting twelve

Use the Fourier convention
\[
G(Z)=\sum_{T\ge0}a(G;T)e^{2\pi i\operatorname{tr}(TZ)}
\]
for half-integral symmetric \(T\). Put
\[
T_{A_3}=\frac12
\begin{pmatrix}
2&-1&0\\
-1&2&-1\\
0&-1&2
\end{pmatrix}.
\]
For a lattice theta series, \(a(\theta_L^{(3)};T_{A_3})\) counts ordered triples of roots with this Gram matrix.

This count is zero for the Leech lattice and for root systems \(A_1^{24}\) and \(A_2^{12}\). The connected Gram matrix forces all three roots into one irreducible component, and their Gram matrix has rank three. In one \(A_3\) component there are 48 triples: choose the middle root in 12 ways, its first neighbor in four ways, and the remaining root is then uniquely determined. Equivalently, its 24 Weyl chambers have two possible endpoint labelings. The eight components of \(A_3^8\) give 384 triples.

The degree-three interpolation is therefore
\[
\begin{aligned}
a(G_d;T_{A_3})
&=48h(h-2)(h-3)\\
&=\frac{(d-24)(d-72)(d-96)}{288}.
\end{aligned}
\tag{5}
\]
Its integrality alone is equivalent to \(12\mid d\). Indeed, \(288=2^5\cdot3^2\). If \(d\) is odd, the numerator is odd. If \(d\equiv2\pmod4\), each factor has exactly one factor of two, giving only three in total. Thus integrality forces \(4\mid d\). If \(3\nmid d\), none of the factors is divisible by three, so it also forces \(3\mid d\). Conversely, at \(d=12t\), (5) is
\[
6(t-2)(t-6)(t-8)\in\mathbb Z.
\]
This proves the necessary direction of (2), without a genus-two assumption.

At the formal character \(J+6\),
\[
\boxed{a(G_6;T_{A_3})=-\frac{1485}{4}.}
\tag{6}
\]
Thus the full genus-two Fourier-integral family does not extend integrally to genus three at \(d=6\). Equation (6) is a Fourier coefficient of the unique complex modular form, not an assertion about the existence of a VOA.

## Integral expression

Use the forms
\[
E=(E_4^{(3)})^3,\qquad Y=Y_{12}^{(3)},\qquad
X=X_{12}^{(3)},\qquad H=H_{12}.
\]
Here \(H\) is denoted \(F_{12}\) in [Nagaoka–Takemori, Section 4.1, Proposition 1](https://arxiv.org/html/1504.06715#S4.SS1), which proves the integrality of \(X,Y,H\). The form \(E\) is the theta series of \(E_8^{\oplus3}\), so it is integral as well.

The all-prime weight-12 box-1 criterion used in that finite-coefficient integrality argument is also proved independently in [the genus-three coefficient bound](genus-three-coefficient-bound.md#weight-12-corollary), avoiding reliance on the box-order norm amplification audited there.

Their Theorem 1 gives the following polynomial for Niemeier lattices; interpolation at four distinct \(h\) identifies it with (1) for every \(d\):
\[
\begin{aligned}
G_d={}&E+(d-744)Y\\
&+\left(\frac{d^2}{12}-124d+46128\right)X\\
&+\left(\frac{d^3}{288}-\frac{3d^2}{4}
+161d-1134600\right)H.
\end{aligned}
\tag{7}
\]
The source has an inconsistent \(-2800h\) in its later equation (8). We use the coefficient \(-2880h\) from its introductory Theorem 1, its diagonal-restriction computation, and the factorization \(48(h-30)^2\) in equation (9). These agree with the genus-two boundary.

For \(d=12t\), the three coefficients after \(E\) are
\[
12t-744,\qquad
12t^2-1488t+46128,\qquad
6t^3-108t^2+1932t-1134600.
\]
They are integers. Formula (7) therefore proves integrality of the entire Fourier series and completes the sufficient direction of (2).

The usual lower-genus boundaries are retained. The Siegel operator sends \(G_d\) to the unique genus-two family, since this holds for four theta series and both sides are polynomials of degree at most three in \(d\). The same interpolation gives the separating restriction
\[
G_d\big|_{\mathbb H_2\times\mathbb H_1}
=F_d^{(2)}\otimes f_d.
\]
Thus the sufficient direction supplies the two boundary conditions as well as the full diagonal restriction.

## Weight-12 arithmetic image

There is a precise integral image behind (2). The four integral forms \(E,Y,X,H\) are a \(\mathbb Z\)-basis of \(M_{12}(\operatorname{Sp}_6(\mathbb Z))_{\mathbb Z}\).

To verify saturation, recover their coefficients successively from four Fourier coefficients: the constant term; the rank-one index \(\operatorname{diag}(1,0,0)\); the rank-two index \(A_2/2\oplus0\); and \(T_{A_3}\). The resulting coefficient matrix is triangular with diagonal entries 1. For the middle two steps use \(\Phi(Y)=Y_{12}^{(2)}\), \(\Phi(X)=X_{12}^{(2)}\), and \(\Phi(H)=0\), with the primitive genus-two coefficients. For the last step, Nagaoka–Takemori's Section 4.1 table has \(a(H;[1,1,1;1,1,1])=1\). That index is integrally equivalent to \(T_{A_3}\).

Apply \(W_3\), then set \(e_4=0\) in each elliptic factor over \(\mathbb Q\), and put \(z=\Delta\otimes\Delta\otimes\Delta\). With \(s=d-744\), (7) becomes
\[
G_d=E+sY+\frac{s^2}{12}X+
\left(\frac{s^3}{288}+7s^2+4811s\right)H.
\]
Comparison with \(W_3(G_d)\mapsto s^3z\) gives
\[
E\mapsto0,\qquad
Y\mapsto-1385568z,\qquad
X\mapsto-24192z,\qquad
H\mapsto288z.
\]
Hence this specialized Witt image of the integral weight-12 space is exactly
\[
\boxed{288\mathbb Z\,z.}
\tag{8}
\]
In particular, \(288\mid(d-744)^3\), which is equivalent to \(12\mid d\). The power \(2^5\) in 288 is the additional two-adic information absent from the genus-two image \(12\mathbb Z\,(\Delta\otimes\Delta)\).

## Scope

For the fixed VOA problem, complex genus-three modularity and the relevant boundary factorization are the geometric inputs discussed in the [geometry route](geometry-route.md). Fourier integrality is additional arithmetic data and is false as a universal premise: the [actual nonintegral genus-two boundary](genus-two-nonintegrality.md) obstructs an integral genus-three lift already for a charge-216 VOA. In charge 24, the already established theorem \(12\mid\dim V_1\), together with (7), does verify Fourier integrality for the actual normalized genus-three form; this is not a new classification proof.

The weight-12 image (8) does not determine the corresponding image in weight \(12n\). Products of the displayed forms give some elements there, but do not prove generation or saturation of the full integral ring in higher weight. No claim that genus-three integrality settles every odd \(n\) is made here.

## Review

Independent whole-note review passed the source normalizations, Vandermonde injectivity, ordered-root count, rational continuation, both boundary restrictions, integral expression, saturated \(\mathbb Z\)-basis, and exact image (8). Exact root enumeration gives 48 ordered triples in \(A_3\) and 384 in \(A_3^8\). The sufficiency uses integral forms and an exact polynomial identity, not finite Fourier extrapolation. The actual-VOA and higher-weight scope was checked separately.
