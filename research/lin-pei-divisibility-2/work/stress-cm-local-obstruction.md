# Stress projection and local CM obstruction

Research date: 2026-10-25. Status: exact local denominator calculation, an obstruction to an ordinary graded integral state lattice, and an equivalent CM divisibility condition. The missing divisibility is not proved. This note neither assumes integral genus-two sewing nor revisits the formal spectral deformation.

Keep \(c=24n\), \(Z=P(j)\), and the selected square-bracket state

\[
a=L[-2]^2\mathbf1-\frac35L[-4]\mathbf1
\]

from [the elliptic separating stress calculation](elliptic-separating-stress.md). Its norm and normalized sewing coefficient are

\[
N_a=\frac{c(5c+22)}{10},
\qquad
K_4=\frac1{N_a}\left(\frac{F_a(i)}{E_4(i)}\right)^2.
\tag{1}
\]

Three different local issues can now be separated. Multiplication by \(c\) already clears the selected Virasoro coevaluation denominator at \(2\) and \(3\). The state \(a\) itself cannot lie in an ordinary-weight-graded integral VOA lattice closed under all vertex products at either prime. Finally, an integral value of its geometric weight-four section at a good-reduction CM curve is automatic; the target requires its additional divisibility by the nonunit \(c_4\)-value.

## Normalized coevaluation

Let \(\mathcal O\) be a mixed-characteristic discrete valuation ring with residue characteristic \(p\in\{2,3\}\), fraction field \(K\), and valuation \(w\) normalized by \(w(\pi)=1\). Write \(e=w(p)\). All lattice assertions are conditional on a \(K\)-form of the relevant VOA data; existence of such a form is not asserted for an arbitrary complex VOA.

Set \(b=L[-4]\mathbf1\), \(d=L[-2]^2\mathbf1\), and \(U_0=\mathcal Ob+\mathcal Od\). The square-bracket Gram matrix is

\[
G=cA,
\qquad
A=\begin{pmatrix}5&3\\3&12n+4\end{pmatrix},
\qquad
\det A=60n+11\in\mathcal O^\times.
\tag{2}
\]

Thus \(U_0^*=c^{-1}U_0\). Since \(5\) is a local unit and \(a=d-3b/5\), the coevaluation tensors for the selected line and the full vacuum weight-four space satisfy

\[
\begin{aligned}
cC_{Ka}&=\frac5{60n+11}\,a\otimes a,\\
cC_{K\{b,d\}}&=\frac15b\otimes b+\frac5{60n+11}\,a\otimes a.
\end{aligned}
\tag{3}
\]

Both tensors belong to \(U_0\otimes_{\mathcal O}U_0\). In particular, if a chosen state lattice contains \(U_0\), its ambient discriminant or gluing does not introduce a further denominator for these \(c\)-scaled tensors. No assertion that the unscaled projector is integral is needed.

For the selected scalar this gives the sharper reduction

\[
cK_4=\frac5{60n+11}\left(\frac{F_a(i)}{E_4(i)}\right)^2,
\qquad
cK_4\in\mathcal O
\Longleftrightarrow
\frac{F_a(i)}{E_4(i)}\in\mathcal O.
\tag{4}
\]

The second equivalence is the valuation criterion in a DVR, since the prefactor is a unit. The issue remaining after the central-charge normalization is therefore the normalized one-point functional, rather than a hidden inverse-Gram denominator.

## Ordinary-coordinate state obstruction

The change to square brackets is not integral at the relevant primes. Its effect on this particular state can be computed exactly:

\[
\boxed{
a=\left(L(-2)^2-\frac35L(-4)\right)\mathbf1
-\frac{5c+22}{60}\,\omega
+\frac{c(5c+22)}{2880}\,\mathbf1.
}
\tag{5}
\]

Here the parenthesized modes and \(\omega\) use the original VOA coordinate. To derive (5), expand

\[
Y[\widetilde\omega,z]
=e^{2z}Y(\omega,e^z-1)-\frac c{24}\operatorname{Id},
\qquad \widetilde\omega=\omega-\frac c{24}\mathbf1.
\tag{6}
\]

