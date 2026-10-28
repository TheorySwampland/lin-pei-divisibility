# Integral formal coordinate action

**The global conformal seed can be chosen stable under the full group functor of formal changes of coordinate, over the complete ring of integers and at both primes two and three.** Finite coordinate data on finitely many strong generators suffice: weight scaling clears their denominators, and exact coordinate covariance propagates integrality to every negative-mode word. On a smooth relative curve this constructs an integral state sheaf with a coordinate-compatible formal vertex operation and an integral translation stratification.

The result does not provide an integral vacuum section on moduli, perfect sewing, or simple or rational reduction. In particular, it does not establish integrality of the selected genus-three moment.

This fourth-batch author derivation starts from commit \(\texttt{933155c}\), uses the [global conformal seed theorem](conformal-dvr-seed.md#global-model-over-a-number-field), and awaits independent review. The companion [coordinate and stress calculation](integral-coordinate-stress.md) fixes the characteristic-zero action and its central normalization.

## Group functor and convention

For every commutative ring \(A\), let

\[
G(A)=
\left\{
f(t)=a_1t+a_2t^2+\cdots\in tA[[t]]:
a_1\in A^\times
\right\},
\tag{1}
\]

with product \(f\circ g=f(g(t))\). This is represented by the integral Hopf algebra

\[
\mathscr H_{\mathbb Z}
=\mathbb Z[a_1,a_1^{-1},a_2,a_3,\ldots].
\tag{2}
\]

Composition and inversion have integral coefficients, the latter obtained recursively using only \(a_1^{-1}\). This convention is opposite to composition of the corresponding substitutions as ring automorphisms.

On a characteristic-zero conformal VOA \(W\), use the state action \(U\) normalized by

\[
U(at)=a^{L_0},\qquad
U\!\left(\frac{t}{1-bt}\right)=e^{bL_1},
\qquad
U(f\circ g)=U(f)U(g).
\tag{3}
\]

For \(f_z(t)=f(z+t)-f(z)\), its exact covariance is

\[
\boxed{
U(f)Y(v,z)U(f)^{-1}
=Y\bigl(U(f_z)v,f(z)\bigr).
}
\tag{4}
\]

This is the inverse of the state-coordinate convention in Frenkel's [*Vertex algebras and algebraic curves*, §4.1, equation (16)](https://www.numdam.org/item/SB_1999-2000__42__299_0.pdf). Formula (4), the positive-energy grading, and the usual Virasoro action are the characteristic-zero input. The integral extension below is derived from them.

The action preserves the increasing filtration

\[
F_hW=\bigoplus_{r=0}^{h}W_r.
\]

On this finite-dimensional space it factors through the jet \(a_1,\ldots,a_{h+1}\). The degree-\(h\) associated-graded action is exactly multiplication by \(a_1^h\). All other matrix entries strictly lower conformal weight.

One way to see the finite algebraicity is to write, over \(\mathbb Q\),

\[
f(t)=
a_1\exp\!\left(\sum_{j\geq1}b_jt^{j+1}\partial_t\right)t.
\tag{5}
\]

Each \(b_j\) is a rational polynomial in \(a_2/a_1,\ldots,a_{j+1}/a_1\). The corresponding state operator is

\[
U(f)=a_1^{L_0}\exp\!\left(\sum_{j\geq1}b_jL_j\right).
\tag{6}
\]

On \(F_hW\), only positive-mode words of total weight drop at most \(h\) survive. Thus (6) has finitely many coefficients in \(K[a_1,a_1^{-1},\ldots,a_{h+1}]\), if \(W\) is defined over \(K\). No assertion that these coefficients are initially integral is needed.

## Unscaled conformal vector

The stress sector has no remaining denominator obstruction. For \(f\) as in (1),

\[
\boxed{
U(f)\omega
=a_1^2\omega+
\frac c2
\left(\frac{a_3}{a_1}-\frac{a_2^2}{a_1^2}\right)\mathbf1.
}
\tag{7}
\]

Indeed, in (5), \(b_1=a_2/a_1\) and \(b_2=a_3/a_1-(a_2/a_1)^2\). The identities

\[
L_1\omega=0,\qquad
L_2\omega=(c/2)\mathbf1,\qquad
L_j\omega=0\quad(j\geq3)
\]

give (7) immediately. Put

\[
\beta(f)=\frac{a_3}{a_1}-\frac{a_2^2}{a_1^2}.
\]

Direct composition gives the integral cocycle identity

\[
\beta(f\circ g)=g_1^2\beta(f)+\beta(g),
\tag{8}
\]

which agrees with (3) on the free span of \(\mathbf1,\omega\). Thus (7) defines this rank-two action over any coefficient ring containing \(c/2\), including rings of residue characteristic two or three.

For centered coordinates at \(z\), use the Hasse coefficients

\[
f(z+t)-f(z)=
f^{[1]}(z)t+f^{[2]}(z)t^2+f^{[3]}(z)t^3+\cdots.
\]

Then the central correction is literally

\[
\frac c2
\left(
\frac{f^{[3]}(z)}{f^{[1]}(z)}
-\left(\frac{f^{[2]}(z)}{f^{[1]}(z)}\right)^2
\right).
\tag{9}
\]

The Hasse coefficients are integral polynomials in the original coefficients; no division by two or six occurs. In characteristic zero, (9) is \((c/12)\operatorname{Sch}(f)\). For \(c=24n\), the ordinary-derivative expression is also visibly integral:

\[
\frac c{12}\operatorname{Sch}(f)
=2n\frac{f'''}{f'}
-3n\left(\frac{f''}{f'}\right)^2.
\tag{10}
\]

The conformal vector is kept unscaled, and \(B(\mathbf1,\mathbf1)=1\) is unchanged.

## Finite scaling theorem

Let \(K\) be a number field, \(R=\mathcal O_K\), and let \(W_K\) satisfy the hypotheses of the [global seed theorem](conformal-dvr-seed.md#global-model-over-a-number-field), with \(c/2\in R\). In particular, choose finitely many positive-weight quasiprimary strong generators

\[
\{\omega,q_1,\ldots,q_t\},\qquad
\operatorname{wt}(q_i)=h_i.
\]

Choose homogeneous negative-word expansions for all singular generator products as in that theorem. For a negative word \(w\), let \(\sigma(w)\) be the sum of the weights of its non-\(\omega\) generators, so

\[
\sigma(w)\leq\operatorname{wt}(w).
\tag{11}
\]

For each \(q_i\), expand its finite universal coordinate transform in the original word spanning set:

\[
U(f)q_i
=a_1^{h_i}q_i
+\sum_{\substack{r<h_i\\w\in W_r}}
P_{i,w}(a_1,a_1^{-1},a_2,\ldots,a_{h_i+1})\,w.
\tag{12}
\]

Here only finitely many chosen words occur and every \(P_{i,w}\) is a polynomial with coefficients in \(K\). Take one positive integer \(d\) which clears all coefficients in these finitely many polynomials and all singular-product coefficients required by the seed construction.

Replace

\[
q_i\longmapsto\widehat q_i=d^{h_i}q_i,
\qquad \omega\longmapsto\omega,
\tag{13}
\]

and let \(\mathcal S\) be the \(R\)-span of their negative-mode words. The previous proof gives all-mode closure, finite projective grades, divided Möbius stability, and integral \(B\).

The coordinate transform of \(\widehat q_i\) is integral as well. A word \(w\) in (12) is replaced by \(\widehat w=d^{\sigma(w)}w\), and its coefficient becomes

\[
d^{h_i-\sigma(w)}P_{i,w}.
\]

Since \(r<h_i\),

\[
h_i-\sigma(w)\geq h_i-r\geq1.
\tag{14}
\]

Thus the chosen \(d\) clears every coefficient. The same-weight term \(a_1^{h_i}\widehat q_i\) already has unit coefficient. Equation (7) handles the unscaled \(\omega\). This proves integral universal coordinate covariance on the finite generator list.

## Propagation to every state

Put

\[
\mathscr H_R=R[a_1,a_1^{-1},a_2,a_3,\ldots],
\qquad f(t)=\sum_{j\geq1}a_jt^j
\]

for the universal coordinate. The centered coordinate \(f_z(t)\) has coefficients

\[
f^{[j]}(z)=
\sum_{\ell\geq j}\binom{\ell}{j}a_\ell z^{\ell-j}
\in\mathscr H_R[[z]],
\tag{15}
\]

and \(f^{[1]}(z)\) is a unit. Substitution in the already integral generator coaction proves

\[
U(f_z)g\in
\mathcal S\otimes_R\mathscr H_R[[z]]
\]

for every hatted generator \(g\). Only finitely many state directions occur for each such \(g\).

Now induct on negative-word length. The vacuum is fixed. Assuming \(U(f)v\) is integral, covariance gives

\[
U(f)(g_{-a}v)
=[z^{a-1}]\,
Y\bigl(U(f_z)g,f(z)\bigr)\,U(f)v.
\tag{16}
\]

Every mode product on the right is integral by mode closure of \(\mathcal S\). Since \(f(z)=z(a_1+a_2z+\cdots)\), every Laurent power of \(f(z)\) has coefficients in \(\mathscr H_R\). The indicated coefficient is a finite sum: positive modes truncate on the finitely many input states, while increasingly negative modes start in increasingly positive powers of \(z\). Hence

\[
U(f)(g_{-a}v)\in\mathcal S\otimes_R\mathscr H_R.
\]

This proves integrality on every state, without imposing a uniform denominator estimate in all grades.

The group law, inverse law and covariance hold in the generic fiber. The relevant universal coefficient rings are torsion-free over \(R\), and the finite grade modules of \(\mathcal S\) are projective, so these identities hold integrally. We have therefore constructed an actual Hopf coaction

\[
\boxed{
\mathcal S\longrightarrow\mathcal S\otimes_R\mathscr H_R,
}
\tag{17}
\]

preserving every \(F_h\mathcal S\) and factoring there through the jet \(a_1,\ldots,a_{h+1}\). Base change supplies a \(G(A)\)-action for **every** commutative \(R\)-algebra \(A\), including rings with torsion or nilpotents.

This statement concerns the group functor (1), not arbitrary separate exponentials \(e^{bL_j}\) over an integral ring. For example, the formal flow of \(t^3\partial_t\) has expansion

\[
\frac{t}{\sqrt{1-2bt^2}}
=t+bt^3+\frac32b^2t^5+\cdots,
\]

and is not a universal integral coordinate over \(\mathbb Z[b]\). The integral group action controls the combinations of positive Virasoro operators belonging to genuine integral coordinate jets.

## State sheaf on a smooth integral curve

Let \(X\to\operatorname{Spec}R\) be smooth of relative dimension one. Étale locally choose a coordinate \(x\). On the completion of \(X\times_R X\) along its diagonal, use the centered parameter

\[
z=x_2-x_1.
\]

If \(y\) is another étale coordinate, the change of centered parameter is

\[
f_x(z)=y(x+z)-y(x)\in\mathcal O_X[[z]],
\qquad f_x'(0)\in\mathcal O_X^\times.
\tag{18}
\]

This notation denotes the formal étale Taylor expansion; its coefficients are Hasse coefficients, so it is valid without characteristic restrictions.

Glue the local finite projective sheaves \(\mathcal O_X\otimes_R F_h\mathcal S\) by the transition maps

\[
v_y=U(f_x)v_x.
\tag{19}
\]

Centered-coordinate composition and (17) give the Čech cocycle identity. Thus each filtration piece descends to a vector bundle \(\mathcal V_{\leq h}\), and

\[
\mathcal V_X=\varinjlim_h\mathcal V_{\leq h}
\tag{20}
\]

is an ind locally free state sheaf. Equivalently, it is associated to the formal-coordinate torsor by the representation (17).

Formula (4) identifies the formal vertex operation in the two charts: the state at the moving point transforms by \(U((f_x)_z)\), the base fiber by \(U(f_x)\), and the separation parameter becomes \(f_x(z)\). Therefore the local vertex operators glue as a coordinate-compatible operation on the punctured formal diagonal. The vacuum glues globally.

This is a state sheaf with a geometric vertex operation. The transition maps are not claimed to be automorphisms of a vertex algebra with a fixed formal variable. Nor is \(\omega\) a coordinate-independent scalar section: the span of \(\mathbf1,\omega\) descends using the precise rank-two transformation (7).

## Integral translation stratification

There is also integral transport along the formal diagonal. Set \(T=L_{-1}\). On the \(N\)-th infinitesimal neighborhood, translation is the finite operator

\[
P_x(z)=
\sum_{a=0}^{N}(-z)^aT^{[a]}
\pmod{z^{N+1}}.
\tag{21}
\]

Its coefficients preserve \(\mathcal S\), and it carries \(F_h\) into \(F_{h+N}\). The divided-translation identities imply the composition law for consecutive translations.

Applying (4) to the vacuum creation identity gives

\[
U(f_x)e^{zT}
=e^{f_x(z)T}U(f_{x+z}).
\]

Equivalently,

\[
\boxed{
U(f_{x+z})e^{-zT}
=e^{-f_x(z)T}U(f_x).
}
\tag{22}
\]

Every coefficient of (22) is integral. Thus (21) is compatible with the coordinate transitions and gives a stratification of the state sheaf on every finite diagonal neighborhood. Its first-order connection is locally

\[
\nabla=d+T\,dx.
\tag{23}
\]

This constructs the transport directly through integral Hasse operators. It does not infer integrality from characteristic-zero differential equations or from termwise division by factorials.

The construction uses the full stratification. It does not identify the cokernel of the ordinary connection alone with a characteristic-\(p\) current or chiral Lie algebra. In any later integral coinvariant construction, the divided-translation identities must remain available.

## Central and Hodge normalization

For the target, the central charge remains \(c=24n\), the vacuum remains normalized by \(B(\mathbf1,\mathbf1)=1\), and the conformal vector remains unscaled. Its Virasoro commutator is

\[
[L_r,L_s]
=(r-s)L_{r+s}
+2n(r^3-r)\delta_{r+s,0}I,
\tag{24}
\]

with integral central coefficient. On the positive coordinate group this central extension is split: \(U\) in (17) is an honest action, rather than a projective action. The central charge is nevertheless retained in the stress transformation (7)–(10).

The established complex vacuum normalization in the [genus-three theorem](genus-three-arithmetic.md#canonical-complex-realization) is the Hodge power

\[
\lambda^{c/2}=\lambda^{12n}.
\tag{25}
\]

That exponent is distinct from the local weight two of \(\omega\). For a smooth proper family of curves, \(\lambda=\det\pi_*\Omega^1\) and its integral power \(\lambda^{12n}\) are defined over the arithmetic base. The present local construction neither rescales (25) nor introduces a root of a line bundle.

What remains unproved is an integral global comparison taking the vacuum conformal block to a section of that line with the required sewing and normalization. The state pairing is integral but generally not perfect; it is also not an invariant scalar metric under the full coordinate group. Consequently local coordinate descent does not integralize its inverse-Gram sewing contractions. No flatness of coinvariants, reduction rationality, or Fourier integrality follows from (17)–(25).

The [grade-two evenization](discriminant-quadratic.md) is compatible with the new coordinate action. The Virasoro subalgebra \(\operatorname{Vir}(\omega)\) is \(G\)-stable by (7) and the same covariance argument on its negative words. Flatness of \(\mathscr H_R\) therefore makes \(\mathcal S\cap\operatorname{Vir}(\omega)\) a subcomodule, and

\[
\bigl(\mathcal S\cap\operatorname{Vir}(\omega)\bigr)+2\mathcal S
\tag{26}
\]

remains fully coordinate-stable. Thus the existing finite marked quadratic carrier can be sourced from a model with the full local coordinate compatibility proved here.

## Consequence for the original character

The [arithmetic specialization theorem](arithmetic-finite-presentation.md#statement) replaces every original eligible complex \(V\) by an eligible number-field VOA \(W_K\) with exactly the same character. Applying the construction above gives a single \(G\)-compatible \(\mathcal O_K\)-model for \(W_K\). Its localization at every prime above two or three has the required mode and full coordinate compatibility.

Thus coordinate-compatible integral state data and their curve localization are now available for every original target character. The remaining arithmetic issue lies in the global holomorphic relation or complete sewing contraction, not in existence of local coordinate-stable models.
