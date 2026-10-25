# Nodal Mahler measure

Author derivation, 2026-10-25, continuing from clean `0049917`. The [entry](../ENTRY.md) was reread in full. The actual divided negative-coordinate states supply the entire order of polynomials integer-valued on \(\mathbb Z_3\), at all state weights. Consequently the arbitrary nodal moments that pass even these necessary integral tests are bounded measures, with a fixed Dirac term at sewing degree two. This description also applies to the completed-character construction in [the functional extension theorem](nodal-functional-extension.md); its exact actual-lattice criterion can be stated using two bounded measures.

The inputs are the [rational two-jet formula](stress-trace-two-jet.md), [full negative coordinate action](saturated-virasoro-invariant.md), and [projected lattice duality](stress-projection-glue.md). This is not a finite weight scan, a VOA-family calculation, or a claim that the remaining lattice criterion always holds.

## The actual polynomial order

Work over the standing DVR \(S\) above three, with fraction field \(F\), completion \(\widehat S\), and completed fraction field \(\widehat F\). Retain

\[
c=24n,\qquad \kappa=12n,\qquad \nu=n/12,
\qquad 3\nmid n,\qquad \nu\kappa=n^2.
\tag{1}
\]

The coefficient completion contains \(\mathbb Z_3\). Write \(\mathcal W\) for the rational vacuum Virasoro summand, \(\pi\) for its orthogonal projection, and

\[
K=\pi(A+C),\qquad C=L\cap\nu^{-1}U,
\qquad A\subseteq L=L^\#\subseteq U=A^\#.
\tag{2}
\]

The positive-weight part is denoted by a subscript \(+\). The polynomial map \(P:\mathcal W\to F[x]\) is the ordinary highest-line Zhu polynomial. The actual negative coordinate flow supplies

\[
w_m=\frac{L_{-2}^{\,m}\mathbf1}{m!}\in A_{2m}\cap\mathcal W,
\qquad m\ge0.
\tag{3}
\]

Its polynomial is

\[
\boxed{
b_m(x):=P(w_m)(x)
=\frac{x(x+2)\cdots(x+2m-2)}{m!}
=(-2)^m\binom{-x/2}{m}.
}
\tag{4}
\]

For \(m=0\), the value is one. Define

\[
\mathscr D=\bigoplus_{m\ge0}S b_m
\subset F[x],\qquad
\mathscr D_+=\mathscr D\cap xF[x].
\tag{5}
\]

Then

\[
\boxed{
\mathscr D
=\{p\in F[x]:p(z)\in\widehat S\text{ for every }z\in\mathbb Z_3\},
\qquad \mathscr D_+\subseteq P(K_+).
}
\tag{6}
\]

Indeed, the binomial polynomials are integral on \(\mathbb Z_3\), and \(x\mapsto-x/2\) is a homeomorphism of that set. Conversely, apply the finite Newton expansion to \(q(t)=p(-2t)\). Its coefficients \(\Delta^m q(0)\) are integral because each is an integral linear combination of values at nonnegative integers. Those values lie in \(F\cap\widehat S=S\). Thus the coefficients in the basis (4) belong to \(S\). The last inclusion uses the actual states (3), not an asserted integral preservation of \(\pi\).

There is an explicit \(S\)-linear section

\[
\sigma:\mathscr D\longrightarrow A\cap\mathcal W,
\qquad \sigma(b_m)=w_m,
\qquad P\sigma=\operatorname{id}.
\tag{7}
\]

For a polynomial of degree \(d\), this section uses only the finite list \(w_0,\ldots,w_d\). No equality \(P(K)=\mathscr D\) is claimed.

## The exact trace on every divided state

Let \(\mathcal E\) be the vacuum level-two trace from the two-jet calculation. Then

\[
\boxed{
\mathcal E(w_0)=1,\qquad
\mathcal E(w_1)=2,\qquad
\mathcal E(w_m)=2^m+\kappa m2^{m-3}\quad(m\ge2).
}
\tag{8}
\]

Here is a uniform derivation. Put \(a=L_{-2}\) and \(k=2m-2\), with \(m\ge2\). In

\[
L_k e^{sa}\mathbf1
=e^{sa}\bigl(e^{-sa}L_k e^{sa}\bigr)\mathbf1,
\tag{9}
\]

