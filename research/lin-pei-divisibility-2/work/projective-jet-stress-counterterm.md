# Finite projective-jet obstruction for the stress insertion

Research date: 2026-10-25. Status: an exact finite Virasoro counterterm, a wild projective-jet obstruction, and a stronger obstruction for the unsaturated free vacuum carrier. These results do not exclude an integral construction using nonvacuum glue or a section defined only after taking the trace.

The [supersingular descent calculation](supersingular-stress-descent.md) identifies a sufficient input: a regular weight-four section modulo 4 at two and modulo 3 at three, with the selected CM stress residue. The original rational stress section cannot generally supply that input. Here the first possible filtered repair is tested using the actual positive Virasoro modes, rather than a Fourier leading coefficient. Its scalar projective coordinate does not exist on the supersingular residual gerbe. Even the corresponding weight-four splitting in the raw three-dimensional vacuum carrier fails at the required thicknesses.

## Finite vacuum carrier

Write \(c=24n\), \(u=60n+11\), and work at \(p=2\) or \(3\), so \(5\) is invertible. For either the ordinary or square-bracket Virasoro algebra, put

\[
w=L_{-2}\mathbf1,
\qquad q=L_{-2}^{\,2}\mathbf1-\frac35L_{-4}\mathbf1,
\qquad \gamma=\frac{5c+22}{5}=\frac{2u}{5}.
\tag{1}
\]

The notation \(L_{-m}\) in this section means the modes in the chosen Virasoro algebra. In the square-bracket version, \(w=\widetilde\omega\) and \(q=a\), the selected stress state. In the ordinary version, \(w=\omega\). These versions must not be identified integrally without a coordinate comparison.

The Virasoro commutator gives

\[
L_1q=L_3q=L_4q=0,
\qquad L_2q=\gamma w,
\qquad L_2w=\frac c2\mathbf1.
\tag{2}
\]

All higher positive modes vanish on these three states. For example,

\[
L_2L_{-2}^{\,2}\mathbf1=(c+8)w,
\qquad L_2L_{-4}\mathbf1=6w,
\]

which gives the middle identity of (2). Also \(L_4L_{-2}^{\,2}\mathbf1=3c\mathbf1\) and \(L_4L_{-4}\mathbf1=5c\mathbf1\), giving the cancellation at \(L_4\).

For a tangent-to-identity coordinate change

\[
f(z)=z+\alpha z^2+\beta z^3+O(z^4),
\qquad h(f)=\beta-\alpha^2=\frac{S(f)(0)}6,
\tag{3}
\]

use the positive-mode coordinate-action convention. The exact action is

\[
\boxed{
\begin{aligned}
R_fw&=w+\frac c2h(f)\mathbf1,\\
R_fq&=q+\gamma h(f)w+\frac{\gamma c}{4}h(f)^2\mathbf1.
\end{aligned}}
\tag{4}
\]

Only the three-jet contributes: the relevant coefficient in the logarithm of \(f\) is \(h(f)\), and the only nonzero iterated positive-mode action on \(q\) is \(L_2^2q=\gamma c\mathbf1/2\). Moreover, \(h(f\circ g)=h(f)+h(g)\) for tangent-to-identity jets. The coefficients

\[
\frac c2=12n,
\qquad \gamma=\frac{2u}{5},
\qquad \frac{\gamma c}{4}=\frac{12nu}{5}
\tag{5}
\]

are integral at both primes. Thus (4), together with the weight action of coordinate dilations, preserves the free rank-three module spanned by \(\mathbf1,w,q\). This is an actual finite Virasoro representation. It is not an assertion that this module is a saturated summand in an OPE-closed integral form of the full VOA.

## Projective counterterm

A scalar projective parameter with transition \(r_{\mathrm{new}}=r_{\mathrm{old}}+h(f)\) gives

\[
Q(r)=q-\gamma r w+\frac{\gamma c}{4}r^2\mathbf1,
\qquad R_fQ(r+h(f))=Q(r).
\tag{6}
\]

For general coordinate dilations, \(r\) has the corresponding weight-two affine transformation. Equation (6) is a finite construction of the desired lower-state correction, once the scalar projective parameter exists. Reversing the coordinate-action convention reverses the linear sign; the quadratic term and the obstructions below are unchanged.

The scalar parameter does not exist equivariantly on either supersingular residual gerbe. This can be checked on one wild automorphism at each prime.

* At three, take \(E:y^2=x^3-x\), \(g(x,y)=(x+1,y)\), and \(z=-x/y\). The invariant differential is fixed. Since \(1/y=-z^3+O(z^4)\),

  \[
  f_g(z)=z-\frac1y=z+z^3+O(z^4),
  \qquad h(g)=1.
  \tag{7}
  \]

