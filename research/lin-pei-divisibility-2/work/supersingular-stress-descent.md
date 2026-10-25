# Supersingular descent for the stress residue

Research date: 2026-10-25. Status: a finite-thickness geometric divisibility theorem and a precise sufficient input for an actual filtered conformal-block construction. No universal construction of that input is proved.

The [selected CM residue](stress-cm-local-obstruction.md) asks whether the integral stress value \(\mathcal F_a(E,\eta)\) lies in \(c_4(E,\eta)\mathcal O\). Pointwise integrality does not answer this. A section on the full supersingular deformation stack has a stronger property: every regular section of Hodge weight four is divisible by \(c_4\), including modulo \(4\) and modulo \(3\). Thus a filtered replacement preserving the selected CM residue at those exact thicknesses would prove the required divisibility. The unchanged rational stress section generally cannot be that replacement.

## Full deformation neighborhood

Let \(k\) be an algebraically closed field of characteristic \(p\in\{2,3\}\), let \(W=W(k)\), and let \(\widehat{\mathcal M}_{\mathrm{ss},W}\) be the formal completion of the elliptic moduli stack at its supersingular point. Write \(\lambda\) for the Hodge line bundle. A versal deformation has coordinate ring \(W[[t]]\), with the full supersingular automorphism group acting on its marked deformation functor. Convenient charts are

\[
\begin{array}{c|c|c|c}
p&\text{curve}&c_4&\Delta\\ \hline
2&y^2+txy+y=x^3&t^4-24t&t^3-27\\
3&y^2=x^3+tx^2-x&16(t^2+3)&16(t^2+4).
\end{array}
\tag{1}
\]

Each displayed discriminant is a unit in the corresponding formal ring. These parameters give nonzero first-order deformations: in characteristic two the first-order \(a_1\)-change cannot be removed by an infinitesimal Weierstrass coordinate change; in characteristic three, after retaining \(a_1=0\), the same holds for the \(a_2\)-change. Since elliptic deformation space is smooth of dimension one, they are versal coordinates.

