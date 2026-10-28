# Duality sign and an actual magnetic skew operator

The two semion modules of the fixed-point algebra have Frobenius–Schur sign \(-1\), but the module carrying the desired critical parity has sign \(+1\). Its inherited invariant form is symmetric. Transport through the two semion dualities therefore does not automatically give an alternating form on the critical parity carrier.

There is nevertheless a genuine skew operation from the full VOA product. The magnetic order-two twisted vacuum is an odd-weight primary in the fixed algebra. Its zero mode is skew-adjoint on the critical negative space and is nonzero on an explicitly given Virasoro descendant. This does not prove nontriviality on the critical Virasoro-primary subspace, or nondegeneracy on the whole critical space. The results below are author derivations awaiting independent review.

## The four modules and their signs

Assume \(n\) is odd, and keep the actual construction of [the dyadic source](dyadic-jacobi-source.md). Thus

\[
U=(V^{\otimes4})^{\langle g\rangle},\quad g=(1234),\qquad
B=\bigoplus_{x\in H}U_x,
\quad H=\{(0,0),(0,2),(2,0),(2,2)\},
\]

\[
\chi|_{U_{(a,j)}}=(-1)^{(a+j)/2},\qquad
C=B^\chi=U_{(0,0)}\oplus U_{(2,2)}.
\tag{1}
\]

Write \(e=B^-\) for the irreducible \(C\)-module, and distinguish it from the finite critical space

\[
E=e_{4n}=(B^-)_{4n}.
\tag{2}
\]

The isotropic subgroup used to form \(C\) is \(I=\langle(2,2)\rangle\). Starting with \(q(a,j)=aj/4\), its discriminant quotient is

\[
I^\perp/I,
\qquad I^\perp=\{(a,j):a+j\text{ even}\}.
\tag{3}
\]

