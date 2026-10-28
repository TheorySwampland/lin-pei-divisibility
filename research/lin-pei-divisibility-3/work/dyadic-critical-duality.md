# An actual critical skew operator and its remaining kernel

There is a genuine alternating operation on the critical parity carrier: the zero mode of the magnetic twisted vacuum. Its skew sign follows from the original VOA adjunction, and its action on an explicit critical descendant is nonzero. It is nevertheless always degenerate, because it exchanges two spaces of unequal dimension. The ordinary Frobenius–Schur construction has the wrong sign for this carrier, while stress-coordinate operations vanish on a nonzero critical primary space. A further calculation exhibits at least 46 actual critical primaries killed by the magnetic operator and all its Virasoro-descendant zero modes at central charge \(72\).

These are restrictions on specific proposed mechanisms and an actual operator construction. They do not prove the remaining parity. No independent review or VOA-family divisibility survey was performed. The source units remain read-only.

## The critical carrier and its original form

Let \(V\) satisfy the target hypotheses with central charge \(24n\), where \(n\) is odd. Retain the actual order-four construction

\[
U=(V^{\otimes4})^{\langle g\rangle},\quad g=(1234),
\qquad B=\bigoplus_{x\in H}U_x,
\quad H=\{00,02,20,22\}.
\tag{1}
\]

Here \(B\) is the holomorphic \(\langle g^2\rangle\)-orbifold endpoint, of central charge \(96n\). The quantum involution \(\chi\) acts on label \((a,j)\) by \((-1)^{(a+j)/2}\). Thus the actual critical negative space is

\[
E=(B^-)_{4n}=E_{02}\oplus E_{20},
\qquad E_x=(U_x)_{4n}.
\tag{2}
\]

Its dimension \(L_n\) is the integer collected from the full odd-charge OPE source in [dyadic-jacobi-collection.md](dyadic-jacobi-collection.md). The [actual source theorem](dyadic-jacobi-source.md) proves

\[
L_n\text{ even}\Longleftrightarrow4\mid\dim V_n.
\tag{3}
\]

Use throughout the normalized symmetric invariant form \(B_B\), with its original restrictions to the two summands of (2). The summands are orthogonal and nondegenerate. No alternating form is chosen on an arbitrary vector space of the same dimension.

## The canonical duality sign is positive

The [dual-sign calculation](dyadic-frobenius-schur.md) treats the actual fixed algebra

\[
C=B^\chi=U_{00}\oplus U_{22}.
\]

Its four-module category is the double-semion quotient of the metric group \((\mathbb Z/4)^2\) by \(\langle(2,2)\rangle\). The two semion modules have second Frobenius–Schur indicator \(-1\), but the module \(B^-\) has indicator \(+1\). Its invariant form restricts symmetrically to (2).

