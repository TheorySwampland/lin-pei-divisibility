# Integral coordinate action on the stress vector

Fix ordinary composition of formal series:

\[
G(A)=\{f(t)=a_1t+a_2t^2+\cdots:\ a_1\in A^\times\},
\qquad
(f\circ g)(t)=f(g(t)).
\tag{1}
\]

With the convention specified below, the exact stress-vector formula is

\[
\boxed{
U(f)\omega
=a_1^2\omega+
\frac c2\left(\frac{a_3}{a_1}-\frac{a_2^2}{a_1^2}\right)\mathbf1.
}
\tag{2}
\]

Thus the free rank-two span of \(\mathbf1,\omega\) has an integral coordinate-group action over any coefficient ring containing \(c/2\). For the target \(c=24n\), this coefficient is \(12n\), including at \(2\) and \(3\). Higher states require their own finite jet matrices, as used in the companion [integral coordinate construction](integral-coordinate-action.md).

The formulas and convention conversion below are author derivations from the standard coordinate covariance theorem. No integral partition-function or perfect-pairing assertion is made.

## Convention and primary-source conversion

For a characteristic-zero coefficient algebra, choose the coordinate action satisfying

\[
U(at)=a^{L_0},
\qquad
U\left(\frac{t}{1-bt}\right)=\exp(bL_1),
\qquad
U(f\circ g)=U(f)U(g).
\tag{3}
\]

Composition of the corresponding ring automorphisms \(h(t)\mapsto h(f(t))\) is opposite to the series composition in (1). This accounts for the inverse in the following source conversion.

Frenkel’s primary account [*Vertex algebras and algebraic curves*, Bourbaki seminar 875, §4.1, equation (16)](https://www.numdam.org/item/SB_1999-2000__42__299_0.pdf) uses the action \(R_{\mathrm{src}}\) integrating \(L_j\leftrightarrow-t^{j+1}\partial_t\), and records Huang’s identity

\[
Y(v,z)
=R_{\mathrm{src}}(f)\,
Y\left(R_{\mathrm{src}}(f_z)^{-1}v,f(z)\right)
R_{\mathrm{src}}(f)^{-1},
\qquad
f_z(t)=f(z+t)-f(z).
\tag{4}
\]

Set \(U(f)=R_{\mathrm{src}}(f)^{-1}\). Then (4) becomes exactly

\[
\boxed{
U(f)Y(v,z)U(f)^{-1}
=Y\left(U(f_z)v,f(z)\right).
}
\tag{5}
\]

In particular, a scaling gives the usual \(a^{L_0}\)-covariance, and the infinitesimal substitution \(f(t)=t+\epsilon t^{j+1}\) gives \(U(f)=1+\epsilon L_j\). Both signs in (3) follow.

The order in (5) is also compatible with

\[
(f\circ g)_z=f_{g(z)}\circ g_z.
\tag{6}
\]

Using (5) first for \(g\) and then for \(f\) gives the local state operator \(U(f_{g(z)})U(g_z)\), agreeing with (6).

## Finite jet triangular representation

Over a characteristic-zero algebra, write uniquely

\[
f(t)
=a_1\exp\left(\sum_{j\ge1}b_jt^{j+1}\partial_t\right)t.
\tag{7}
\]

Let \(\alpha_j=a_{j+1}/a_1\). The coefficients \(b_j\) are universal rational polynomials in \(\alpha_1,\ldots,\alpha_j\), homogeneous of weighted degree \(j\) when \(\operatorname{wt}(\alpha_i)=i\). For example,

\[
\begin{aligned}
b_1&=\alpha_1,\\
b_2&=\alpha_2-\alpha_1^2,\\
b_3&=\alpha_3-\frac52\alpha_1\alpha_2+\frac32\alpha_1^3.
\end{aligned}
\tag{8}
\]

The action in convention (3) is

\[
\boxed{
U(f)=a_1^{L_0}\exp\left(\sum_{j\ge1}b_jL_j\right).
}
\tag{9}
\]

This formula may be read as a finite formula on each finite weight truncation. Indeed, \(L_j\) lowers weight by \(j\), and \(L_jV_h=0\) for \(j>h\). Therefore \(U(f)\) preserves

\[
V_{\le H}=\bigoplus_{h=0}^H V_h,
\]

and its restriction factors through the jet \(f\bmod t^{H+2}\). It is an algebraic representation of the finite jet group with coordinate ring

\[
K[a_1,a_1^{-1},a_2,\ldots,a_{H+1}].
\tag{10}
\]

More precisely, its block from \(V_h\) to \(V_r\), \(r\le h\), has the form

\[
U(f)_{r,h}
=a_1^r
P_{r,h}(\alpha_1,\ldots,\alpha_{h-r}),
\tag{11}
\]

where \(P_{r,h}\) is a weighted-homogeneous polynomial of degree \(h-r\) whose coefficients are rational linear combinations of the actual operator words

\[
L_{j_1}\cdots L_{j_\ell}\big|_{V_h},
\qquad
j_1+\cdots+j_\ell=h-r.
\]

For \(r=h\), equation (11) means \(U(f)_{h,h}=a_1^hI\). The matrix is triangular with respect to weight and has determinant

\[
\det U(f)\big|_{V_{\le H}}
=a_1^{\sum_{h=0}^H h\dim V_h}.
\tag{12}
\]

Only finitely many rational denominators occur at any fixed \(H\). They are not automatically units at \(2\) or \(3\); (8) already exhibits a denominator in the logarithmic jet coordinate \(b_3\). The finite matrix statement identifies the exact finite input that an integral rescaling construction has to control.

## Stress-vector computation

For \(\omega=L_{-2}\mathbf1\), the Virasoro relations give

\[
L_1\omega=0,\qquad
L_2\omega=\frac c2\mathbf1,\qquad
L_j\omega=0\quad(j\ge3).
\tag{13}
\]

Every positive Virasoro operator kills the vacuum. Hence (9) reduces on \(\omega\) to

\[
U(f)\omega
=a_1^{L_0}\left(\omega+b_2\frac c2\mathbf1\right),
\]

which is (2) by (8). In particular, no higher logarithmic jet denominator can enter this two-dimensional representation.

There is a direct verification over an arbitrary ring, without exponentials. Put

\[
\beta(f)=\frac{a_3}{a_1}-\frac{a_2^2}{a_1^2}.
\tag{14}
\]

If \(g(t)=d_1t+d_2t^2+d_3t^3+\cdots\), substitution in the first three coefficients gives

\[
\boxed{
\beta(f\circ g)=d_1^2\beta(f)+\beta(g).
}
\tag{15}
\]

Thus the matrix on the ordered basis \((\mathbf1,\omega)\),

\[
\boxed{
U(f)=
\begin{pmatrix}
1&(c/2)\beta(f)\\
0&a_1^2
\end{pmatrix},
}
\tag{16}
\]

obeys \(U(f\circ g)=U(f)U(g)\) over every ring containing \(c/2\). Its determinant \(a_1^2\) is a unit. Equations (14)–(16) only use ordinary polynomial operations and \(a_1^{-1}\), so remain valid in characteristics \(2\) and \(3\).

The nonzero vacuum entry in (16) is the stress anomaly. It does not make \(U\) a projective representation of this formal coordinate group: positive-index Virasoro operators have no central term in their brackets, and the matrix identity (15) is an honest group law.

## Schwarzian and Hasse form

Write \(\mathsf T(z)=Y(\omega,z)\). Since

\[
f_z(t)=f'(z)t+\frac{f''(z)}2t^2+\frac{f'''(z)}6t^3+\cdots,
\]