the nested commutators lower the mode index by two. At the \((m-1)\)-st commutator, their coefficient at \(L_2\) before taking its final commutator is \(2^{m-3}m!\). Since \([L_2,a]=4L_0+\kappa\), the surviving vacuum term in the conjugated expression is

\[
\kappa m2^{m-3}s^{m-1}\mathbf1.
\]

The next commutator uses \([L_0,a]=2a\) and contributes \(2^m s^m\omega\). All later commutators vanish. Multiplication by \(e^{sa}\), followed by extraction of the coefficient of \(s^m\omega\), gives (8), using \(\mathcal E(w_m)\omega=L_{2m-2}w_m\).

Since \(b_m(2)=2^m\), define

\[
\beta=\nu(\mathcal E-\mathcal P_2)\pmod S.
\tag{10}
\]

Equations (1) and (8) imply

\[
\boxed{\beta\sigma=0.}
\tag{11}
\]

Thus the base rational block \(\mathcal E-\mathcal P_2\) passes the pairing test on every divided state (3), including every \(S\)-linear combination of them. This does not imply descent on \(K\); the previously established Gram obstruction already shows why these are different conditions.

## The descendant map preserves this order

Let \(\mathcal F(a)(x)\) denote the polynomial trace on the first descendant of a highest-weight module. On positive-weight states put

\[
D(a)(x)=\mathcal F(a)(x)-P_a(x)-P_a(1).
\tag{12}
\]

The constant is subtracted because \(\mathcal F_0=\mathcal P_1\). Thus \(D(a)\in xF[x]\). There is an exact identity for every \(m\ge1\):

\[
\boxed{
(\mathcal F-P)(w_m)(x)
=(2m-1)\bigl(b_m(x)-b_m(x-1)\bigr).
}
\tag{13}
\]

For a derivation, set

\[
p(s)=(1-2s)^{-x/2}=\sum_{m\ge0}b_m(x)s^m,
\qquad q(s)=\sum_{m\ge0}P_{L_1w_m}(x)s^m.
\]

The commutator \([L_1,L_{-2}]=3T\), followed by the Zhu identities, gives

\[
(1-2s)q'(s)-(x-1)q(s)=-6s p'(s),\qquad q(0)=0.
\]

Solving this formal differential equation gives

\[
q(s)=x p(s)\bigl(3-(1-2s)^{-1}-2(1-2s)^{1/2}\bigr).
\]

Hence