* At two, take \(E:y^2+y=x^3\), choose \(\tau^2+\tau=1\), and put \(g(x,y)=(x+1,y+x+\tau)\). This preserves the equation and the invariant differential. With \(z=-x/y=x/y\), \(x=z^{-2}+O(z)\), and \(y=z^{-3}+O(1)\),

  \[
  f_g(z)=z\frac{1+1/x}{1+x/y+\tau/y}
  =z+z^2+0z^3+O(z^4),
  \qquad h(g)=1.
  \tag{8}
  \]

Both automorphisms fix the residual point and have differential one, so an equivariant scalar value would satisfy \(r=r+1\). This is impossible. In particular, an integral scalar projective-jet choice on the full deformation stack cannot exist: its reduction would supply the prohibited residual value. This obstruction uses the actual wild inertia, not the characteristic-zero order-four CM stabilizer.

## Obstruction in the raw filtered carrier

The failure of a scalar \(r\) alone does not rule out a correction with independently chosen lower-state coefficients. Consider such a correction

\[
S=Aq+Bw+C\mathbf1.
\tag{9}
\]

Here the intended object is a coordinate-equivariant, weight-four lift of the top \(q\)-symbol: equivalently, a splitting of the top weight-four quotient of the associated raw filtered bundle, with \(A\) a unit at the supersingular point. The coefficient \(A\) has weight zero; when the off-diagonal terms of (4) vanish, \(B\) and \(C\) are sections of Hodge weight two and four. This is a statement about an insertion before the trace. It is stronger than the existence of a scalar modular section obtained only after the trace.

At three, reduction of (4) gives

\[
R_gw=w,
\qquad R_gq=q+\overline\gamma w,
\qquad \overline\gamma\ne0.
\tag{10}
\]

At the fixed residual point, the automorphism (7) acts trivially on scalar coefficients and has differential one. Neither \(B\) nor \(C\) can cancel the nonzero \(A\overline\gamma w\). Hence no lift (9) with unit \(A\) exists modulo three in the displayed free carrier.

At two, the obstruction lies in the second layer. Modulo four, (4) gives

\[
R_fw=w,
\qquad R_fq=q+2h(f)w.
\tag{11}
\]

Modulo two both \(q\) and \(w\) have pure weight transformation. Therefore \(\overline B\) is a regular weight-two section on the full supersingular deformation stack. On the chart

\[
y^2+txy+y=x^3,
\qquad \overline H=t,
\qquad \overline j=\frac{t^{12}}{1+t^3},
\tag{12}
\]