equations (2) and (5) give, in characteristic zero,

\[
\boxed{
U(f)\mathsf T(z)U(f)^{-1}
=f'(z)^2\mathsf T(f(z))
+\frac c{12}\operatorname{Sch}(f;z)\,I,
}
\tag{17}
\]

where

\[
\operatorname{Sch}(f;z)
=\frac{f'''(z)}{f'(z)}
-\frac32\left(\frac{f''(z)}{f'(z)}\right)^2.
\tag{18}
\]

For integral work the appropriate formula uses the Hasse derivatives

\[
f^{[j]}(z)
=\sum_{m\ge j}\binom mj a_mz^{m-j},
\qquad
f(z+t)-f(z)=\sum_{j\ge1}f^{[j]}(z)t^j.
\tag{19}
\]

The linear coefficient \(f^{[1]}(z)\) is a unit in \(A[[z]]\). Therefore the actual integral local-state identity is

\[
\boxed{
U(f_z)\omega
=f^{[1]}(z)^2\omega+
\frac c2\left(
\frac{f^{[3]}(z)}{f^{[1]}(z)}
-\frac{f^{[2]}(z)^2}{f^{[1]}(z)^2}
\right)\mathbf1.
}
\tag{20}
\]

This expression makes sense over arbitrary coefficient rings with \(c/2\) present. In characteristic zero, \(f^{[j]}=f^{(j)}/j!\), and (20) becomes (17). For \(c=24n\), the vacuum coefficient is

\[
12n\left(
\frac{f^{[3]}}{f^{[1]}}
-\frac{(f^{[2]})^2}{(f^{[1]})^2}
\right).
\tag{21}
\]

Thus neither \(1/2\) nor \(1/3\) is an unavoidable denominator in the stress-coordinate transformation. Reducing the Hasse expression is the meaningful operation at those primes; separately reducing the fractions in the ordinary-derivative notation (18) is unnecessary.

## Relation with the Hodge exponent

The local stress correction is conventionally written with coefficient \(c/12\) because the Schwarzian in (18) is six times the third-jet expression in (14). The corresponding global Virasoro uniformization identifies the central-charge-\(c\) Atiyah algebra with the Atiyah algebra of \(\lambda_g^{c/2}\); see Carpi–Codogni, [arXiv:2605.26972v1, §6.2 and Theorem 1.1](https://arxiv.org/html/2605.26972v1). For the target, the Hodge exponent is therefore

\[
\frac c2=12n.
\tag{22}
\]

The exponent in (22) concerns the Hodge line on the moduli of curves. It is distinct from the local stress weight \(2\) in \(a_1^2\omega\). Formula (2) supplies an integral local coordinate action on the stress span, while the quoted global theorem supplies complex normalized Hodge sections. Neither statement controls inverse-Gram sewing contractions, the arithmetic extension of the vacuum section, or the selected genus-three Fourier moment.