The full automorphism group has order \(24\) at two and \(12\) at three. Its kernel on the generic deformation is \(\{\pm1\}\), since a generic elliptic curve has precisely those automorphisms. The effective group \(G\) on the deformation parameter therefore has order \(12\) and \(6\), respectively. The automorphism groups and wild quotient structure are described in [Kobin–Zureick-Brown, Propositions 2.6 and 2.9](https://arxiv.org/html/2510.08821#S2.SS4). The central kernel acts trivially on \(\lambda^4\).

Reducing (1) modulo \(p\) gives

\[
\begin{array}{c|c|c|c}
p&\overline c_4&\overline j&\operatorname{ord}_t(\overline j)\\ \hline
2&t^4&\displaystyle\frac{t^{12}}{1+t^3}&12\\[4pt]
3&t^2&\displaystyle\frac{t^6}{1+t^2}&6.
\end{array}
\tag{2}
\]

Both \(\overline j\)-derivatives are nonzero. Thus the complete local field extension \(k((t))/k((j))\) is separable, of degree \(12\) or \(6\), respectively. The effective group has that order and fixes \(j\), so the fixed-field theorem gives

\[
k((t))^G=k((j)),
\qquad k[[t]]^G=k[[j]].
\tag{3}
\]

This uses the actual wild action on the whole neighborhood; the order of the stabilizer on the closed fiber alone would not determine (3).

## Weight-four divisibility

**Local theorem.** For every integer \(r\ge1\), with \(W_r=W/p^rW\),

\[
\boxed{
H^0\!\left(\widehat{\mathcal M}_{\mathrm{ss},W_r},\lambda^4\right)
=c_4\,W_r[[j]].
}
\tag{4}
\]

For \(r=1\), pull back a regular equivariant section \(f\) to \(k[[t]]\) and trivialize the Hodge line by the invariant differential of (1). Since \(f\) and \(c_4\) have the same weight, their ratio is an invariant rational function. By (3),

\[
f/c_4\in k((j)).
\]

Put \(s=\operatorname{ord}_t(c_4)\), so \(s=4\) at two and \(s=2\) at three. Equation (2) gives \(\operatorname{ord}_t(j)=3s\). Regularity of \(f\) therefore implies

\[
0\le\operatorname{ord}_t(f)
=s+3s\operatorname{ord}_j(f/c_4),
\]

and the integral-valued last order must be nonnegative. Consequently \(f=c_4g(j)\) for \(g\in k[[j]]\). Conversely, every such expression is regular and equivariant. This proves the special-fiber case directly, without reconstructing a wild stack from its graded modular-form ring. It agrees with the Hasse identities \(c_4=H^4\) at two and \(c_4=H^2\) at three.

Now suppose (4) holds modulo \(p^{r-1}\), and take a section \(f\) modulo \(p^r\). Modulo \(p\), write \(\overline f=\overline c_4g_0(j)\). Lift the coefficients of \(g_0\) to \(W_r\). The expression \(c_4\widetilde g_0(j)\) is a genuine equivariant section on the entire neighborhood, so

\[
f-c_4\widetilde g_0(j)=p h
\]

for a regular section on the versal chart modulo \(p^{r-1}\). Equivariance of the left side implies equivariance of \(h\) modulo \(p^{r-1}\); this follows by dividing the equivariance equality by \(p\) in the free chart module. The induction hypothesis gives \(h=c_4g_1(j)\), and hence

\[
f=c_4\bigl(\widetilde g_0(j)+pg_1(j)\bigr).
\]

The expression is unique. Indeed, \(\overline c_4\ne0\) in \(k[[t]]\), and \(k[[j]]\hookrightarrow k[[t]]\), so multiplication by \(c_4\) and substitution of \(j(t)\) remain injective modulo \(p^r\) by induction. This proves (4). In particular, no averaging by the order of the wild group has been used.

## Exact thickness of the required input

Let \((E,\eta)\) be a good-reduction CM lift with \(j(E)=1728\), over a complete DVR \(\mathcal O\) with residue characteristic \(p\), and put \(\kappa=c_4(E,\eta)\). After extending the residue field if necessary, this lift gives a map \(\operatorname{Spf}\mathcal O\to\widehat{\mathcal M}_{\mathrm{ss},W}\). The [previous local calculation](stress-cm-local-obstruction.md#good-reduction-cm-residue) gives

\[
\kappa\mathcal O=
\begin{cases}
4\mathcal O,&p=2,\\
3\mathcal O,&p=3.
\end{cases}
\tag{5}
\]

These equalities of ideals retain ramification: if \(w(p)=e\), the lengths are \(2e\) and \(e\). They are not replacements of the target by reduction modulo the residue field.

The following is a sufficient physical input. Construct, from the actual VOA, a regular section

\[
\sigma_{V,p}\in
H^0\!\left(\widehat{\mathcal M}_{\mathrm{ss},W_{r_p}},\lambda^4\right),
\qquad r_2=2,\quad r_3=1,
\tag{6}
\]

whose pullback to the CM lift agrees with the selected stress value modulo \(\kappa\):

\[
\sigma_{V,p}(E,\eta)
\equiv\mathcal F_a(E,\eta)\pmod{\kappa\mathcal O}.
\tag{7}
\]

Then (4)–(5) force the left side of (7) to vanish. Thus

\[
\Theta_{p,\eta}(V)=0,
\qquad
4\mid nP(0)\text{ at }2,
\qquad 3\mid nP(0)\text{ at }3.
\tag{8}
\]

This specifies a residue-preserving filtered or renormalized section, not an assumption that the original square-bracket state is integral. No construction of \(\sigma_{V,p}\) or of the comparison (7) is presently supplied. Abstractly, the residue match already contains the missing arithmetic information; the role of the theorem is to identify a geometric source from which an actual construction would force its vanishing.

At two, a matching section only modulo \(2\) yields \(\mathcal F_a(E,\eta)\in2\mathcal O\). The remaining class is

\[
\frac{\mathcal F_a(E,\eta)}2\bmod2\mathcal O
\quad\in\mathcal O/2\mathcal O.
\tag{9}
\]

It vanishes precisely when the match can hold at the required thickness \(4\). Geometric sections themselves lift by (4); maintaining the CM residue match is the extra obstruction. Thus characteristic-two Hasse or Cartier information alone does not retain the second dyadic bit.

## Why the original rational section cannot be used

The known stress trace is

\[
F_a=c_4Q_P(j),
\qquad
60Q_P\in\mathbb Z[j],
\qquad
[j^n](60Q_P)=n(60n+11).
\tag{10}
\]

Suppose this unchanged rational section extends regularly over \(W[[t]]\). Let \(a_p=v_p(60)\), equal to \(2\) at two and \(1\) at three. Then

\[
c_4(60Q_P)(j)\in p^{a_p}W[[t]].
\]

Since \(\overline c_4\ne0\) in the domain \(k[[t]]\), multiplication by \(c_4\) is saturated with respect to every power of \(p\). Moreover the substitution \(k[j]\to k[[t]]\) is injective by (2). Successive reduction modulo \(p\) therefore forces every coefficient of \(60Q_P\) to be divisible by \(p^{a_p}\). Its leading coefficient in (10) implies the necessary conditions

\[
4\mid n\quad\text{at }2,
\qquad 3\mid n\quad\text{at }3.
\tag{11}
\]

Consequently, whenever \(12\nmid n\), the unchanged stress section cannot extend at at least one of the required primes, even if the actual VOA satisfies Lin–Pei. This is a local obstruction on the full supersingular deformation neighborhood, not just a failure of a Fourier coefficient at the cusp. Any application of (6) must explain its replacement and prove the residue comparison (7).

## Stabilizer and Cartier scope

The full supersingular stabilizer is different from the order-four automorphism of the characteristic-zero CM curve. In characteristic two, its tame \(C_3\) acts nontrivially on the weight-four fiber, forcing an equivariant fiber value to vanish; the tame action still permits a first-order term in the deformation parameter. In characteristic three, the weight-four fiber character is trivial, so the fiber representation alone forces no zero. The full neighborhood calculation (4) supplies orders four and two in the respective Hasse parameters.

Enhanced special-fiber automorphisms also need not preserve the chosen CM thickening. In the characteristic-two chart, a CM lift has

\[
t^3=18\pm6\sqrt3,
\qquad v_2(t)=\frac12.
\]

The tame operation \(t\mapsto\zeta_3t\) changes it by valuation \(1/2\), so it does not fix that lift even modulo \(2\). Its action must be retained on the full deformation neighborhood rather than assumed to act on \(\mathcal O/(c_4)\) of the fixed lift.

There is a relevant new geometric carrier in [Griffin, *Conformal blocks for modular vertex algebras*, §§5.3, 6.4 and 8.5](https://arxiv.org/html/2609.38376). The construction works over algebraically closed fields and requires a full compatible \(\operatorname{Aut}\mathcal O\)-action as input; the paper explicitly distinguishes this from the VOA structure alone in positive characteristic. It constructs an all-order PD stratification on the vertex-algebra sheaf along a curve. This is relative curve-direction Frobenius data, rather than a connection in the supersingular moduli parameter. Multiplication by an arbitrary base scalar preserves that relative stratification. The theorem therefore does not provide a scalar weight-four replacement with (7), or a mixed-characteristic lift modulo \(4\).

A usable continuation would construct the actual filtered insertion and trace comparison on this full stack at the finite thickness in (6). Retaining only ordinary Ward derivatives, the closed-fiber stabilizer, or relative curve-direction Cartier descent omits that input.
