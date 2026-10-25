# Negative coordinate C2 character

Research date: 2026-10-25. The current [entry](../ENTRY.md) was reread in full. The negative-coordinate orbit lattice is already closed under all vertex modes. On its full negative-product quotient, every negative-coordinate distribution acts by multiplication by its vacuum value. Consequently the quotient is generated, as a module over the image of the original model, by the negative-coordinate vacuum orbit. For the model selected by the rescaled-generator construction, it is also a finite module over that commutative vacuum-distribution image. This reduces the remaining enlargement problem to that image; it does not establish its finite generation over the coefficient DVR or prove the [fixed divisibility statement](../input/01-lin-pei-divisibility.md).

## Setup

Retain the DVR \(A\), fraction field \(K\), positive-coordinate model \(M\), negative-coordinate group \(G_-\), and negative orbit lattice \(N\) of the [negative-distribution construction](../../lin-pei-divisibility/msg/construction-negative-coordinate-distribution-gate-2026-10-07.md). Thus \(M\) is mode-closed, and

\[
N=\operatorname{span}_A\{Dm:m\in M,\ D\in\operatorname{Dist}(G_-)\}.
\tag{1}
\]

The established construction proves that \(N\) has integral pairing, finite free graded pieces of the original rank, a polynomial positive-coordinate coaction, all divided translations, and stability under every negative-coordinate distribution. Let \(H\) be its mode hull, as in the [genus-zero hull theorem](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md). The present argument uses the same characteristic-zero coordinate covariance, with the same integral coefficient bounds, and proves \(H=N\) directly from these accepted properties.

For any integral vertex algebra \(X\), put

\[
\mathcal C_2(X)=\operatorname{span}_A\{a_{-r}b:a,b\in X,\ r\ge2\},
\qquad R(X)=X/\mathcal C_2(X).
\tag{2}
\]

The use of every \(r\ge2\) matters in residue characteristic two or three. The integral iterate and skewsymmetry identities make \(R(X)\) a commutative associative algebra under \([a][b]=[a_{-1}b]\). No division by a factorial or a saturation of \(\mathcal C_2(X)\) is used below.

## Coefficient bound

Work first over a finite universal nilpotent parameter ring \(S\), free over \(A\), with parameter ideal \(I\) satisfying \(I^d=0\). A negative coordinate and its inverse both have the form

\[
f(z)=z+a_0+\sum_{j=1}^{q}a_{-j}z^{-j},
\qquad a_0,a_{-j}\in I.
\tag{3}
\]

The centered coordinate \(f_z(t)=f(z+t)-f(z)\) is an integral positive coordinate over \(S[z^{-1}]\), with invertible linear coefficient. Its reduction at \(z^{-1}=0\) is \(t\). Applying the positive-coordinate state coaction to a fixed state \(a\) therefore produces

\[
A_f(z)a=a+\sum_{i=1}^{e}a_i z^{-i},
\tag{4}
\]

where all \(a_i\) belong to the same positive-coordinate-stable lattice as \(a\), tensored with \(S\). The sum is finite: only finitely many positive jets act on a fixed weight filtration, and inverses of the linear coefficient truncate by nilpotence. The precise choice of \(A_f\) or its inverse follows the state-coordinate convention and does not affect (4).

Write \(f(z)/z=1+\eta(z)\), where \(\eta\in I z^{-1}S[z^{-1}]\). For every integer \(k\),

\[
f(z)^k=z^k\sum_{j=0}^{d-1}\binom{k}{j}\eta(z)^j.
\tag{5}
\]

All coefficients are integral, including when \(k<0\). The powers of \(z\) in the parenthesized sum are nonpositive, and their lowest possible exponent has a bound independent of \(k\). Combining (4) and (5), each fixed coefficient of

\[
Y(A_f(z)a,f(z))b
=\sum_{i,n}(a_i)_n b\,z^{-i}f(z)^{-n-1}
\tag{6}
\]

uses finitely many mode indices \(n\). Here \(a_0=a\). More specifically, a contribution to \([z^{r-1}]\) necessarily satisfies

\[
n\le-r-i\le-r.
\tag{7}
\]

Indeed, the largest possible exponent of \(z^{-i}f(z)^{-n-1}\) is \(-i-n-1\). This bound holds coefficientwise before reduction modulo the uniformizer. Fixed parameter coefficients of all following identities are therefore finite integral sums.

## Orbit closure

Coordinate covariance, after moving the negative-coordinate operator to the left, has the form

\[
Y(a,z)U(g)b
=U(g)Y(A_g(z)a,f_g(z))b,
\tag{8}
\]

