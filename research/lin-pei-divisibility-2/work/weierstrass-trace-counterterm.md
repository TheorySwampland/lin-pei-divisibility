# Weierstrass trace counterterm

Research date: 2026-10-25. The [entry](../ENTRY.md) and current next step were read for the continuation from `ad4ed3f`. This note constructs an integral correction after taking the actual stress trace. A Weierstrass identity makes the derivative part of the projective-jet cocycle an integral coboundary, although the raw vacuum carrier has no integral splitting. Two explicit chart counterterms then produce a regular modular section. Their exact CM value shows that the remaining mismatch is the vacuum normalization. This is a trace-level construction and obstruction calculation, not a proof of the target divisibility or an integral VOA model.

## Actual trace and geometric convention

Let \(V\) be an eligible holomorphic VOA of charge \(24n\), with

\[
Z_V=P(j),\qquad P\in\mathbb Z[j],\qquad \deg P=n.
\]

Retain the actual square-bracket states

\[
w=\widetilde\omega,
\qquad a=L[-2]^2\mathbf1-\frac35L[-4]\mathbf1,
\qquad u=60n+11,
\qquad \gamma=\frac{2u}{5}.
\tag{1}
\]

Their known traces are

\[
F_w=DP(j),
\qquad F_a=c_4Q_P(j),
\tag{2}
\]

where

\[
Q_P(j)=j(j-1728)P''(j)
+\left(\frac76j-1152\right)P'(j)
+\frac n{60}P(j).
\tag{3}
\]

These formulas and their geometric interpretation are established in [stress CM obstruction](stress-cm-local-obstruction.md). Here \(D=q\,d/dq\) in the analytic normalization, and primes on \(P\) mean polynomial derivatives.

Use the standard Weierstrass quantities

\[
\begin{aligned}
b_2&=a_1^2+4a_2,&
b_4&=a_1a_3+2a_4,&
b_6&=a_3^2+4a_6,\\
c_4&=b_2^2-24b_4,&
c_6&=-b_2^3+36b_2b_4-216b_6,&
j&=c_4^3/\Delta.
\end{aligned}
\tag{4}
\]

All chart statements below take place over \(\mathbb Z[1/5]\), with \(\Delta\) inverted. Thus they are integral at both relevant primes and on the full smooth supersingular neighborhoods.

The sign of \(c_6\) matters. On the Tate model with \(a_1=1\), standard Weierstrass invariants give \(c_4=E_4\) and \(c_6=-E_6\). Consequently the geometric version of the actual weight-two trace is

