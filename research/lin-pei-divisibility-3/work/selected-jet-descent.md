# Integral triangle jets and the residual orientation obstruction

The selected genus-three normalization cannot be justified by replacing ordinary derivatives with divided derivatives, or by imposing integrality of the period jet through degree three. Both shortcuts fail for an explicit compatible complex modular form whose diagonal, quadratic, and cubic jets are integral. The missing factor is the original \(n/2\), and its odd-\(n\) parity is visible as a primitive cubic invariant of the decomposable-locus stabilizer.

This is a new obstruction to a proposed descent mechanism, not a proof or counterexample for the VOA proposition. The argument uses no unitarity assumption and has not received an independent proof review.

## A primitive integral differential operator

Use the notation of [the triangle-moment theorem](genus-three-arithmetic.md): \(k=12n\), \(F_0=F|_{\mathrm{diag}}\), \(Q_{ij}=[w_{ij}^2]F\), \(C=[w_{12}w_{13}w_{23}]F\), and \(D_i=q_i\partial_{q_i}\). Substitution in its modular remainder gives

\[
G=C-\frac2k\sum_{\{i,j,\ell\}=\{1,2,3\}}D_iQ_{j\ell}
+\frac4{k^2}D_1D_2D_3F_0,
\]

where the sum has the three choices of spectator \(i\). Hence

\[
\boxed{
\mathscr P_k(F)=
\frac{k^2}{4}C-\frac k2
(D_1Q_{23}+D_2Q_{13}+D_3Q_{12})
+D_1D_2D_3F_0
}
\tag{1}
\]

is modular of weight \(k+2\) in each elliptic variable. Since \(k\) is even, (1) has integral coefficients as an operator on integral period jets. Its three coefficient types have greatest common divisor one because the last coefficient is one. In the present weight they are \(36n^2,-6n,1\).

Thus the covariant differential equation admits an integral normalization without dividing by \(k\). This fact does not make the selected functional

\[
\mathcal I_n(F)=
\operatorname{CT}\frac{nC}{2(\Delta_1\Delta_2\Delta_3)^n}
\tag{2}
\]

integral. The following countermodel distinguishes these two assertions.

## The cubic generator is primitive

Let \(R\) be a torsion-free ring, and let the four effective sign changes of three basis vectors act on \(x=w_{12},y=w_{13},z=w_{23}\). A monomial \(x^ay^bz^c\) is invariant precisely when \(a,b,c\) have the same parity. Therefore

\[
\boxed{
R[x,y,z]^{(\mathbb Z/2)^2}
=R[X,Y,Z,T]/(T^2-XYZ),
\quad
X=x^2,\ Y=y^2,\ Z=z^2,\ T=xyz.
}
\tag{3}
\]

Indeed, an invariant monomial has either all exponents even, or is \(xyz\) times a monomial with all exponents even. These two types have disjoint monomial support, proving both the generation and the sole relation.

In particular, the invariant third jet has the free \(R\)-basis

\[
1,\quad x^2,\quad y^2,\quad z^2,\quad xyz.
\tag{4}
\]

The coefficient of \(xyz\) may be any element of \(R\). Sign descent alone does not place it in \(2R\). The same obstruction survives divided powers: the triangle monomial has multidegree \((1,1,1)\), so it is already \(\gamma_1(x)\gamma_1(y)\gamma_1(z)\). No factorial is available to cancel the factor \(1/2\) in (2).

The fourfold divisibility of \(C\) proved in the earlier note used integral **Fourier coefficients**, together with their sign orbits. It does not follow from integral invariant Taylor coefficients. Confusing these two integral structures would erase the obstruction.

## A compatible integral third jet with a half-integral selected moment

Let \(A=E_4^3\), \(B=\Delta\). Write \(U_g=(E_4^{(g)})^3\). Use the integral genus-two generators \(Y_2,X_2\) satisfying

\[
W(U_2)=A\otimes A,\quad
W(Y_2)=A\otimes B+B\otimes A,\quad
W(X_2)=12B\otimes B.
\]

