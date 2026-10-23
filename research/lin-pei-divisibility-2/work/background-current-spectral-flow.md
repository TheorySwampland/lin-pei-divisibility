# Background current and spectral flow

**Continuation update, 2026-10-24.** The [socle-bosonization argument](socle-bosonization.md), combined with the established spectral-flow obstruction, now proves [CFT type of every standing holomorphic completion and its étale subextension](holomorphic-completion-cft.md). This supersedes the completion-vacuum gap mentioned below. The earlier calculations retain their stated scope; the new author proof has not received independent review, and Lin–Pei divisibility remains unresolved.

Research date: 2026-10-23. This note gives a conditional obstruction for the holomorphic completion in [the completion reduction](adjoint-core-sewing.md). It does not prove that the required current can always be chosen. The entry was read in full; no CFT-type theorem is used in the obstruction below. The calculations and the charge-growth argument are author deductions, with precise construction and modular-invariance inputs identified below.

## Conditional obstruction

Let \(H=\bigoplus_{n\geq0}H_n\) be a simple, rational, \(C_2\)-cofinite VOA whose only irreducible ordinary module is \(H\). No assumption \(H_0=\mathbb C1\) is made. Suppose that a vector \(u\in H_1\) satisfies

\[
L_1u=1,\qquad u_0u=0,\qquad u_1u=\kappa1,
\tag{1}
\]

where \(\kappa\in\mathbb C\). Nonnegative grading already gives \(L_ju=0\) for \(j\geq2\) and \(u_ju=0\) for \(j\geq2\). Put \(D=u_0\).

**Proposition.** Under (1), \(D\) cannot be semisimple with rational eigenvalues.

Thus the strengthened current hypothesis consisting of scalar self-OPE, scalar nonzero Virasoro anomaly, and rational semisimple charge is impossible in a nonnegative holomorphic \(C_2\)-cofinite VOA. The conclusion even permits \(\kappa=0\); nonzero level is unnecessary for this particular obstruction.

The proof produces finite-order twisted modules with a negative weight. It generally does not produce an untwisted ordinary module at an arbitrarily small flow parameter. Holomorphicity enters through twisted modular invariance, rather than through an unsupported identification of a twisted module with \(H\).

## Construction without primarity

Use modes \(Y(u,z)=\sum_{n\in\mathbb Z}u_nz^{-n-1}\). The commutator formula gives

\[
[u_m,u_n]=m\kappa\delta_{m+n,0}\operatorname{id}.
\tag{2}
\]

In particular, the nonnegative modes commute. All positive modes strictly lower the original weight. The relevant pseudoautomorphism is

\[
\Delta_t(z)=z^{tD}\exp\!\left(\sum_{n\geq1}
\frac{(-1)^{n-1}t}{n}u_nz^{-n}\right).
\tag{3}
\]

For a fixed vector, the exponential of positive modes is a finite sum. If \(tD\) is semisimple with spectrum in \(r^{-1}\mathbb Z\), (3) has finite Laurent-polynomial values in \(z^{1/r}\), and

\[
Y_t(v,z)=Y_H(\Delta_t(z)v,z)
\tag{4}
\]

is a finite-order twisted weak module. With the convention in Li's Proposition 3.16, its automorphism is \(g_t=\exp(-2\pi i tD)\); replacing the convention by the inverse changes none of the argument.