\[
\boxed{W:=\mathcal F_w=\frac{c_4^2c_6}{\Delta}P'(j).}
\tag{5}
\]

This agrees with \(Dj=-E_4^2E_6/\Delta\). Replacing the standard Weierstrass \(c_6\) by \(E_6\) in (5) would reverse the required counterterm and fail the Tate vacuum-coefficient check.

## Integral derivative coboundary

The invariants in (4) satisfy the exact polynomial identity

\[
c_4^2+b_2c_6
=12\bigl(-b_2^2b_4+48b_4^2-18b_2b_6\bigr).
\tag{6}
\]

It follows that

\[
\boxed{
\begin{aligned}
R_P
&:=\frac{b_2W+c_4jP'(j)}{12}\\
&=\frac{c_4^2}{\Delta}
\bigl(-b_2^2b_4+48b_4^2-18b_2b_6\bigr)P'(j)
\end{aligned}}
\tag{7}
\]

is integral on every smooth Weierstrass chart. In particular, division by \(12\) in the first expression has introduced no denominator in its scalar trace value.

This has a direct coordinate meaning. For a Weierstrass change

\[
x=v^2x'+r,
\qquad y=v^3y'+v^2sx'+t,
\]

the standard transformation laws give

\[
b_2'=v^{-2}(b_2+12r),
\qquad W'=v^{-2}W,
\qquad c_4'=v^{-4}c_4.
\]

Therefore

\[
\boxed{R_P'=v^{-4}(R_P+rW).}
\tag{8}
\]

The projective translation cocycle multiplied by the actual trace \(W\) is thus an integral coboundary. The sign identifying \(r\) with the formal three-jet \(h(f)\) depends on the coordinate-action convention; (8) fixes the Weierstrass convention without ambiguity.

This does not contradict the [raw-carrier obstruction](projective-jet-stress-counterterm.md). That obstruction retained \(w\) as an independent state. Equation (7) uses its actual torus trace and the relation between \(Dj\) and the Weierstrass invariants. It is an additional relation available only after the trace.

## An integral chartwise trace

The actual finite Virasoro counterterm is

\[
Q_{\mathrm{br}}(z)
=a-\gamma z w+\frac{12nu}{5}z^2\mathbf1.
\tag{9}
\]

Evaluate this rational insertion family at \(z=-b_2/12\). Its scalar trace is

\[
\mathcal T_P
:=\mathcal F_a+\frac{u}{30}b_2W
+\frac{nu}{60}b_2^2P(j).
\tag{10}
\]

The parameter \(-b_2/12\) is not an integral scalar projective parameter. Neither (9) nor (10) claims otherwise. Instead, the actual linear trace of this rational state combination becomes integral by cancellation.

Define

\[
\boxed{
S_P(j)=j(j-1728)P''(j)
+\left(\left(\frac45-2n\right)j-1152\right)P'(j)
+\frac{n(5n+1)}5P(j).
}
\tag{11}
\]

Use \(b_2W=12R_P-c_4jP'\) from (7) and \(b_2^2=c_4+24b_4\). A direct substitution into (10) gives

\[
\boxed{
\mathcal T_P=c_4S_P+\frac{2u}{5}R_P
+\frac{2nu}{5}b_4P(j).
}
\tag{12}
\]

Every term on the right is integral at two and three. Thus \(\mathcal T_P\) is an integral scalar function on the chosen Weierstrass chart, even though the insertion in (9) has rational coefficients there. Its two nonmodular terms are displayed explicitly.

There is also a useful cusp cancellation. Since \(P\) is monic of degree \(n\), the coefficient of \(j^n\) in (11) is

\[
n(n-1)+n\left(\frac45-2n\right)
+\frac{n(5n+1)}5=0.
\tag{13}
\]

Hence \(\deg S_P\le n-1\). On the Tate chart, \(b_2=1\), \(b_4\) has zero constant term, and the leading vacuum terms of \(W+c_4jP'\) cancel. These observations also check that the rational coordinate normalization in (10) has not introduced a spurious vacuum trace.

## Integral descent and its exact cost

Subtract the two integral chart counterterms in (12):

\[
\boxed{
\Sigma_P
:=\mathcal T_P-\frac{2u}{5}R_P
-\frac{2nu}{5}b_4P(j)
=c_4S_P(j).
}
\tag{14}
\]

Since \(S_P\in\mathbb Z[1/5][j]\), this is a regular weight-four section on the smooth elliptic moduli stack at two and three, and hence on the full supersingular formal neighborhoods at every finite thickness. Its construction uses a finite combination of the actual traces of \(\mathbf1,w,a\), with explicit chart counterterms. It does not assert that the corresponding state combination defines an integral insertion before the trace.

The difference from the selected stress section is completely explicit:

\[
\boxed{
\Sigma_P-\mathcal F_a
=\frac{u}{60}c_4\bigl(nP(j)-2jP'(j)\bigr).
}
\tag{15}
\]

For a good-reduction CM lift with \(j=1728\), put \(\kappa=c_4(E,\eta)\). Then

\[
\Sigma_P(E,\eta)-\mathcal F_a(E,\eta)
=\frac{\kappa u}{60}
\bigl(nP(1728)-3456P'(1728)\bigr).
\tag{16}
\]

The derivative part is divisible by \(\kappa\), since \(3456/60=288/5\) is integral at both primes. Writing \(\Theta\) for the selected residue from [stress CM obstruction](stress-cm-local-obstruction.md#good-reduction-cm-residue), we get

\[
\boxed{
\bigl[\Sigma_P-\mathcal F_a\bigr]_{\mathcal O/\kappa}
=u\Theta=-\Theta.
}
\tag{17}
\]

The last equality uses \(u+1=12(5n+1)\) and \(\kappa/60\) integral: multiplication of the selected residue by \(u+1\) produces a multiple of \(\kappa\). Equation (17) computes the mismatch of this particular construction; it does not prove \(\Theta=0\).

At three the location of the mismatch is especially transparent. On \(y^2=x^3-x\), one has \(b_2=0\), \(b_4=-2\), and \(\kappa=48\). Thus the integral chartwise trace \(\mathcal T_P\) already equals \(\mathcal F_a\) at this CM point. The derivative counterterm in (14) is a multiple of \(\kappa\), but the vacuum counterterm contributes

\[
-\frac{2nu}{5}b_4P(1728)=\frac{4nu}{5}P(1728).
\tag{18}
\]

Its residue is precisely the remaining triadic mismatch. Matching at one good-reduction chart and descending the section over the whole wild neighborhood are therefore different operations, and the displayed vacuum contribution measures their difference here.

At two, the rational parameter also changes the CM value before descent. In the good model \(y^2+txy+y=x^3\), \(v_2(t)=1/2\), \(b_2=t^2\), and \(W(E,\eta)=0\). Hence

\[
\mathcal T_P(E,\eta)-\mathcal F_a(E,\eta)
=\frac{nu}{60}b_2^2P(1728),
\tag{19}
\]

whose valuation is exactly \(v_2(nP(1728))\) when the latter value is nonzero. The rational projective choice has not preserved the extra two dyadic bits automatically. The final global correction still has the exact residue (17).

## Ordinary and bracket comparison

The construction retains the coordinate shift found in the preceding note:

\[
Q_{\mathrm{ord}}(z)=Q_{\mathrm{br}}(z-1/12).
\tag{20}
\]

Consequently the rational insertion used in (10) corresponds, in that common formal trace normalization, to

\[
Q_{\mathrm{br}}(-b_2/12)
=Q_{\mathrm{ord}}((1-b_2)/12).
\tag{21}
\]

On the Tate chart \(b_2=1\), this becomes the uncorrected ordinary quasiprimary. Away from that chart the shift is retained. Equation (21) is a formal comparison of the two actual Virasoro frames; it does not turn \((1-b_2)/12\) into an integral arithmetic parameter or identify an arbitrary analytic frame with an integral invariant differential.

The descent statement (14) is independent of making such an identification: its right side is an explicit regular geometric modular section. The comparison to the specified CM stress residue is exactly (16), not an unstated coordinate-invariance assertion.

## Remaining mechanism

The positive result is an actual trace-level cancellation unavailable in the free three-state carrier: the derivative cocycle has the integral primitive (7), the rational insertion trace (10) is integral chartwise, and the finite renormalization (14) descends over the full supersingular stack. The universal polynomial identities (6), (13), and (15) were checked symbolically in addition to their displayed derivations.

The remaining vacuum normalization is not removed by this construction. An actual nonvacuum or conformal-block comparison must preserve the selected CM residue while supplying the required descent, rather than merely repeat the chartwise integrality or global modularity established here. The explicit correction (17) shows what that further mechanism must compensate. No integral lattice for arbitrary \(V\), no residue-preserving section, and no universal divisibility conclusion is asserted.