\[
\frac{2s p'(s)+q(s)}x
=2p(s)\bigl(1-(1-2s)^{1/2}\bigr).
\]

Apply \((2s\partial_s-1)/2\) and use the first-descendant formula from the two-jet note. The coefficient of \(s^m\) is precisely (13). All divisions by \(x\) here are cancellations of polynomial factors in characteristic zero, not divisions on a torsion module.

Translation by one preserves \(\mathscr D\), so (12)–(13) prove

\[
\boxed{D\sigma(\mathscr D_+)\subseteq\mathscr D_+.}
\tag{14}
\]

The constant in (13) equals \(b_m(1)\), agreeing with the stated specialization of \(\mathcal F\).

The preservation statement has a closed formula on every polynomial. Extend \(D\) by zero on the vacuum, and let \(\mathcal J=D\sigma\). Then

\[
\boxed{
\begin{aligned}
\mathcal Jp(x)={}&x p(x+2)-(x+1)p(x)\\
&-(x-1)p(x+1)+x p(x-1)-p(1)+p(0).
\end{aligned}
}
\tag{14a}
\]

To derive it, define the diagonal degree operator \(Nb_m=mb_m\). Equation (4) gives

\[
Np(x)=\frac x2\bigl(p(x+2)-p(x)\bigr).
\]

Thus (13)–(14) say \(\mathcal J=(1-\tau_{-1})(2N-1)-\operatorname{ev}_1+\operatorname{ev}_0\), where \(\tau_{-1}p(x)=p(x-1)\). Expanding proves (14a). Every multiplier in (14a) is bounded by one on \(\mathbb Z_3\), and all translations preserve \(\mathbb Z_3\). Hence \(\mathcal J\) extends to a continuous operator of norm at most one on \(C(\mathbb Z_3,\widehat S)\).

The source on the same section is also explicit before reduction modulo \(S\):

\[
\boxed{
\nu(\mathcal E-\mathcal P_2)\sigma(p)
=\frac{n^2}{8}\bigl(p(4)-p(2)+p(-2)-p(0)\bigr).
}
\tag{14b}
\]

It suffices to check the basis (4). For \(m\ge2\), the four evaluations on the right are \((m+1)2^m,2^m,0,0\), giving the value in (8). For \(m=0,1\), the right side is zero, again as required. Thus the section source is an integral mass-zero measure with four specified Dirac terms. Its boundedness does not require an asymptotic estimate or a conformal cutoff.

## The bounded measure interpretation

A bounded integral measure here means a continuous \(\widehat S\)-linear functional

\[
\eta:C(\mathbb Z_3,\widehat S)\longrightarrow\widehat S.
\tag{15}
\]

It has mass zero when \(\eta(1)=0\). The binomial basis gives the concrete identification

\[
\boxed{
\{\text{bounded integral measures}\}
\cong\prod_{m\ge0}\widehat S,
\qquad \eta\longmapsto\bigl(\eta(b_m)\bigr)_m.
}
\tag{16}
\]

Indeed, Mahler expansion gives each continuous function as a unique uniformly convergent series \(\sum a_m b_m\) with \(a_m\to0\), and its supremum norm is \(\sup_m|a_m|\). An arbitrary integral sequence \(z_m\) therefore defines \(\eta(\sum a_m b_m)=\sum a_m z_m\), and this converges. Conversely, integrality on every \(b_m\) is necessary. This is the only external analytic input: see Mahler's [original interpolation theorem](https://carmamaths.org/resources/mahler/docs/139.pdf) and [subsequent correction](https://carmamaths.org/resources/mahler/docs/145.pdf). The coefficient extension to \(\widehat S\) follows by the same finite-difference and uniform-convergence argument.

The completion is needed for moments, but does not enlarge the actual correction module. The canonical isomorphism

\[
F/S\cong\widehat F/\widehat S
\tag{17}
\]

lets us evaluate \(\eta(p)\bmod\widehat S\) for every finite polynomial \(p\in F[x]\). Grade-wise linking duality then supplies representatives in the original finite \(F\)-spaces. No common \(F\)-valued sequence of moment lifts is required.

More precisely, the completed-character lemma in the functional-extension note gives

\[
\operatorname{Hom}_S(F[x],F/S)
\cong\prod_{j\ge0}\widehat F.
\]

A character annihilates \(\mathscr D\) exactly when these completed moments define a bounded integral measure as in (16). On the positive polynomial ideal, the measure is uniquely normalized by adjoining mass zero. This is a condition on the full character on all scalar multiples of each polynomial, not just on its values at the monomials with scalar one.

## The actual two-measure criterion

For mass-zero bounded integral measures \(\eta_1,\eta_2\), define on positive rational states

\[
\boxed{
\ell_1=\eta_1\circ P\pmod S,
\qquad
\ell_2=\eta_1\circ D+\eta_2\circ P-\beta.
}
\tag{18}
\]

Set their vacuum values to zero. The universal polynomial identities give every rational stress equation through \(Q^2\), with \(h_0=0\), including every divided translation relation. By projected lattice duality, these functionals give actual completed \(H_I\)-corrections, supported in the vacuum summand, exactly when

\[
\boxed{
\eta_1(Pk)=0\pmod S,
\qquad
\eta_1(Dk)+\eta_2(Pk)=\beta(k)
\quad(k\in K_+).
}
\tag{19}
\]

Equations (11) and (14) show that (19) holds automatically for every \(k\in\sigma(\mathscr D_+)\). The remaining inputs are the full projected lattice, including projection glue from complementary Virasoro summands.

Conversely, every pair of polynomial characters in the functional-extension theorem that descends on \(K_+\) has the form (18). To see this, write its second coefficient as

\[
\chi_1D+\chi_2P-\nu\mathcal E.
\]

The first descent equation, tested on (7), says that \(\chi_1\) annihilates \(\mathscr D_+\). It therefore comes from an integral measure \(\eta_1\). By (14), \(\chi_1D\sigma=0\). The second descent equation and (8) then say that \(\chi_2-\nu\mathcal P_2\) annihilates \(\mathscr D_+\), giving \(\eta_2\). This proves that imposing boundedness loses no solution in that completed polynomial-character ansatz.

The exact criterion from the companion note consequently becomes

\[
\boxed{
\text{a pair in (18) descends}
\iff
\nu\mathcal E(v)\in S
\quad\text{for every }v\in K_+
\text{ with }P(v)=0,\ D(v)\in P(K_+).
}
\tag{20}
\]

This is a conditional construction on the actual lattices. It is not asserted that its right side always holds. Its sufficiency supplies the actual all-input stress correction through \(Q^2\) by linking duality, without assuming that \(\pi\) preserves \(A\), \(L\), \(I\), or \(C\). Necessity is for the stated polynomial-character construction with \(h_0=0\), not for the unrestricted six-input problem.

## A single-measure version

If \(h_1=0\), put \(\eta_1=0\). Then a bounded integral measure \(\eta\) solves the projected problem exactly when

\[
\eta(Pk)=\beta(k)\pmod S\qquad(k\in K_+).
\tag{21}
\]

Using the section (7), the extension criterion can be stated without an exact polynomial-zero requirement:

\[
\boxed{
\text{(21) has a bounded integral solution}
\iff
\beta(k)=0
\quad\text{whenever }k\in K_+\text{ and }P(k)\in\mathscr D_+.
}
\tag{22}
\]

For necessity, an integral measure is integral on \(\mathscr D\). For sufficiency, the prescribed functional \(P(k)+\mathscr D_+\mapsto\beta(k)\) is well defined on \((P(K_+)+\mathscr D_+)/\mathscr D_+\). Extend it to \(xF[x]/\mathscr D_+\) using the injectivity of \(F/S\). The resulting character annihilates \(\mathscr D_+\), so (16)–(17) turn it into the required bounded measure.

Equivalently, subtract \(\sigma(Pk)\) whenever \(P(k)\in\mathscr D_+\). The result is an actual element of \(K_+\cap\ker P\), and (11) leaves \(\beta\) unchanged. Thus a failed test in (22) gives a finite actual projected-lattice detector, not merely a nonintegral value on an auxiliary order.

## Consequence for rational moment proposals

Normalize the rational moments in the two-jet note by \(\mu(1)=\lambda(1)=0\). Any such proposal that descends to the actual lattice must satisfy

\[
\boxed{
\mu=3\rho_1,\qquad
\lambda=-(\mathcal P_2-\mathcal P_0)+3\rho_2,
}
\tag{23}
\]

where \(\rho_1,\rho_2\) are mass-zero bounded integral measures, restricted to polynomials. The scalar \(3\nu\) is a unit, so (23) is exactly the normalization of (18). Conversely, (23) is sufficient for all divided-flow pairing tests (3), though still not for all of (19).

This excludes a different class of tempting proposals. A finite sum of evaluation derivatives at points of \(\mathbb Z_3\) is bounded on continuous functions only if all positive-order derivative coefficients vanish. Here is a direct proof. Choose a point \(a\) at which the highest nonzero derivative order is \(d>0\). Let \(H(x)\) vanish to sufficiently high order at every other support point, with \(H(a)\ne0\). The polynomials

\[
f_r(x)=\left(3^r\binom{x-a}{3^r}\right)^dH(x)
\tag{24}
\]

converge uniformly to zero on \(\mathbb Z_3\). At \(a\), they vanish to order exactly \(d\), while

\[
f_r^{(d)}(a)=d!H(a)
\]

for every \(r\), because \(3^r\) is odd and the derivative at zero of \(\binom{x}{3^r}\) is \(1/3^r\). Every derivative used at another support point vanishes. The proposed functional therefore has a fixed nonzero value on the sequence (24), contradicting boundedness. This argument is over \(\widehat F\); polynomial identities extend the original moment functional there.

In particular, the simple derivative choice \(\lambda(p)=-2p'(0)\) cancels the value of \(\phi_2\) on \(\omega\), but

\[
\lambda(b_3)=-\frac83,
\qquad
\mathcal E(w_3)=8+3\kappa,
\]

so its divided-cubic pairing already fails (23). More generally, (23) rules out nonzero finite derivative contributions at \(3\)-adic integral support points in either rational moment, for each fixed target, before any further Gram-pole test.

The remaining freedom is substantial: arbitrary bounded measures can have infinite support and can depend on the actual target and its lattices. The exact test for that freedom is (19), or the kernel form (20). Neither a global solution of that test nor a nonzero-source actual kernel element is established here.