Transporting through both semions does not change this sign. For finite semion coefficient spaces with their original alternating Gram matrices \(J,J'\), the induced pairing on maps is

\[
\langle X,Y\rangle=
\operatorname{Tr}(J^{-1}X^{\mathsf T}J'Y).
\tag{4}
\]

The two transpose signs cancel, making (4) symmetric. Both original inverse Gram matrices remain. The semion half-turn alone therefore cannot be declared an alternating form on \(E\). The companion note records the twist phases and their conformal normalization explicitly.

## A genuine magnetic skew map

Let \(b\in U_{22}\) be the magnetic \(g^2\)-twisted vacuum. It is the product of the two transposition-twisted vacua on the cycles \((13)\), \((24)\), and is a primary of weight

\[
h_b=3n.
\tag{5}
\]

For odd \(n\), this weight is odd. The actual VOA zero mode

\[
\boxed{J=o(b)|_E=b_{3n-1}|_E}
\tag{6}
\]

preserves the critical conformal grade and \(\chi\)-parity. It exchanges \(E_{02}\) and \(E_{20}\), because addition of the simple-current label \(22\) exchanges those labels.

For a primary of integral weight \(d\), invariant-form adjunction is

\[
(b_m)^\dagger=(-1)^d b_{2d-m-2}.
\]

Consequently

\[
\boxed{J^\dagger=-J.}
\tag{7}
\]

Thus \(B_B(x,Jy)\) is an actual alternating bilinear form on \(E\). This operation uses a magnetic VOA product, not only a coordinate change or a decorated categorical indicator.

It is nonzero. Put

\[
\omega_{13}=\omega^{(1)}+\omega^{(3)},\qquad
\omega_{24}=\omega^{(2)}+\omega^{(4)},\qquad
e_0=\omega_{13}-\omega_{24}.
\]

Each pair Virasoro algebra has central charge \(48n\), and \(b\) has highest weight \(3n/2\) for each. With \(T=L_{-1}\), define

\[
\rho=(L_{-1}^{(13)}-L_{-1}^{(24)})b.
\]

This is a nonzero diagonal primary of weight \(3n+1\). For example, applying the difference of the two \(L_1\) operators gives \(6n b\), proving nonvanishing. Skew symmetry gives \(b_0e_0=-\rho\) and \(b_re_0=0\) for \(r\ge1\). The commutator \([b_m,T]=m b_{m-1}\) then gives the complete critical identity

\[
\boxed{
J T^{4n-2}e_0
=-\frac{(4n-2)!}{(n-1)!}T^{n-1}\rho\ne0.
}
\tag{8}
\]

No descendant term was dropped: all but the term reaching mode zero vanish in this computation. The source vector in (8) is a descendant, rather than a primary of weight \(4n\).

## Unequal blocks force a radical

Write

\[
f=Z_V,\qquad D=\dim V_n,
\qquad A_4=\operatorname{CT}f^4,
\qquad A_2=\operatorname{CT}f^2.
\]

The actual electric and flux-two character projections give

\[
\boxed{
\dim E_{02}=\frac{A_4+A_2-2D}{4},\qquad
\dim E_{20}=\frac{A_2+D}{2}.}
\tag{9}
\]

For the first expression, the four tensor-cycle traces are \(f^4,f(4\tau),f(2\tau)^2,f(4\tau)\), with the electric signs \(+,-,+,-\). For the second, the flux-two traces have constant coefficients \(A_2,A_2,D,D\), all with positive sign. These are the same marked sector conventions as in (1).

There is a universal strict inequality, without a character estimate or example scan. Since the critical grade of \(V^{\otimes2}\) contains \(V_n\otimes V_n\) and the two distinct vacuum–\(V_{2n}\) summands,

\[
A_2\ge D^2+2.
\tag{10}
\]

The grade \(V_{2n}\) is nonzero: the positive-central-charge vacuum Virasoro subalgebra contains nonzero even-weight descendants. Also \((V^{\otimes4})_{4n}\) contains \((V^{\otimes2})_{2n}^{\otimes2}\), so

\[
A_4\ge A_2^2.
\tag{11}
\]

It follows that

\[
\begin{aligned}
4(\dim E_{02}-\dim E_{20})
&=A_4-A_2-4D\\
&\ge(D^2+2)^2-(D^2+2)-4D\\
&=D^4+3D^2-4D+2>0.
\end{aligned}
\tag{12}
\]

The last expression is two for \(D=0,1\), and positive for every integer \(D\ge2\). Thus the electric block is always strictly larger.

The matrix of (6) has the form

\[
J=\begin{pmatrix}0&-T_0^\dagger\\T_0&0\end{pmatrix}
\]

for an actual mode map \(T_0:E_{02}\to E_{20}\). Therefore

\[
\boxed{\dim\ker J\ge\dim E_{02}-\dim E_{20}>0.}
\tag{13}
\]

This proves that the genuine alternating form from (7) is always degenerate. Every linear combination of zero modes of odd-weight primary states in \(U_{22}\) has the same off-diagonal form and the same obstruction. Such a combination cannot prove (3) by nondegeneracy. Products or commutators of distinct magnetic maps may have diagonal components and are not excluded by this argument.

## A primary obstruction to coordinate operations

There is also an obstruction internal to the critical grade. If \(q\) is a diagonal Virasoro primary of weight \(N\), every degree-zero element of the Virasoro enveloping algebra acts on \(q\) by a scalar depending only on \(c_B,N\). In a PBW expression, a nonconstant term of weight zero has a positive mode on the right and kills \(q\); only a polynomial in \(L_0\) and the central charge remains. The same statement holds for a well-defined completed coordinate return obtained as a limit of these operations.

On a nondegenerate primary multiplicity space this action is selfadjoint for the original bilinear form. If it is also skew-adjoint, it is zero. In particular, scalar multiplication by \(i\) does not fix the sign: adjunction for this complex bilinear form is linear, not conjugate-linear.

The relevant critical primary space is not hypothetical. The actual conformal vectors \(\omega_{13},\omega_{24}\) generate

\[
\operatorname{Vir}_{48n}\otimes\operatorname{Vir}_{48n}
\subset A^{\langle g^2\rangle}\subset B.
\tag{14}
\]

The element \(g\) exchanges the two factors, so the antisymmetric tensor subspace belongs to \(U_{02}\). Let

\[
F(q)=\prod_{m\ge2}(1-q^m)^{-1},\qquad
\phi(q)=\prod_{m\ge1}(1-q^m).
\]

Since the positive-central-charge vacuum Virasoro module has no null relation beyond the vacuum translation relation, its unshifted character is \(F\). Positive-weight diagonal Virasoro modules at central charge \(96n>1\) have character \(q^d/\phi\). The primary multiplicity series in the antisymmetric part of (14) is therefore

\[
\frac{\phi(q)}2\bigl(F(q)^2-F(q^2)\bigr)
=\frac12\left(
\frac{(1-q)^2}{\phi(q)}
-(1-q^2)\prod_{m\ge1}(1-q^{2m-1})
\right).
\tag{15}
\]

These are genuine submodules with nondegenerate forms: their Virasoro factors have the usual positive forms at \(c>1\). No unitarity of \(V\) is assumed. The Kac-determinant fact used here is also derived in [the supplied positive-primary calculation](../../lin-pei-divisibility/work/modular-route.md#all-order-formal-obstruction).

For every \(N=4n\ge8\), the coefficient of (15) is positive. Here is an all-weight combinatorial proof. Let \(a_N\) be the coefficient of its first term before division by two. For \(N\ge4\), \(a_N\) counts partitions of \(N\) with parts at least two and with the largest part repeated. This follows by subtracting partitions of \(N-1\) with parts at least two: increasing the largest part is a bijection onto partitions of \(N\) with a unique largest part.

For even \(N\), let \(b_N\) be the coefficient of the second term in (15). It counts partitions into distinct odd parts whose two largest parts differ by two. Indeed the signs in the odd product are positive in even degree, and increasing its largest odd part by two identifies the subtracted partitions with those having top gap at least four.

Inject this latter set into the set counted by \(a_N\). Replace its largest two odd parts \(a+2,a\) by \(a+1,a+1\). If a remaining part one is present, there is another remaining odd part; choose the largest such part \(r\), and replace \(r,1\) by two copies of \((r+1)/2\). The result has parts at least two and largest part even, repeated exactly twice. It is recoverable: below its largest pair there is either no repeated part, or one repeated part, possibly with multiplicity three, identifying the replaced \(r,1\). Thus the map is injective. For \(N=4n\ge8\), the two partitions

\[
(2^{\,2n}),\qquad (3,3,2^{\,2n-3})
\]

are outside its image. Hence \(a_N-b_N\ge2\), and the coefficient of (15) is at least one.

For every odd \(n\ge3\), therefore, \(E\) contains a nonzero nondegenerate primary subspace in weight \(4n\) on which every coordinate-only skew return vanishes. Coordinate duality cannot be a nondegenerate alternating operation on the full critical carrier.

## A full OPE test on critical primaries

The magnetic map (6) uses more than coordinate operations. A finite calculation still shows that its primary kernel is substantial, and that Virasoro descendant corrections to the same magnetic field cannot repair it.

Take \(n=3\), only to test this proposed universal operation. Every target at this charge contains the actual stress subalgebra \(\operatorname{Vir}_{72}^{\otimes4}\). Its electric \(-1\) character is

\[
E_{\mathrm{st}}(q)=
\frac{F(q)^4+F(q^2)^2-2F(q^4)}4.
\tag{16}
\]

The number of its diagonal-Virasoro primaries in the critical grade twelve is

\[
\begin{aligned}
[q^{12}]\phi(q)E_{\mathrm{st}}(q)
&=345-194-122+19+5\\
&=53.
\end{aligned}
\tag{17}
\]

The numbers displayed are the coefficients of (16) in degrees \(12,11,10,7,5\), respectively. They follow by multiplying the finite partition products through degree twelve; a direct standard-library integer calculation gave the same values.

Acting with \(J\) on this stress subspace stays inside the \(g^2\)-twisted stress module generated by \(b\). This follows directly from the permutation-twisted action and skew creation: applying only the four stress algebras to their twisted vacuum produces only the two seed vacuum Virasoro modules. At critical degree twelve, the relevant seed total degree is six. Its selected \(g=+1\) space has dimension

\[
\frac{[q^6]F(q)^2+[q^3]F(q)}2
=\frac{13+1}{2}=7.
\tag{18}
\]

The plus sign is the canonical electric projection at this critical grade: the trace of \(g\) on total seed degree six is \((-1)^{3-3}[q^3]F=1\), using the retained flux-two insertion convention. Consequently at least \(53-7=46\) of the actual primaries in (17) lie in \(\ker J\). This tests a stress subspace present in every target of the stated charge; it is not a survey of particular VOA families or a divisibility check for them.

There is an exact descendant-closure statement for this kernel. Let \(q\) be any diagonal primary with \(Jq=0\). Primary covariance of \(b\) gives, for \(r>0\),

\[
L_rJq=r(h_b-1)b_{h_b-1+r}q.
\tag{19}
\]

Thus every mode \(b_mq\) with \(m\ge h_b-1\) vanishes. This property is inherited by every Virasoro descendant of \(b\): if it holds for a state \(a\) of weight \(d\), apply the iterate formula to \(L_{-s}a=\omega_{1-s}a\). For a mode index \(m\ge d+s-1\), the first sum contains only \(a_{m+i}q\) above its vanishing threshold. In the second sum, positive Virasoro modes kill \(q\); the \(L_0\) term is scalar, and commuting the \(L_{-1}\) term leaves only \(a_{m-s}q\) and \(a_{m-s+1}q\), again above threshold. This proves the induction.

In particular,

\[
\boxed{
Jq=0, q\text{ primary}
\quad\Longrightarrow\quad
o(a)q=0\quad
\text{for every Virasoro descendant }a\text{ of }b.}
\tag{20}
\]

The primary kernel in (17) therefore survives all zero modes of the Virasoro-descendant family of this same magnetic field, including their finite linear combinations and compositions. Fully returned words involving nonzero-energy modes, or independent magnetic primary fields, are not covered by (20).

## Retained normalization and remaining possibility

The collision source from the previous batch remains

\[
\eta=\frac{5\omega_B-2\Omega_{\mathrm{adj}}-\Omega_{\mathrm{opp}}}{64},
\qquad
\mathcal M_n=4\operatorname{Tr}_{B_{4n}}o(\eta)-30nS_H.
\tag{21}
\]

The current coevaluations and the fixed opposite-twist normalization in this formula have not been changed. Neither a new choice of form on \(E\) nor a scalar rescaling of its pairing was used to obtain (7). The exact marked comparison under the genus-two premise remains the one in [dyadic-jacobi-source.md](dyadic-jacobi-source.md#comparison-with-the-marked-quadratic-value).

The new positive result is the actual nonzero skew operator (6)–(8). Equations (12)–(13) prove its unavoidable radical; equations (15) and (17)–(20) specify why coordinate-only corrections and descendants of the same magnetic field do not supply a general repair. The canonical semion dualities also return a symmetric form on the target module.

A successful critical-degree operation must use additional actual OPE maps and must prove nondegeneracy on the surviving primary kernel. The present result does not exclude such an operation, but it does not construct one. The universal dyadic assertion, and hence the full Lin–Pei proposition, remains unresolved.