where \(f_g\) is \(g\) or \(g^{-1}\), according to the covariance convention, and \(A_g\) is the corresponding centered positive-coordinate state operator. Both satisfy (3)–(7). A scalar choice of lift cancels in conjugation, so (8) requires no additional central scalar.

First take \(a,b\in M\). Every state coefficient of \(A_g(z)a\) is in \(M\), and every mode product with \(b\) is in \(M\). By (5)–(6), a fixed Laurent and parameter coefficient on the right of (8) is a finite sum of negative-coordinate distributions applied to elements of \(M\). It lies in \(N\). Extracting the parameter coefficients on the left gives

\[
M_nN\subseteq N\qquad(n\in\mathbb Z).
\tag{9}
\]

The integral skewsymmetry identity is

\[
a_n b=\sum_{j\ge0}(-1)^{n+j+1}T^{(j)}(b_{n+j}a),
\qquad T^{(j)}=\frac{L_{-1}^j}{j!}.
\tag{10}
\]

Its sum is finite by truncation. Divided translations preserve \(N\), so (9) and (10) imply \(N_nM\subseteq N\).

Finally use (8) with \(a\in N\) and \(b\in M\). Positive-coordinate stability places the coefficients of \(A_g(z)a\) in \(N\). The just-proved inclusion places their mode products with \(b\) in \(N\), and negative-coordinate stability keeps the outer \(U(g)\) coefficients in \(N\). The same finite extraction proves

\[
N_nN\subseteq N\qquad(n\in\mathbb Z),
\qquad H=N.
\tag{11}
\]

This is a mode-closure statement, not finite strong generation. It also gives a shorter route to the mode hull's integral pairing: the pairing was already integral on \(N\).

## Quotient action

Apply covariance now in the other direction:

\[
U(g)Y(a,z)b
=Y(\widetilde A_g(z)a,\widetilde f_g(z))U(g)b,
\qquad a,b\in H.
\tag{12}
\]

Again \(\widetilde f_g\) is a negative coordinate, and \(\widetilde A_g(z)a\) has nonpositive powers of \(z\) and constant coefficient \(a\). By (7), the coefficient of \(z^{r-1}\) on the right uses only modes with index at most \(-r\). Hence

\[
U(g)(a_{-r}b)\in\mathcal C_2(H)\otimes_A S
\qquad(r\ge2).
\tag{13}
\]

Every negative-coordinate distribution therefore preserves \(\mathcal C_2(H)\).

For \(r=1\), all modes of index at most \(-2\) vanish in the quotient. The only surviving contribution has \(i=0\), mode index \(-1\), and constant coefficient of the Laurent factor. It gives

\[
[U(g)(a_{-1}b)]=[a]\,[U(g)b].
\tag{14}
\]

Taking \(b=\mathbf1\) and extracting any distribution coefficient \(D\) proves

\[
[U(g)a]=[U(g)\mathbf1]\,[a],
\qquad [Da]=[D\mathbf1]\,[a].
\tag{15}
\]

These are integral identities in the quotient. In particular, they do not follow by proving a rational identity and then cancelling an integer in \(R(H)\).

## Character

Set \(\chi_H(g)=[U(g)\mathbf1]\). The negative subgroup has the accepted splitting of the central extension. Equations (13)–(15), applied over a universal ring containing the parameters of both \(g\) and \(h\), give

\[
\chi_H(gh)=\chi_H(g)\chi_H(h),
\qquad \chi_H(1)=1,
\qquad \chi_H(g)^{-1}=\chi_H(g^{-1}).
\tag{16}
\]

If coordinate composition is written in the opposite order to operator composition, the factors on the right are reversed, which makes no difference in the commutative quotient. Thus \(\chi_H\) is a natural character of the formal negative-coordinate group with values in \(R(H)^\times\). Universal integral coefficient identities permit arbitrary parameter specializations after the proof over \(S\).

Equivalently, the distribution action factors through the algebra map

\[
\Phi_H:\operatorname{Dist}(G_-)\longrightarrow R(H),
\qquad D\longmapsto[D\mathbf1].
\tag{17}
\]

Indeed, \([DE\mathbf1]=[D\mathbf1][E\mathbf1]\) by (15). Its image \(C_H\) is commutative, so all distribution commutators are annihilated. Divided translations of positive order are also annihilated, since they kill the vacuum; directly, \(T^{(j)}a=a_{-j-1}\mathbf1\in\mathcal C_2(H)\) for \(j\ge1\).

