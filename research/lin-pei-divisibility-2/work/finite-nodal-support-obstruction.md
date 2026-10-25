# Finite nodal support and the stress pole

Author derivation, 2026-10-25, continuing from `0049917`. The [entry](../ENTRY.md) was reread in full. The earlier [pole theorem](stress-pole-cancellation.md) excludes a universal rational recipe for the three trace moments. This note extends that conclusion to every rational nodal recipe supported at finitely many fixed nonnegative integer highest weights. Adding finitely many such evaluation points cannot give a uniform all-weight correction through \(Q^2\). The full arbitrary moment space, target-dependent arithmetic choices and complementary-state corrections remain open.

The new input is a linear-independence theorem for the singular Zhu evaluations. Its proof uses all powers of the logarithm in their asymptotic expansion, rather than only the first logarithmic term of the ratio at highest weights two and one. No additional VOA-family calculation is used.

## The singular polynomial

Retain the first vacuum singularity and its normalized Zhu polynomial from the pole theorem:

\[
c_s=13-2s-18/s,\qquad b_s=2(s-1),
\]
\[
P_s(h)=\prod_{t=1}^{s-1}
\left(h-\frac{(t-1)(3(t+1)-2s)}{4s}\right).
\tag{1}
\]

We take \(s\to\infty\) through \(s\equiv5\pmod9\). The same argument works through \(s\equiv8\pmod9\). Every such center has \(c_s/24\in\mathbb Z_3^\times\), the first Gram zero is simple, and \(P_s(1)\ne0\).

For each fixed positive integer \(h\), put

\[
R_h(s)=\frac{P_s(h)}{P_s(1)},
\qquad
\varepsilon_h(s)=
\frac{s+3(2h-1)-\sqrt{s^2+6s(2h-1)+9}}3.
\tag{2}
\]

The square root is positive for large positive real \(s\). Its Taylor expansion at infinity gives

\[
\varepsilon_h(s)=\frac{\lambda_h}{s}+O(s^{-2}),
\qquad \lambda_h=6h(h-1).
\tag{3}
\]

In fact \(\varepsilon_h\) is analytic in \(s^{-1}\) near zero, with zero constant coefficient. For \(h=1\), it vanishes identically and \(R_1=1\).

The two roots of the quadratic equation defining a factor of \(P_s(h)\), considered as a polynomial in \(t\), are

\[
1-2h+\varepsilon_h,
\qquad 2s/3+2h-1-\varepsilon_h.
\]

Consequently the exact finite product is

\[
R_h(s)=
\prod_{t=1}^{s-1}
\frac{t+2h-1-\varepsilon_h}{t+1}
\prod_{t=1}^{s-1}
\frac{t-(2s/3+2h-1-\varepsilon_h)}{t-(2s/3+1)}.
\tag{4}
\]

For sufficiently large \(s\), the gamma recurrence and reflection identity turn this into

\[
\begin{aligned}
R_h(s)={}&
\frac{\Gamma(s+2h-1-\varepsilon_h)}
{\Gamma(s+1)\Gamma(2h-\varepsilon_h)}
\frac{\Gamma(s/3-2h+1+\varepsilon_h)}
{\Gamma(s/3-1)}\\
&\quad\cdot
\frac{\Gamma(2s/3+2h-1-\varepsilon_h)}
{\Gamma(2s/3+1)}
\frac{\sin\pi(2s/3+2h-1-\varepsilon_h)}
{\sin\pi(2s/3+1)}.
\end{aligned}
\tag{5}
\]