writing \(\lambda\) for the Hodge line, the same fixed-field argument as in [supersingular stress descent](supersingular-stress-descent.md#weight-four-divisibility) gives

\[
H^0(\widehat{\mathcal M}_{\mathrm{ss},k},\lambda^2)
=H^2k[[j]],
\qquad \overline B=t^2F(j).
\tag{13}
\]

Indeed, \(B/H^2\) is an invariant rational function, hence a Laurent series in \(j\). Its order satisfies \(\operatorname{ord}_t B=2+12\operatorname{ord}_j(B/H^2)\ge0\), so the Laurent series has no negative exponent. In particular, the constant and linear coefficients of any lift \(B(t)\) to \(W_2[[t]]\), where \(W_2=W(k)/4\), are even.

Let \(g\) be the deformation-functor action induced by (8). It need not fix the chosen characteristic-zero lift or the section \(t=0\) modulo four. Nevertheless,

\[
g(t)(0)\in2W_2,
\qquad v(0)\equiv1\pmod2,
\qquad v(0)^2=1\pmod4,
\tag{14}
\]

where \(v\) denotes its differential scalar. The two even coefficients just identified imply

\[
B(g(t))(0)-v(0)^2B(0)=0\pmod4.
\tag{15}
\]

The \(q\)-to-\(w\) part of (11), however, requires this difference, up to the harmless coordinate-action sign, to cancel

\[
2h(g)(0)A(0)=2A(0)\ne0\pmod4.
\tag{16}
\]

This is impossible when \(A(0)\) is a unit. Thus the raw free vacuum carrier has no such weight-four splitting modulo four either. The proof retains the full deformation action; it does not assume that enhanced inertia fixes a CM thickening.

The obstruction is independent of \(n\) because the coefficient \(2u/5\) is always twice a dyadic unit and a triadic unit. It consequently cannot be an obstruction to the existence of the VOA itself. It excludes this particular filtered vacuum splitting, including for characters already known to satisfy the target divisibility.

## CM trace comparison

There is still a useful reason to test the counterterm (6): if it could be constructed in a compatible square-bracket integral framing, it would have the correct CM residue. In that framing \(q=a\), \(w=\widetilde\omega\), and, for \(Z=P(j)\),

\[
F_w=DZ,
\qquad F_w(i)=0.
\tag{17}
\]

Thus an integral weight-two parameter \(r\), measured in the same invariant-differential trivialization as the geometric trace, would give

\[
\mathcal F_{Q(r)}(E,\eta)-\mathcal F_a(E,\eta)
=\frac{12nu}{5}\,r^2P(1728).
\tag{18}
\]

The coefficient in (18) has valuation

\[
v_2(12nu/5)=2+v_2(n),
\qquad v_3(12nu/5)=1+v_3(n).
\tag{19}
\]

For integral \(r\), this correction vanishes modulo 4 at two and modulo 3 at three. It would therefore preserve the selected stress residue modulo \(c_4(E,\eta)\), whose ideal is \(4\mathcal O\) or \(3\mathcal O\), respectively. This is a sufficient comparison calculation, not a construction of the required integral framing or parameter.

The ordinary and bracket framings make a concrete difference. Writing \(q_{\mathrm{ord}}\) for (1) in ordinary modes, the exponential coordinate change has \(h=-1/12\), and (4) gives

\[
\begin{aligned}
\widetilde\omega&=\omega-n\mathbf1,\\
a&=q_{\mathrm{ord}}-\frac{u}{30}\omega+\frac{nu}{60}\mathbf1.
\end{aligned}
\tag{20}
\]

Consequently,

\[
Q_{\mathrm{ord}}(r)=Q_{\mathrm{br}}(r-1/12).
\tag{21}
\]

In the common formal trace normalization, \(F_\omega(i)=nP(1728)\), whereas \(F_{\widetilde\omega}(i)=0\). Equation (20) gives the exact ordinary-frame comparison

\[
F_{Q_{\mathrm{ord}}(r)}(i)-F_a(i)
=\frac{nu}{60}(12r-1)^2P(1728).
\tag{22}
\]

Thus integrality of an ordinary coordinate parameter cannot be substituted into the square-bracket argument (18). The shift in (21) has precisely the small-prime denominators under investigation. Equation (22) is a formal coordinate comparison; it does not identify an analytic normalization with an integral arithmetic differential.

The elliptic formal logarithm also displays a finite denominator. In the Weierstrass parameter \(z=-x/y\),

\[
\log_E(z)
=z+\frac{a_1}{2}z^2+\frac{a_1^2+a_2}{3}z^3+O(z^4),
\qquad h(\log_E)=\frac{b_2}{12},
\qquad b_2=a_1^2+4a_2.
\tag{23}
\]

For the transition convention in (6), \(r=-h(\log_E)=-b_2/12\): under \(z_{\mathrm{new}}=f(z_{\mathrm{old}})\), the new logarithm is the old one composed with \(f^{-1}\). On the two versal charts used in the preceding note,

\[
b_2=t^2\quad(p=2),
\qquad b_2=4t\quad(p=3).
\tag{24}
\]

These do not give regular integral projective parameters on the full neighborhoods. At a dyadic CM lift with \(j=1728\), \(v_2(t)=1/2\), hence \(v_2(b_2/12)=-1\). At three the selected model \(y^2=x^3-x\) has \(t=0\), but \(-t/3\) is still not regular on its full deformation neighborhood. Nor does (23) supply the missing bracket comparison in (21).

More generally, if a bracket parameter in (18) had dyadic valuation \(-1\), its quadratic correction would have valuation \(v_2(nP(1728))\), rather than the automatic extra two supplied by an integral parameter. A pointwise rational logarithmic choice therefore cannot be treated as residue-preserving merely because its finite Virasoro action is integral.

## Scope of the obstruction

Equations (4) and (6) are a finite construction from the actual stress OPE. Equations (7)–(8) obstruct a scalar projective-jet choice already on the residual gerbe. Equations (10)–(16) go further: they obstruct a regular weight-four splitting with unit top stress coefficient inside the unsaturated free carrier \(\langle\mathbf1,w,q\rangle\), at the exact moduli 3 and 4.

They do not identify the arithmetic lattice in a full VOA or conformal-block construction. A larger filtered lattice can have integral glue with nonvacuum states, and a trace can kill an insertion-level cocycle. Either mechanism could evade this obstruction. In particular, the desired scalar section after taking the trace has not been ruled out, and its residue match remains unproved. Any continuation through this finite carrier must explain such an additional mechanism as well as the ordinary/bracket comparison; choosing a scalar projective coordinate or using only its rational CM value does not supply it.