Let \(B_M\subseteq R(H)\) be the image of \(R(M)\). Since \(H=N\), every class is a finite sum of classes \([Dm]\). Equation (15) therefore proves the surjection

\[
B_M\otimes_A C_H\twoheadrightarrow R(H),
\qquad b\otimes c\longmapsto bc.
\tag{18}
\]

In particular, the relative quotient \(H/(M+\mathcal C_2(H))=R(H)/B_M\) is generated over \(B_M\) by the vacuum-distribution classes modulo \(B_M\). The earlier distinction between mode generation and ordinary algebra generation is resolved here by (11), rather than by assuming that an arbitrary vertex generating set generates its \(\mathcal C_2\)-quotient as a commutative algebra.

For the selected model \(M=M_N\) of the [rescaled strong-generator construction](rescaled-strong-generator.md), this yields a finite module statement. That construction makes every nonconformal class \([y_i]\) integrally nilpotent, say \([y_i]^{L_i}=0\), so \(B_M\) is generated over \(A[\omega]\) by the at most \(\prod_iL_i\) bounded monomials \(\prod_i[y_i]^{e_i}\), with \(0\le e_i<L_i\). Since \([\omega]=\Phi_H(L_{-2})\in C_H\), the same bounded monomials generate \(R(H)\) as a \(C_H\)-module. In particular, any surjection from a divided-power algebra onto \(C_H\) makes \(R(H)\) a finite module over that divided-power algebra. This conclusion uses the selected rescaling and its integral nilpotence witnesses; it is not inferred merely from finite strong generation of an arbitrary \(M\).

## Odd-prime divided power

Suppose \(2\in A^\times\), in particular when the residue characteristic is three. The negative-coordinate flow

\[
f_t(z)=z\left(1+\frac{2t}{z^2}\right)^{1/2}
\tag{19}
\]

is integral over \(A\) for nilpotent \(t\). For \(m\ge1\), the coefficient \(2^m\binom{1/2}{m}=(-1)^{m-1}\operatorname{Cat}_{m-1}/2^{m-1}\) has only powers of two in its denominator. The formal branch with leading term \(z\) gives \(f_s\circ f_t=f_{s+t}\). With the fixed infinitesimal convention \(U(z+\epsilon z^{-1})=1-\epsilon L_{-2}\), its characteristic-zero action is

\[
U(f_t)=\exp(-tL_{-2})
=\sum_{m\ge0}(-t)^m\frac{L_{-2}^m}{m!}.
\tag{20}
\]

Thus negative-coordinate stability makes every divided power \(L_{-2}^m/m!\) integral on \(H\). Put \(w_m=L_{-2}^m\mathbf1/m!\). Comparing the coefficients of \(s^it^j\) in (16) for the flow (19) yields

\[
[w_i][w_j]=\binom{i+j}{i}[w_{i+j}],
\qquad [w_0]=1.
\tag{21}
\]

Consequently there is an actual algebra map

\[
\Gamma_A(x)\longrightarrow C_H\subseteq R(H),
\qquad x^{[m]}\longmapsto[w_m],
\qquad \deg x=2,
\tag{22}
\]

from the divided-power algebra. The separate [coordinate character and Frobenius tower theorem](coordinate-frobenius-tower.md) proves surjectivity by an integral translation-commutator argument, and supplies the corresponding divided-power classes at two without assuming integrality of pure \(L_{-2}\)-powers there.

## Scope

The new reduction is exact: the smallest orbit hull is the orbit lattice itself, and its full \(\mathcal C_2\)-quotient is generated over the original quotient image by a commutative vacuum-distribution algebra. For the selected rescaled model, the quotient is a finite module over that vacuum image. Neither grade-by-grade finite rank nor the character property bounds the number of generators of the vacuum image over \(A\). The companion theorem identifies that image as a quotient of one divided-power algebra at every prime, but its Frobenius generators may still survive at arbitrarily high indices. No finite-dimensional special-fiber quotient, arithmetic trace conclusion, or Lin–Pei divisibility conclusion is claimed.

## Verification

The author read the complete exploration entry and checked the finite extraction bound (5) for positive and negative exponents, the three successive closure inclusions, the integral Hasse skewsymmetry formula, the mode-index bound (7), and the distinction between the two covariance orientations. The translation and first-order \(L_{-2}\) cases agree with (15): translations act trivially on the quotient, while \(-L_{-2}\) acts by multiplication by \(-[\omega]\). The flow coefficient formula, its group law, and the binomial multiplication law (21) were also checked. The proof uses accepted coordinate covariance and stability as premises; it does not require an integral perfect pairing, a new sewing assertion, or cancellation in a torsion quotient.