Put \(A=(1,-n)\). Since \(2A=(2,2)\) for odd \(n\), the four quotient classes can be represented by \(0\), \(e=(0,2)\), \(s=A\), and \(s'=A+e\). The corresponding actual modules are

\[
\begin{aligned}
e&=U_{(0,2)}\oplus U_{(2,0)},\\
s&=U_A\oplus U_{A+(2,2)},\\
s'&=U_{A+(0,2)}\oplus U_{A+(2,0)}.
\end{aligned}
\tag{4}
\]

Their fusion rules are the group \((\mathbb Z/2)^2\), with \(s\boxtimes s'=e\), and their twists are

\[
\theta_e=1,\qquad
\theta_s=i^{-n},\qquad
\theta_{s'}=-i^{-n}.
\tag{5}
\]

This is the double-semion metric category. Every simple quantum dimension is one. The cyclic-orbifold extension and quotient statements are those of [van Ekeren–Möller–Scheithauer, Theorems 4.1, 4.2 and 5.13](https://www2.mathematik.tu-darmstadt.de/~scheithauer/papers/orbifolds.pdf), applied to the explicit positive twisted conformal weights in this construction.

For a self-dual simple current of quantum dimension one, the second Frobenius–Schur indicator is the square of its twist. This is [Bantay, arXiv:hep-th/9610192v2, equation (6)](https://arxiv.org/pdf/hep-th/9610192), and follows in a modular category from [Ng–Schauenburg, arXiv:math/0601012v3, Theorem 7.5](https://arxiv.org/pdf/math/0601012). Hence

\[
\boxed{\nu_2(e)=+1,\qquad \nu_2(s)=\nu_2(s')=-1.}
\tag{6}
\]

## The sign in the original conformal normalization

The sign can also be seen without treating a decorated operation as an indicator. The abelian intertwining algebra convention in van Ekeren–Möller–Scheithauer, §4, is

\[
Y(a,z)b=\Omega(\beta,\alpha)^{-1}
e^{zL_{-1}}Y(b,e^{-\pi i}z)a,
\qquad q_\Omega=-q_\Delta.
\tag{7}
\]

For a self-dual module \(x\), \(\Omega(x,x)=\theta_x^{-1}\). Take two vectors in its lowest conformal-weight space, of weight \(h_x\), and compare the leading vacuum coefficient in (7). Rotation contributes \(e^{2\pi ih_x}=\theta_x\), while the displayed commutativity coefficient contributes another \(\theta_x\). Thus the vacuum pairing changes by \(\theta_x^2\) under transposition. The leading evaluation pairing on the lowest space is a nonzero scalar multiple of the contragredient invariant pairing. Since the module is irreducible, transposition acts on the entire invariant pairing by the same scalar. This recovers (6) with both the geometric half-turn and the intertwiner coefficient retained.

In particular the minus sign for a semion is the product of two quarter-turn phases. Taking one of those phases alone and inserting it into a form on \(e\) changes the operation. For \(e\), both phases are one.

The normalized invariant form \(B_B\) of the actual holomorphic VOA \(B\) restricts nondegenerately to \(e\), because its \(\chi\)-eigenspaces are orthogonal. Its restriction to every conformal grade, including \(E\), is nondegenerate and symmetric. Over \(U\), the two summands of \(e\) are distinct self-dual modules, so this form is block diagonal:

\[
B_B|_E=G_{(0,2)}\oplus G_{(2,0)},
\qquad G_{(0,2)}^{\mathsf T}=G_{(0,2)},
\quad G_{(2,0)}^{\mathsf T}=G_{(2,0)}.
\tag{8}
\]

By contrast each semion consists of two mutually contragredient \(U\)-summands. In dual bases its invariant form has the shape

\[
\begin{pmatrix}0&G\\-G^{\mathsf T}&0\end{pmatrix}.
\tag{9}
\]

The order-four twisted energy formula makes the resulting evenness completely explicit:

\[
\dim s_{15n/4+k}=2\dim V_{4k},\qquad
\dim s'_{15n/4+1/2+k}=2\dim V_{4k+2},\qquad k\ge0.
\tag{10}
\]

Thus the alternating semion forms pair two copies of the indicated even seed grades. They do not pair the critical negative space (2).

## What transport through both semions does

The product \(s\boxtimes s'=e\) has sign \((-1)(-1)=+1\), in agreement with (6). This is visible in actual finite coefficient spaces. If \(S\) and \(S'\) are finite conformal grades of the two semion modules with their original alternating Gram matrices \(J,J'\), the induced pairing on maps is

\[
\langle X,Y\rangle
=\operatorname{Tr}\bigl(J^{-1}X^{\mathsf T}J'Y\bigr).
\tag{11}
\]

Transposing and using \(J^{\mathsf T}=-J\), \((J')^{\mathsf T}=-J'\) proves

\[
\langle X,Y\rangle=\langle Y,X\rangle.
\tag{12}
\]

The two minus signs cancel. Formula (11) retains both original inverse Gram matrices; it neither supposes an integral perfect form nor turns an OPE coefficient map into a finite-order symmetry. An invariant form on \(e\) reconstructed through these two dualities is therefore symmetric. Also \(s\) and \(s'\) have different conformal-weight residues, so there is no grading-preserving \(C\)-module isomorphism between them that would identify the construction with a pullback of just one alternating form.

These statements concern the canonical contragredient and fusion dualities. They do not exclude a new operation defined only on the finite critical space. Such an operation needs its own OPE construction and a proof of nondegeneracy.

## A magnetic odd primary gives a genuine skew map

Let \(t\in U_{(2,2)}\subset C\) be the magnetic \(g^2\)-twisted vacuum. The \(g^2\)-twisted module is the product of the two transposition-twisted vacuum modules associated with the cycles \((13)\) and \((24)\). Thus

\[
\operatorname{wt}(t)=3n,
\qquad L_k t=0\quad(k>0).
\tag{13}
\]

For odd \(n\), the canonical \(g\)-eigenvalue of this vacuum is \(-1\), placing it in precisely \(U_{(2,2)}\); this is the ground-sector calculation in [the propagating-module note](twist-associative-order.md#the-propagating-module-and-the-retained-ope-source).

The actual zero mode

\[
\boxed{J=o(t)|_E=t_{3n-1}|_E}
\tag{14}
\]

preserves conformal weight and \(\chi\)-parity, and exchanges the two \(U\)-summands in (8). Invariant-form adjunction for a primary of integer weight \(d\) is

\[
(t_m)^\dagger=(-1)^d t_{2d-m-2}.
\]

Applying this with \(d=3n\), \(m=d-1\), gives the exact skew relation

\[
\boxed{J^\dagger=-J.}
\tag{15}
\]

This is an operator from the actual VOA product, not a Frobenius–Schur rotation with an inserted scalar.

It is also reached by the same-charge bare semion OPE. Let \(u\) be the original order-four twisted vacuum in \(U_A\). Since \(2A=(2,2)\), the projection of the \(u,u\) OPE to the lowest magnetic line is

\[
u_{2(15n/4)-3n-1}u=\kappa_Vt.
\tag{16}
\]

The three-point cover has ramification profile \((4,4,2)\); Riemann–Hurwitz gives genus one, and its order-four deck automorphism gives \(j=1728\). All lifted seed insertions are vacua. By the permutation-cover correspondence, its coefficient is

\[
\kappa_V=c_n Z_V(i),\qquad c_n\ne0,
\tag{17}
\]

where \(c_n\) contains the fixed coordinate and determinant-line normalization. Only its nonvanishing is used. The ordinary character has nonnegative coefficients and positive vacuum term at \(q=e^{-2\pi}\), so \(Z_V(i)>0\). Hence \(\kappa_V\ne0\). The complex block/cover and sewing identification is [Gui, arXiv:2111.04662v3, §§2.2 and 3.2](https://arxiv.org/abs/2111.04662). No arithmetic property of \(c_n\) is asserted.

## A verified nonzero critical descendant

Write

\[
\omega_{13}=\omega^{(1)}+\omega^{(3)},\qquad
\omega_{24}=\omega^{(2)}+\omega^{(4)},\qquad
e_0=\omega_{13}-\omega_{24}\in U_{(0,2)}.
\tag{18}
\]

Each factor has central charge \(48n\), and \(t\) has highest weight \(3n/2\) for each. Set

\[
\rho=(L_{-1}^{(13)}-L_{-1}^{(24)})t.
\tag{19}
\]

The twisted-module construction identifies this with a nonzero scalar multiple of \(\omega_V\otimes\mathbf1-\mathbf1\otimes\omega_V\), so \(\rho\ne0\). It is a diagonal Virasoro primary of weight \(3n+1\).

The difference field \(Y(e_0,z)\) is the difference of the two Virasoro fields. Its positive modes annihilate \(t\), including the zero-energy difference because the two highest weights agree. Therefore

\[
Y(e_0,-z)t=-z^{-1}\rho+O(z^0).
\]

Actual VOA skew symmetry gives

\[
Y(t,z)e_0=e^{zL_{-1}}Y(e_0,-z)t,
\qquad t_0e_0=-\rho,
\quad t_re_0=0\ (r\ge1).
\tag{20}
\]

Let \(T=L_{-1}\). Repeatedly using \([t_m,T]=m t_{m-1}\), all terms vanish except the one reaching mode zero. For \(m=3n-1\), this proves

\[
\boxed{
J\,T^{4n-2}e_0
=-\frac{(4n-2)!}{(n-1)!}\,T^{n-1}\rho\ne0.
}
\tag{21}
\]

The final vector is nonzero because \(\rho\) is a nonzero positive-weight primary: applying \(L_1^{n-1}\) to its displayed descendant gives a nonzero scalar multiple of \(\rho\). Both sides of (21) have conformal weight \(4n\) and lie in \(E\). Thus \(J\) is a verified nonzero skew operator on the actual critical parity carrier.

The input in (21) is a descendant of the weight-two primary \(e_0\). This calculation does not establish nonzero action on the separate Virasoro-primary subspace in weight \(4n\). It also does not prove that \(J\) is nondegenerate. The missing target is still evenness of \(\dim E\); a nonzero skew operator alone is insufficient.
