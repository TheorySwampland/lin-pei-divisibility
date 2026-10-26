# Wild rational charge order

Research date: 2026-10-27, continuing from `3f2ace2`. The [entry](../ENTRY.md) and current next step were reread. The rational charge construction has an exact arithmetic division: a reduced slope \(a/q\) gives a cofinite rounded order precisely when the residue prime does not divide \(q\). The tame implication is the existing [finite lattice-module construction](rational-charge-model-approximation.md#rational-slope-gives-an-actual-finite-module-presentation). This note proves the other implication by a surjection from the actual full special-fiber \(C_2\)-quotient onto a divided-power algebra.

The bad models here have rational slopes. A finite set of actual paired exponential seeds can fix such a slope among **all** additive-functional rounded orders, so replacing it by a nearby tame rational slope need not preserve the fixed starting hull. This does not yet prove that a bad model is globally optimal among arbitrary coordinate orders: a competitor with a different neutral lattice or mixed-charge lattice remains possible. The new result identifies an exact arithmetic obstruction that an improvement outside the rounded family would have to overcome.

## Actual rational order

Use the same standard integral lattice VOA input as the [irrational-charge construction](irrational-charge-maximal-order.md#standard-actual-input). Thus

\[
R=\mathbb Z_{(p)},\qquad \pi=p,\qquad k=\mathbb F_p,
\qquad \Lambda=E_8^{\oplus3},
\qquad L=\bigoplus_{\gamma\in\Lambda}L_\gamma,
\tag{1}
\]

with \(L_\gamma=\mathcal S_{\Lambda,R}e^\gamma\). The generic target is the actual strongly rational holomorphic VOA \(V_{\Lambda,\mathbb Q}\). Write \(\mathcal S=\mathcal S_{\Lambda,R}\) for its standard neutral symmetric-function lattice.

Fix a primitive functional \(\ell:\Lambda\to\mathbb Z\), a reduced fraction \(a/q\) with \(q>0\), and

\[
A=A_{a/q}
=\bigoplus_{\gamma\in\Lambda}
\pi^{\lceil a\ell(\gamma)/q\rceil}L_\gamma,
\qquad
K=\{\gamma:\ell(\gamma)\in q\mathbb Z\}.
\tag{2}
\]

Mode closure, full coordinate stability, normalization, and maximality are supplied by the companion construction. Those arguments apply to rational as well as irrational additive functionals. This note does not re-prove maximality.

The opposite-charge product has one simple valuation factor:

\[
\left\lceil\frac{a\ell(\gamma)}q\right\rceil
+\left\lceil\frac{-a\ell(\gamma)}q\right\rceil
=\begin{cases}0,&\gamma\in K,\\1,&\gamma\notin K.\end{cases}
\tag{3}
\]

Consequently a product of opposite nonintegral charge sectors is zero in the neutral sector after reduction modulo \(\pi\). The integral-charge sectors \(K\) retain their standard products and the **full** neutral lattice \(\mathcal S\). When \(p\mid q\), this neutral lattice need not equal \(\mathcal S_{K,R}\); the unit-denominator induction of the tame construction is unavailable.

## A directional divided-power symbol

Assume \(p\mid q\). Let \(\Gamma_k(x)\) be the divided-power algebra, with \(x^{[m]}\) of conformal weight \(m\) and

\[
x^{[r]}x^{[s]}=\binom{r+s}{r}x^{[r+s]}.
\tag{4}
\]

For \(\alpha\in\Lambda\), the actual Schur generating series is

\[
S_\alpha(t)
=\exp\left(\sum_{n\ge1}\frac{\alpha(-n)}n t^n\right)
=\sum_{m\ge0}h_m(\alpha)t^m.
\tag{5}
\]

Define a graded algebra map on the neutral Fock lattice after reduction by

\[
\boxed{
\sigma(h_m(\alpha))=\ell(\alpha)^m x^{[m]}.
}
\tag{6}
\]

Here \(\ell(\alpha)\) is reduced in \(k\). For a lattice basis, the coefficients \(h_m(\alpha_i)\) freely generate the symmetric-function algebra, so (6) defines a map. It is compatible with the other lattice vectors because \(S_{\alpha+\beta}=S_\alpha S_\beta\), and the divided-power exponential satisfies the same addition formula. Thus

\[
\sigma(S_\alpha(t))
=\sum_{m\ge0}\ell(\alpha)^m x^{[m]}t^m,
\qquad
\sigma(S_\alpha(z+t)S_{-\alpha}(z))
=\sigma(S_\alpha(t)).
\tag{7}
\]

The second identity is the divided-power addition formula; it does not use division in \(k\). In particular, for every \(\kappa\in K\),

\[
\boxed{\sigma(S_\kappa(z))=1,}
\tag{8}
\]

because \(\ell(\kappa)\in q\mathbb Z\subseteq p\mathbb Z\).

Extend \(\sigma\) linearly to \(A/\pi A\) by sending every nonzero charge summand to zero and using (6) on its unchanged neutral summand. The next argument checks the entire actual negative-product relation space, including products with nonzero opposite charges.

## The full negative-product relation

The following normal-order fact records the needed integral coefficient statement. Take coefficient states of

\[
a(\mathbf t)=\prod_iS_{\alpha_i}(t_i)e^\kappa,
\qquad
b(\mathbf u)=\prod_jS_{\beta_j}(u_j)e^{-\kappa}.
\tag{9}
\]

Their coefficients span the standard charge sectors integrally. The ordinary lattice-field identity

\[
Y(e^\alpha,t)e^{\kappa-\alpha}
=\epsilon\,t^{(\alpha,\kappa-\alpha)}S_\alpha(t)e^\kappa
\tag{10}
\]

gives the creation ratio in (7) after associating the two fields at \(z+t\) and \(z\). For all the Schur factors in (9), the exact normal-order expression is

\[
\begin{aligned}
Y(a(\mathbf t),z)b(\mathbf u)
={}&\epsilon\,z^{-(\kappa,\kappa)}
\mathcal C_\kappa(z;\mathbf t,\mathbf u)
S_\kappa(z)
\prod_i\bigl(S_{\alpha_i}(z+t_i)S_{-\alpha_i}(z)\bigr)
\prod_jS_{\beta_j}(u_j),\\
\mathcal C_\kappa
={}&\prod_i\left(1+\frac{t_i}{z}\right)^{-(\alpha_i,\kappa)}
\prod_j\left(1-\frac{u_j}{z}\right)^{(\kappa,\beta_j)}
\prod_{i,j}
\left(
\frac{(z+t_i-u_j)z}{(z+t_i)(z-u_j)}
\right)^{(\alpha_i,\beta_j)}.
\end{aligned}
\tag{10a}
\]

The products of creation series in (10a) are ordinary Fock products. One derives (10a) by writing the field of the exponential of the negative Heisenberg modes as the normally ordered exponential of their derivative fields. Its creation parts are the displayed ratios. Its zero modes on \(e^{-\kappa}\) give the first product in \(\mathcal C_\kappa\); the charged annihilation field crossing the second input gives the second product; and the remaining oscillator contractions give the third. The latter factor is precisely the one in the [integral neutral calculation](primitive-lattice-c2-model.md#fock-multiplication-in-the-full-quotient).

Every exponent in \(\mathcal C_\kappa\) is an integer. Expanded at \(z=\infty\), it has constant term one and only nonpositive \(z\)-powers, with integral input-parameter coefficients. The creation ratios are divided-translation series of actual integral states. Thus (10a) is an integral coefficient identity before reduction; no rational factorial coefficient is reduced separately.

When \(\kappa\in K\), applying (7)–(8) to the neutral output removes all positive \(z\)-powers from the creation part. Hence

\[
\boxed{
\sigma\bigl(Y(a(\mathbf t),z)b(\mathbf u)\bigr)
\in z^{-(\kappa,\kappa)}
\Gamma_k(x)[[\mathbf t,\mathbf u]][[z^{-1}]].
}
\tag{11}
\]

The right side means that every fixed input-parameter coefficient has only the indicated nonpositive powers of \(z\); no convergence or completion of the VOA lattice is asserted. For \(\kappa=0\), its constant coefficient is exactly \(\sigma(a(\mathbf t))\sigma(b(\mathbf u))\), since the contraction factors have constant term one. For \(\kappa\ne0\), positive definiteness gives \((\kappa,\kappa)>0\), so the constant coefficient is zero as well.

Now consider arbitrary charge-homogeneous inputs from \(A\). If their total charge is nonzero, every output is killed by \(\sigma\). If they have opposite charges outside \(K\), their neutral output is already zero modulo \(\pi\) by (3). For opposite charges in \(K\), (11) gives no coefficient of \(z^{j-1}\) for any \(j\ge2\). Therefore

\[
\boxed{\sigma(C_2(A)+\pi A)=0.}
\tag{12}
\]

The constant-coefficient assertion following (11) also proves

\[
\sigma(a_{-1}b)=\sigma(a)\sigma(b)
\tag{13}
\]

for every pair of inputs. Thus the descended map is a unital graded algebra map on the full special-fiber \(C_2\)-quotient, rather than a detector on the neutral intersection alone.

Choose \(\rho\in\Lambda\) with \(\ell(\rho)=1\). The neutral states \(h_m(\rho)\in A\) map to \(x^{[m]}\). Consequently

\[
\boxed{
(A_{a/q}/C_2(A_{a/q}))\otimes_R k
\twoheadrightarrow\Gamma_k(x)
\qquad(p\mid q).
}
\tag{14}
\]

In particular the full quotient is infinite-dimensional. The algebra \(\Gamma_k(x)\) also has independent algebra indecomposables \(x^{[p^r]}\) at every height. Since finite ordinary strong generation would make the full \(C_2\)-quotient a finitely generated commutative algebra, (14) excludes finite ordinary strong generation of this order.

Combining (14) with the actual tame construction gives the exact classification within the rational rounded family:

\[
\boxed{
A_{a/q}/C_2(A_{a/q})\text{ is finite over }R
\iff p\nmid q,
\qquad \gcd(a,q)=1.
}
\tag{15}
\]

Every model in (15) is inclusion-maximal. For \(q>1\), both the tame and wild models have uniform dual conductor one. Thus rationality of the slope, maximality, and a uniform pairing conductor do not by themselves select the cofinite side.

## A finite seed set can fix the wild slope

Choose an integral basis

\[
\rho,\kappa_2,\ldots,\kappa_d
\quad\text{of }\Lambda,
\qquad
\ell(\rho)=1,\quad\ell(\kappa_i)=0.
\tag{16}
\]

For a prescribed reduced wild slope \(a/q\), put the following actual states in a finite seed set:

\[
\pi^a e^{q\rho},\quad \pi^{-a}e^{-q\rho},
\qquad e^{\kappa_i},\ e^{-\kappa_i}\quad(2\le i\le d),
\qquad \omega.
\tag{17}
\]

They all belong to \(A_{a/q}\). Add finitely many generic strong generators after multiplying them by sufficiently large nonnegative powers of \(\pi\) to enter that order. Their full mode and coordinate hull \(H\) is then a legitimate normalized finite-seed full-generic-fiber hull, with \(H\subseteq A_{a/q}\).

Consider any rounded order associated with an arbitrary real additive functional \(\mu:\Lambda\to\mathbb R\):

\[
A_\mu=\bigoplus_\gamma\pi^{\lceil\mu(\gamma)\rceil}L_\gamma.
\tag{18}
\]

If \(H\subseteq A_\mu\), the first pair in (17) imposes

\[
\lceil\mu(q\rho)\rceil\le a,
\qquad
\lceil-\mu(q\rho)\rceil\le-a.
\tag{19}
\]

Since the bounds are integers, these inequalities are equivalent to \(\mu(q\rho)\le a\) and \(\mu(q\rho)\ge a\). Thus \(\mu(\rho)=a/q\). The remaining opposite pairs similarly force \(\mu(\kappa_i)=0\). They determine the functional on the basis (16), proving

\[
\boxed{
H\subseteq A_\mu
\quad\Longrightarrow\quad
\mu=(a/q)\ell,
\quad A_\mu=A_{a/q}.
}
\tag{20}
\]

This pins all additive-functional rounded competitors, not only the one-parameter family initially used in (2). The same finite seeds therefore cannot be retained while moving to a different tame rational rounded model.

## Exact selection when the full neutral lattice is retained

The companion [neutral Fock classification](neutral-fock-order-classification.md) and [charge envelope](charge-envelope-normalization.md) give a stronger conclusion within a precisely specified competitor class. Suppose \(B\) is any normalized graded coordinate order above the finite hull \(H\) and also contains the full neutral lattice \(\mathcal S\). The classification makes it a scalar charge order, and the envelope theorem supplies a real additive functional \(\mu\) with

\[
B\subseteq A_\mu.
\tag{21}
\]

Since \(H\subseteq B\), the finite pinning argument (19)–(20) forces \(\mu=(a/q)\ell\). Therefore

\[
\boxed{H\subseteq B,\quad \mathcal S\subseteq B
\quad\Longrightarrow\quad B\subseteq A_{a/q}.}
\tag{22}
\]

Thus \(A_{a/q}\) is the **largest** competitor in this neutral-lattice-preserving class, not merely an inclusion-maximal member. It uniquely maximizes the grade-index sequence in that class: every strict competing inclusion has a smaller index in at least one grade. For \(p\mid q\), this exact restricted global selection therefore chooses the noncofinite model (14).

The extra condition \(\mathcal S\subseteq B\) is essential to the stated conclusion. The argument does not infer it from the finitely many seeds in (17).

## Scope for global selection

The new arithmetic result is (15), together with the literal finite constraint (20). It blocks a direct extension of the tame approximation argument when the original finite seed hull forces a denominator divisible by the residue prime. Any cofinite improvement above that hull would have to use a different lattice construction.

No result here says that every normalized coordinate order above \(H\) contains the full neutral symmetric-function lattice. The finite Cartan and exponential seeds in (17) do not by themselves establish that containment. Consequently the exact restricted selection (22) is not yet a counterexample to maximizing the grade-index sequence over **all** normalized coordinate orders above \(H\). The outstanding question is whether a competitor with a different neutral lattice improves that sequence, or whether actual multiplication forces all globally optimal competitors into the rigid class controlled by (22).