Nagaoka–Takemori, [arXiv:1504.06715v1, Proposition 1 and Remark 1](https://arxiv.org/html/1504.06715v1#S4), supplies integral genus-three forms \(Y_3,X_3,M_3\), with
\(\Phi(Y_3)=Y_2\), \(\Phi(X_3)=X_2\), and \(\Phi(M_3)=0\). Here \(M_3\) is their normalized Miyawaki form. Changing their parameter from \(h\) to \(t=24(h-30)\) gives the polynomial family

\[
\begin{aligned}
f_t&=A+tB,\\
F_{2,t}&=U_2+tY_2+\frac{t^2}{12}X_2,\\
F_{3,t}&=U_3+tY_3+\frac{t^2}{12}X_3+
\left(\frac{t^3}{288}+7t^2+4811t\right)M_3.
\end{aligned}
\tag{5}
\]

The quadratic coefficient used here is the one in the source's proof and factored equation (9), \(48(h-30)^2\); the displayed theorem contains a typographical \(-2800h\) in place of \(-2880h\).

These forms satisfy

\[
\Phi(F_{3,t})=F_{2,t},
\qquad
W_{1,2}(F_{3,t})=f_t\otimes F_{2,t},
\qquad
W_{1,1,1}(F_{3,t})=f_t^{\otimes3}
\tag{6}
\]

for every complex \(t\). For the separating identity, both sides are polynomials of degree at most three in \(t\); their equality at the source's four distinct lattice-theta parameters proves the polynomial identity. This uses the published identity to test the descent mechanism, rather than checking a new VOA family.

Set \(t=6\). Then

\[
F_{2,6}=U_2+6Y_2+3X_2,\qquad
F_{3,6}=U_3+6Y_3+3X_3+\frac{116475}{4}M_3.
\tag{7}
\]

The entire period Taylor jet of \(F_{3,6}\) through degree three has integral \(q_1,q_2,q_3\)-coefficients:

* Its degree-zero part is \(f_6^{\otimes3}\).
* By (6), \(Q_{ij}=f_6(\tau_\ell)[w_{ij}^2]F_{2,6}\). The latter coefficient is integral: the Fourier terms indexed by \(r\) and \(-r\) cancel the Taylor denominator two.
* Each integral genus-three form has triangle coefficient divisible by four, by the sign-orbit argument. Thus the denominator four in the last summand of (7) cancels in \(C\).
* There are no other terms of total degree at most three, by (3).

Consequently its Hasse jet, divided-power jet, and the primitive modular operator (1) are integral as well. Nevertheless, the formal character is \(Z=j+6\), so

\[
\mathcal B=\operatorname{CT}(E_2Z)=726,\qquad
\operatorname{CT}\frac C{\Delta_1\Delta_2\Delta_3}=5314683,
\qquad
\boxed{\mathcal I_1(F_{3,6})=\frac{5314683}{2}.}
\tag{8}
\]

The triangle coefficient itself is integral, but its required half is not. This rules out an inference from integral period jets through degree three, full complex separating compatibility, and integral covariant differential equations to the selected arithmetic. No VOA realizing \(j+6\) is asserted.

## Relation to determinant torsion

The complementary [determinant calculation](determinant-torsion-descent.md) identifies the critical coordinate bundle's determinant with \(\lambda^{-nD}\), \(D=\dim V_n\). On the branch where the square congruence \(12\mid nD^2\) already holds, failure of Lin–Pei is precisely

\[
n\ \text{odd},\qquad D\equiv2\pmod4.
\]

The ternary condition in the square congruence then gives \(nD\equiv6\pmod{12}\). Thus the remaining determinant class is \(\lambda^6\). On the same branch, the selected moment has fractional part \(1/2\): write \(\mathcal B=2u\), \(u\) odd, and use either \(3\mid n\) or \(3\mid u\) to cancel its ternary denominator. This matches the unique residual order-two determinant obstruction. It does not construct a trivialization of that class.

## Scope of positive-characteristic descent

Griffin's [Conformal blocks for modular vertex algebras, arXiv:2609.38376v1](https://arxiv.org/html/2609.38376v1), §§5.3, 6.4 and 9.2, provides coordinate-equivariant and divided-differential constructions over algebraically closed fields of arbitrary characteristic. Smoothing uses strong identities in mode transition algebras. The paper explicitly distinguishes the required full coordinate action from a characteristic-zero Virasoro action. It supplies neither an integral model of every complex VOA nor integral descent of the selected normalized vacuum section.

The countermodel (7) shows that even supplying an integral third jet would leave a real additional condition. A successful geometric proof must use the VOA-specific structure to produce the residual orientation or an equivalent parity statement for the selected triangle coefficient. It cannot obtain that statement solely from the local sign action, Hasse differentiation, or the primitive modular differential equation.