The coefficient of \(z^2\) on the vacuum, and the coefficient of \(z^0\) acting on \(\widetilde\omega\), respectively give

\[
\begin{aligned}
L[-4]\mathbf1
&=L(-4)\mathbf1+\frac52L(-3)\mathbf1+2\omega,\\
L[-2]^2\mathbf1
&=L(-2)^2\mathbf1+\frac32L(-3)\mathbf1
+\left(\frac56-\frac c{12}\right)\omega
+\frac{c(5c+22)}{2880}\mathbf1.
\end{aligned}
\tag{7}
\]

For the second expansion, the relevant coefficients of \(e^{2z}(e^z-1)^{-m-2}\) at \(z^0\), for \(m=-2,-1,0,2\), are \(1,3/2,5/12,11/720\); the remaining possible positive-mode contribution vanishes on \(\omega\). Subtracting three fifths of the first line proves (5).

**Graded-lattice obstruction.** There is no ordinary-weight-graded full \(\mathcal O\)-lattice

\[
\Lambda=\bigoplus_{h\ge0}\Lambda_h,
\qquad K\Lambda_h=V_h,
\]

with every \(\Lambda_h\) finite free, closed under all original vertex products, and containing \(a\).

Indeed, the degree-two projection of (5) must belong to \(\Lambda_2\), because the lattice is graded. At \(c=24n\), this projection is

\[
-\frac{60n+11}{30}\,\omega.
\tag{8}
\]

Its coefficient has valuation \(-e\) at both primes. Multiplication by a unit of \(\mathcal O\) therefore gives \(\omega/p\in\Lambda_2\). Closure under its mode numbered \(1\) would make

\[
\left(\frac\omega p\right)_1=\frac{L(0)}p
\]

preserve every \(\Lambda_h\). This is impossible whenever \(p\nmid h\) and \(V_h\ne0\): it acts there by the scalar \(h/p\), of valuation \(-e\), which cannot preserve a nonzero finite free lattice. For \(p=2\), take \(h=3\), since \(L(-3)\mathbf1\ne0\); for \(p=3\), take \(h=2\), since \(\omega\ne0\). Their nonvanishing follows already from the vacuum Virasoro form at \(c>0\).

This obstruction uses actual closure under multiplication and explicitly uses ordinary graded-component projection. It makes no claim against filtered lattices, square-bracket integral structures, lattices containing \(ca\), or arithmetic constructions that insert a renormalized section rather than \(a\) as an integral state. It does rule out obtaining (4) merely by placing this state in an ordinary graded integral VOA form.

## Modular section

The rational modular form defined by the selected trace can be written without differentiating at the CM point:

\[
\boxed{
F_a(\tau)=E_4(\tau)Q_P(j(\tau)),
\quad
Q_P(X)=X(X-1728)P''(X)
+\left(\frac76X-1152\right)P'(X)
+\frac n{60}P(X).
}
\tag{9}
\]

Indeed, substitute \(Z=P(j)\) into the established Ward operator

\[
F_a=\left(D^2-\frac16E_2D+\frac n{60}E_4\right)Z
\]

and use

\[
\frac{(Dj)^2}{E_4}=j(j-1728),
\qquad
\frac{D^2j-(E_2/6)Dj}{E_4}=\frac76j-1152.
\]

Thus \(60Q_P\in\mathbb Z[X]\). Its leading coefficient is

\[
[X^n]Q_P=\frac{n(60n+11)}{60}.
\tag{10}
\]

Since \(E_4\) has constant term one, this is also the coefficient of \(q^{-n}\) in \(F_a\). When \(12\nmid n\), the stress trace cannot have Fourier coefficients integral at both \(2\) and \(3\), regardless of the remaining coefficients of the actual character. An unqualified integral \(q\)-expansion premise for this insertion is therefore unavailable. Multiplication by \(60\) clears these universal denominators but loses the desired local information.