The source supporting this nonprimary use is [Li, *Twisted modules and pseudo-endomorphisms*, Proposition 3.19, Corollary 3.20 and Propositions 3.15–3.16](https://arxiv.org/pdf/1004.0864). Those results use commuting nonnegative modes and local finiteness, with the appropriate spectral condition for Laurent or fractional Laurent values. They do not require \(L_1u=0\). The introductory review of the older construction does impose primarity, so citing only that review would miss the needed generality.

Indeed, the exponent in (3) is the logarithmic pseudoderivation \(X_{tu,\log z}\). Its exponential is defined because \(D\) is locally finite and the remaining commuting summands lower weight. Its inverse is \(\Delta_{-t}\). A subspace stable under every coefficient of (4) is stable under the original fields by applying that inverse, and conversely. Thus the twist of the simple adjoint module is irreducible as a twisted weak module.

Skew symmetry gives

\[
D\omega=0,\qquad u_1\omega=u,\qquad u_2\omega=-1,
\qquad u_j\omega=0\quad(j\geq3).
\tag{5}
\]

Consequently \(g_t\) fixes \(\omega\), so it is a VOA automorphism despite the current not being primary. Applying (3) twice to \(\omega\), with the second application contributing \(u_1u=\kappa1\), gives

\[
\Delta_t(z)\omega
=\omega+t z^{-1}u+\frac{t+\kappa t^2}{2}z^{-2}1.
\tag{6}
\]

Therefore the conformal grading on (4) is

\[
L_0^{(t)}=L_0+tD+E_t\operatorname{id},
\qquad E_t=\frac{t+\kappa t^2}{2}.
\tag{7}
\]

The original vacuum vector remains a nonzero vector of the underlying module and has new conformal weight exactly \(E_t\). It need not remain a module vacuum or a lowest-weight vector.

## Charge bound and ordinary grading

The passage from a twisted weak module to an ordinary twisted module needs a proof; it is not supplied by the formal expression (3).

Assume now that \(D\) is semisimple with rational eigenvalues. Since \(D\) is a derivation commuting with \(L_0\), \(C_2(H)\) is \(D\)-stable. Choose a finite set \(X\) of simultaneous homogeneous \(D\)-eigenvectors lifting a basis of \(H/C_2(H)\), and write

\[
Dx=q_xx,\qquad Q=\max_{x\in X}|q_x|.
\tag{8}
\]

[Li, *Abelianizing vertex algebras*, Theorem 4.7](https://arxiv.org/pdf/math/0409140#page=21), applies to every lower-truncated integer-graded vertex algebra, including the present non-CFT situation. It says that \(H\) is spanned by

\[
x^1_{-n_1}\cdots x^r_{-n_r}1,
\qquad n_1>\cdots>n_r\geq1,
\qquad x^i\in X.
\tag{9}
\]

Every nonzero vector in (9) has old weight and charge

\[
n=\sum_{i=1}^r(\operatorname{wt}(x^i)+n_i-1)
\geq\frac{r(r-1)}2,
\qquad q=\sum_{i=1}^r q_{x^i}.
\tag{10}
\]

It follows that every \(D\)-eigenvalue on \(H_n\) obeys

\[
|q|\leq \frac Q2\bigl(1+\sqrt{1+8n}\bigr).
\tag{11}
\]

The zero-weight generators cause no problem: strict decrease of the mode indices is precisely what bounds their possible number at a fixed weight. In addition, all charges are integer sums of the finitely many rational numbers \(q_x\). Hence there is one positive integer \(N\) such that

\[
\operatorname{Spec}(D)\subset N^{-1}\mathbb Z.
\tag{12}
\]

For any rational \(t\), choose \(r\) so that \(t\operatorname{Spec}(D)\subset r^{-1}\mathbb Z\). On \(H_n\), (7) has eigenvalues \(n+tq+E_t\). Equation (11) gives

\[
\operatorname{Re}(n+tq+E_t)
\geq n-\frac{|t|Q}{2}\bigl(1+\sqrt{1+8n}\bigr)+\operatorname{Re}E_t,
\tag{13}
\]

which tends to positive infinity with \(n\). Therefore these eigenvalues are bounded below in real part, and each eigenspace receives contributions from only finitely many of the original finite-dimensional grades. Their differences lie in \(r^{-1}\mathbb Z\). Since \(L_0\) and \(D\) commute and are semisimple, \(L_0^{(t)}\) is semisimple. Thus (4) is an irreducible ordinary finite-order twisted module for every rational \(t\), not merely for sufficiently small \(t\).

## Modular contradiction

[Möller, *Orbifold Vertex Operator Algebras and the Positivity Condition*, Theorem 2.1](https://arxiv.org/pdf/1803.03702#page=4), states that if \(H\) is holomorphic and \(C_2\)-cofinite and \(g\) has finite order, then the unique irreducible twisted module satisfies

\[
\rho(H(g))\geq\rho(H).
\tag{14}
\]

The paragraph preceding the theorem explicitly removes the CFT-type assumption. The definition of holomorphic used there is rationality with the adjoint module as the unique irreducible module. Here \(\rho(H)=0\). The same discussion records rationality of the twisted conformal weight, from Dong–Li–Mason twisted modular invariance.

Apply this to (4). Its vacuum-vector weight \(E_t\), being an eigenvalue of an ordinary finite-order twisted module, is rational and satisfies \(E_t\geq0\). Taking \(t=1\) first shows \(\kappa=2E_1-1\in\mathbb Q\). Then choose an integer \(m>\max(0,\kappa)\). At \(t=-1/m\),

\[
E_{-1/m}=\frac{\kappa-m}{2m^2}<0,
\tag{15}
\]

contradicting (14). This proves the proposition. Alternatively, the reality of all twisted weights already forces \(\kappa\) real, and sufficiently small negative rational \(t\) gives the contradiction.

For the more general anomaly \(L_1u=a1\), the same calculation gives \(E_t=(a t+\kappa t^2)/2\). Rationality at two rational parameters forces \(a,\kappa\in\mathbb Q\), and positivity for both signs of sufficiently small rational \(t\) forces \(a=0\). Thus any rational semisimple scalar-OPE current in such an \(H\) must be primary.

## Precise remaining gap

Local finiteness of \(D\) on the finite-dimensional grades is automatic and is insufficient. It provides a logarithmic pseudoautomorphism when \(D\) is not semisimple, rather than an ordinary finite-order twisted module. For nonzero \(t\), finite order of \(\exp(2\pi i tD)\) is equivalent to semisimplicity of \(D\) together with a uniform rational denominator for \(t\operatorname{Spec}(D)\): a nonzero Jordan nilpotent part cannot exponentiate to a finite-order operator in characteristic zero.

Even semisimplicity alone is insufficient: incommensurable charges need not exponentiate to a finite-order automorphism at any nonzero scalar parameter. No general theorem establishing rational charge from (1), rationality and \(C_2\)-cofiniteness has been proved in this note. A lattice-integrality theorem whose hypotheses include CFT type or strong regularity cannot be imported to fill that gap.

If only untwisted modules are admitted, one must require \(t\operatorname{Spec}(D)\subset\mathbb Z\). Those allowed parameters can form a discrete subgroup and need not include small nonzero values. The quadratic vacuum energy (7) can then remain nonnegative at all allowed parameters. Thus ordinary untwisted spectral flow alone does not supply the above general contradiction. Finite-order twists are essential to obtaining arbitrarily small rational parameters.

Finally, this calculation assumes that \(u_1u\) is a scalar multiple of \(1\). When \(u_1u=q\in H_0\) is nonconstant, the nonnegative current modes need not commute, and (3) is not justified by the cited Li theorem. The construction of a suitable rational semisimple scalar-level current, or a replacement accommodating the nonconstant \(H_0\)-valued level, is the unresolved bridge to the general holomorphic-completion problem.