The identities used here are the standard [gamma recurrence and reflection formulas](https://dlmf.nist.gov/5.5). On the selected progression, the last ratio is exactly

\[
\cos(\pi\varepsilon_h)
-\frac1{\sqrt3}\sin(\pi\varepsilon_h).
\tag{6}
\]

This is a power series in \(s^{-1}\) with constant coefficient one. In particular it introduces no further logarithm.

## The highest logarithmic coefficient

Define

\[
d_h=2h-2,\qquad
C_h=\frac{2^{2h-2}}{(2h-1)!}.
\tag{7}
\]

The [gamma-ratio expansion](https://dlmf.nist.gov/5.11#iii), or the logarithmic Stirling expansion applied directly to the three large arguments in (5), gives

\[
\boxed{
R_h(s)\sim C_hs^{d_h}
\exp\bigl(-\varepsilon_h(s)\log s\bigr)
A_h(s^{-1}),\qquad A_h(0)=1.
}
\tag{8}
\]

Here \(A_h\) denotes a full formal power-series asymptotic expansion with real coefficients; convergence is not asserted or needed. To justify the slowly varying shifts without adding a uniformity assumption, insert \(\varepsilon_h(s)=O(s^{-1})\) into the ordinary logarithmic Stirling formula at each actual positive large argument. At any fixed truncation order its remainder is bounded by a fixed inverse power of that argument. Expanding the logarithms and inverse powers then gives a finite power series in \(s^{-1}\). The only remaining \(\log s\) term is \(-\varepsilon_h(s)\log s\). The factor \(2^{-\varepsilon_h}/\Gamma(2h-\varepsilon_h)\) and (6) have ordinary analytic expansions at \(s^{-1}=0\).

Thus, equivalently, there are polynomials \(q_{h,k}(L)\) with

\[
R_h(s)\sim C_hs^{d_h}
\sum_{k\ge0}s^{-k}q_{h,k}(\log s),
\]
\[
\boxed{
\deg q_{h,k}\le k,\qquad
[L^k]q_{h,k}(L)=\frac{(-\lambda_h)^k}{k!}.
}
\tag{9}
\]

Indeed, a factor of \(\log s\) is accompanied by at least one factor of \(s^{-1}\) in the exponential. To obtain \(s^{-k}(\log s)^k\), all \(k\) factors must use the first term \(\lambda_h/s\) of (3), and the other factor must use \(A_h(0)=1\). Every other contribution has smaller logarithmic degree.

The expansions in (9) have the usual uniqueness along the specified progression. If a function vanishes there for all sufficiently large \(s\), its first nonzero polynomial coefficient in \(s^{-1}\) cannot survive: a nonzero polynomial in \(\log s\) dominates the next inverse-power remainder. This inductively makes every polynomial coefficient zero.

## Linear independence over rational functions

**Theorem.** For every finite set \(H\subset\mathbb Z_{>0}\), the sequences \(R_h(s)\), \(h\in H\), on \(s\equiv5\pmod9\) are linearly independent over \(\mathbb R(s)\). In particular, a relation

\[
\sum_{h\in H}a_h(s)R_h(s)=0
\tag{10}
\]

holding for every sufficiently large \(s\) in that progression, with rational functions \(a_h\), forces every \(a_h=0\).

**Proof.** Suppose some coefficient is nonzero. Write its Laurent leading term as \(a_h(s)=\alpha_hs^{r_h}(1+O(s^{-1}))\), with \(\alpha_h\ne0\) and \(r_h\in\mathbb Z\). Let

\[
M=\max_h(r_h+d_h),\qquad
J=\{h:r_h+d_h=M\}.
\]

For every \(k\ge0\), the coefficient of \(s^{M-k}(\log s)^k\) in (10) is exactly

\[
\frac1{k!}\sum_{h\in J}\alpha_h C_h(-\lambda_h)^k.
\tag{11}
\]

A subleading Laurent term from a coefficient in \(J\) uses at least one inverse power before expanding (9), so its logarithmic degree is at most \(k-1\). The same is true of any term outside \(J\). Hence neither contributes to (11).

Uniqueness of the expansion makes (11) zero for all \(k\). The values \(\lambda_h=6h(h-1)\) are pairwise distinct for positive integer \(h\). Taking \(k=0,\ldots,|J|-1\) gives an invertible Vandermonde matrix, so \(\alpha_hC_h=0\) for every \(h\in J\). This contradicts their nonzero leading coefficients. \(\square\)

In particular, no nonzero finite rational combination

\[
\sum_{h\in H}a_h(c_s)P_s(h)
\tag{12}
\]

can vanish at every sufficiently large selected center: substitution of the nonconstant rational function \(c_s\) embeds \(\mathbb Q(c)\) into \(\mathbb Q(s)\), and division by \(P_s(1)\) reduces (12) to the theorem. This is stronger than nonrationality of the single ratio at \(h=2\).

## Consequence for finite nodal moment recipes

Use the complete rational two-jet parametrization from [the stress moment calculation](stress-trace-two-jet.md#the-full-rational-nodal-freedom):

\[
\phi_1=\mu\circ P-\mu(1)\mathcal P_0,
\qquad
\phi_2=(\mathcal E-\mathcal P_0)
+\mu\circ(\mathcal F-P)+\lambda\circ P,
\quad\lambda(1)=0.
\tag{13}
\]

Assume \(\mu_c\) and \(\lambda_c\) are supported at a fixed finite set of nonnegative integers, with coefficients in \(\mathbb Q(c)\):

\[
\mu_c=\sum_h a_h(c)\operatorname{ev}_h,
\qquad
\lambda_c=\sum_h b_h(c)\operatorname{ev}_h.
\tag{14}
\]

The set may include zero and may be enlarged to include one. No positivity or integrality of the rational coefficients is assumed. Require the recipe to be defined at every \(c=24n\), \(3\nmid n\), and to satisfy the necessary integral norm condition in every state grade through \(Q^2\).

**Corollary.** No pair (14) has this uniform property.

**Proof.** Discard the finitely many singular centers at poles of the coefficients. On the singular state \(z_s\), the first coefficient is

\[
\phi_1(z_s)=\sum_{h>0}a_h(c_s)P_s(h).
\]

The rank-one Gram-pole argument in the preceding note forces this expression to vanish at every remaining center: otherwise its nonzero norm residue violates integrality at positive integers \(n\) sufficiently \(3\)-adically close to \(c_s/24\). Linear independence therefore gives \(a_h=0\) for every \(h>0\). Thus \(\mu=a_0\operatorname{ev}_0\) and \(\phi_1=0\).

Since \(\mathcal F_0=\mathcal P_1\), the second coefficient becomes

\[
\phi_2=\mathcal E-\mathcal P_0
+a_0(\mathcal P_1-\mathcal P_0)
+\sum_h b_h\mathcal P_h.
\tag{15}
\]

The singular state satisfies \(\mathcal E(z_s)=0\). A second application of the pole argument and linear independence forces

\[
b_h=-a_0\,\mathbf1_{h=1}\quad(h>0).
\]

The normalization \(\lambda(1)=0\) gives \(b_0=a_0\). Thus all extra moment terms in (15) cancel and \(\phi_2=\mathcal E-\mathcal P_0\). Its value on \(\omega\) is two; the representing vector has norm

\[
\frac8c=\frac1{3n},
\]

which violates the same necessary norm condition for every \(3\nmid n\). \(\square\)

This excludes every recipe factoring through a fixed semisimple nodal polynomial quotient whose spectrum consists of finitely many nonnegative integers, with rational dependence on the central charge. The failure can occur at a state weight depending on the recipe; no universal finite bound is asserted.

The statement does not exclude moment support growing with the state horizon, arbitrary functionals on \(F[x]\), derivative evaluations, evaluation points depending on \(c\), nonrational arithmetic choices at individual target charges, or complementary-state corrections. It supplies a reason to pursue those larger spaces together with the actual lattice condition, rather than enlarge the fixed trace recipe by finitely many integer evaluation points.

The separate [bounded-measure calculation](nodal-mahler-measure.md#consequence-for-rational-moment-proposals) excludes every nonzero finite combination of positive-order evaluation derivatives at points of \(\mathbb Z_3\), for each fixed target. That conclusion uses actual divided-coordinate states and boundedness, not the asymptotic independence theorem above. General bounded measures and the [actual character-extension criterion](nodal-functional-extension.md) remain available.

## A moving point separates pole cancellation from descent

There is a concrete reason not to extend the theorem to arbitrary moving support. Over \(\mathbb Z_3\), the polynomial

\[
16h^2+2(c-5)h+c
\tag{16}
\]

has, for every \(c\in3\mathbb Z_3\), a unique root \(h_0(c)\equiv0\pmod3\). Hensel's lemma applies because its derivative there is a unit. At the selected centers (1), its two rational roots are

\[
\frac{s-2}{4},\qquad \frac{9-2s}{4s}.
\]

Since \(s\equiv2\pmod3\), the first is \(h_0(c_s)\). It is also exactly the \(t=s-1\) root of \(P_s\). Thus the moving evaluation \(\operatorname{ev}_{h_0(c)}\) annihilates every selected first singular polynomial, although no fixed positive integer evaluation has that property.

For \(c=24n\), \(3\nmid n\), equation (16) gives \(v_3(h_0)=1\). Consider the tempting rational stress solution over the completed coefficient field

\[
\phi_1=0,\qquad
\phi_2=\mathcal E-\mathcal P_0
-\frac2{h_0}(\mathcal P_{h_0}-\mathcal P_0).
\tag{17}
\]

Its value on \(\omega\) is zero, and its singular-vector value vanishes at every center in (1). Nevertheless it fails an actual integral state test.

At three the negative coordinate flow of \(L_{-2}\) is integral: its coordinate series is \(z(1-2t z^{-2})^{1/2}\), whose coefficients have only powers of two in their denominators. The standing coordinate-stable model therefore contains the divided state

\[
w_3=\frac{L_{-2}^3\mathbf1}{6}.
\]

The exact highest-line and vacuum-descendant formulas give

\[
P_{w_3}(h)=\frac{h(h+2)(h+4)}6,
\qquad
\mathcal E(w_3)=8+\frac{3c}{2}.
\tag{18}
\]

For the second identity, commute \(L_4\) through \(L_{-2}^3\mathbf1\): its coefficient of \(\omega\) is \(48+9c\), before division by six. Hence (17) has

\[
\phi_2(w_3)=8+\frac{3c}{2}
-\frac{(h_0+2)(h_0+4)}3.
\tag{19}
\]

The last numerator is a unit at three, while the other terms are integral. Thus \(v_3(\phi_2(w_3))=-1\). Since \(v_3(\nu)=-1\), the proposed correction has pairing \(-\nu\phi_2(w_3)\) of valuation \(-2\), contradicting the necessary integrality on \(A\subseteq\pi(A+C)\).

This is a failure of the particular moving-point candidate, not of the remaining moment space. It shows concretely that canceling all first singular values in the infinite family (1), even while fixing the conformal component, does not imply actual lattice descent.