For geometric evaluation, use the standard normalization in which the modular form \(E_4\) is the Weierstrass invariant \(c_4\). On the Tate curve \(y^2+xy=x^3+B(q)x+C(q)\), one has \(B(q)=(1-E_4(q))/48\), so \(c_4=1-48B(q)=E_4(q)\). The test-object definition and this Tate normalization are described in [Laures, Appendix A.1](https://math.mit.edu/~hrm/thesis/laures-thesis.pdf). Accordingly, for an elliptic curve with invariant differential \((E,\eta)\), equation (9) defines

\[
\mathcal F_a(E,\eta)=c_4(E,\eta)Q_P(j(E)).
\tag{11}
\]

This is evaluation of a known rational modular form; no VOA conformal-block integral model is presumed.

## Good-reduction CM residue

Choose a CM elliptic curve with \(j(E)=1728\) over a finite extension of \(\mathbb Q_p\), with good reduction, and let \(\eta\) generate its integral invariant differentials. Write

\[
\kappa=c_4(E,\eta),
\qquad \delta=\Delta(E,\eta)\in\mathcal O^\times.
\]

The identity \(\kappa^3=1728\delta\) gives the exact valuations

\[
\boxed{
w(\kappa)=
\begin{cases}
2e,&p=2,\\
e,&p=3,
\end{cases}
\qquad
w(\kappa)=w(60).
}
\tag{12}
\]

Such good models can be exhibited directly at the two primes. At \(3\), the curve \(y^2=x^3-x\) has \(c_4=48\), \(c_6=0\), and discriminant \(64\), a unit. At \(2\), choose \(t\) with \(t^3=18+6\sqrt3\), and use

\[
y^2+txy+y=x^3.
\tag{13}
\]

Here \(c_4=t^4-24t\), \(c_6=-t^6+36t^3-216=0\), and \(\Delta=t^3-27\). With the valuation normalized by \(v_2(2)=1\), the two roots of \(X^2-36X+216\) have valuation \(3/2\), so \(v_2(t)=1/2\). Thus (13) has integral coefficients and unit discriminant, and \(j=1728\). This also verifies that (12) is attained without an assumption that good reduction already holds over \(\mathbb Q_2\).

Set

\[
A_P=nP(1728)+51840P'(1728)\in\mathbb Z.
\]

At the chosen CM curve, (9)–(12) give

\[
Q_P(1728)=\frac{A_P}{60},
\qquad
\boxed{\mathcal F_a(E,\eta)=\frac{\kappa}{60}A_P\in\mathcal O,}
\qquad \frac\kappa{60}\in\mathcal O^\times.
\tag{14}
\]

Thus integral evaluation of the unnormalized stress section holds for every integral character polynomial. It supplies no divisibility condition on \(A_P\). Dividing by \(E_4(i)\) in the analytic expression corresponds to dividing this integral section by the nonunit \(\kappa\), not to dividing by an integral trivialization of the Hodge line.

The extra condition can be recorded as a finite residue:

\[
\Theta_{p,\eta}(V)
:=\mathcal F_a(E,\eta)\bmod\kappa\mathcal O
\quad\in\mathcal O/\kappa\mathcal O.
\tag{15}
\]

Its vanishing is independent of changing \(\eta\) by a unit, because \(\mathcal F_a\) and \(\kappa\) acquire the same factor of weight four. Equations (4) and (14) show

\[
\boxed{
cK_4\in\mathcal O
\Longleftrightarrow
\Theta_{p,\eta}(V)=0
\Longleftrightarrow
\mathcal F_a(E,\eta)\in c_4(E,\eta)\mathcal O.
}
\tag{16}
\]

The residue module has length \(2e\) at \(2\) and \(e\) at \(3\). Since \(A_P\equiv nP(0)\pmod{12}\), its vanishing is exactly \(4\mid nP(0)\) at \(2\), and \(3\mid nP(0)\) at \(3\). These conditions remain unchanged by further ramified extension.

The new required arithmetic input is therefore specific: actual multiplication or an arithmetic conformal-block construction must make this already integral stress section vanish modulo \(c_4\) at the good-reduction CM lift. Ordinary integral evaluation, a \(q\)-expansion principle by itself, and central-charge normalization of the Virasoro coevaluation do not provide that vanishing. A filtered or renormalized construction remains possible; the ordinary graded integral-state shortcut is excluded by (5)–(8).
