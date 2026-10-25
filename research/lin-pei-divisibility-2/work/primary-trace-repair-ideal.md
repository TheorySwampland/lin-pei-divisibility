# Nonvacuum primary trace and stress repair

Research date: 2026-10-25. Status: actual finite primary-trace maps, an explicit repair ideal, and a conditional ordinary-coordinate glue construction. The latter retains a central obstruction under the ordinary/bracket shift. No universal supersingular repair or Lin–Pei proof is supplied.

The [projective-jet obstruction](projective-jet-stress-counterterm.md) excludes the unsaturated free vacuum carrier. This note tests two ways of going beyond it. Actual primary one-point functions give a finite, VOA-dependent correction space at the trace level. An actual nonvacuum weight-two vector can also repair the ordinary finite coordinate action. These constructions have different arithmetic premises, and the second does not automatically become a bracket repair.

## Actual primary trace map

Let \(c=24n\), \(Z=P(j)\), and let \(\mathcal O\) be a coefficient DVR at \(p=2\) or \(3\). Let \(\Pi_h\) be a finite \(\mathcal O\)-lattice of actual Virasoro-primary states of weight \(h\), with integral ordinary zero-mode traces on every homogeneous space. For example, this trace premise holds when the zero modes preserve a graded integral lattice in the VOA. No self-dual integral form is assumed.

For primary states, the ordinary and bracket states agree. Modularity, their zero vacuum traces, and the elliptic zeros of modular forms give

\[
\begin{aligned}
\Phi_2:\Pi_2&\longrightarrow\mathcal O[j]_{\le n-2},
&F_u&=(Dj)R_u(j),\\
\Phi_4:\Pi_4&\longrightarrow\mathcal O[j]_{\le n-1},
&F_v&=E_4S_v(j).
\end{aligned}
\tag{1}
\]

Here a negative degree bound means the zero space. Indeed, \(F_u/(Dj)\) and \(F_v/E_4\) are modular functions without poles in the upper half-plane. Their pole bounds at the cusp give the displayed degrees. Since \(Dj=-q^{-1}+\cdots\), \(E_4=1+\cdots\), and \(j=q^{-1}+\cdots\) have integral Fourier coefficients with unit leading coefficients, successive leading-term subtraction proves that \(R_u,S_v\) have coefficients in \(\mathcal O\). This uses actual state traces, rather than an arbitrary modular polynomial.

These are finite linear maps determined by the VOA and the chosen trace lattices. Their images can be much smaller than the ambient polynomial spaces.

For \(u\in\Pi_2\), put

\[
b_u=L[-2]u-\frac3{10}L[-1]^2u.
\tag{2}
\]

The translation term has zero torus trace. The genus-one Ward identity therefore gives

\[
F_{b_u}=(D-E_2/6)F_u=E_4\Psi(R_u),
\tag{3}
\]

where the explicit polynomial operator is

\[
\boxed{\Psi(R)=j(j-1728)R'
+\left(\frac{7j}{6}-1152\right)R.}
\tag{4}
\]

For completeness, the two scalar identities used here are

\[
\frac{(Dj)^2}{E_4}=j(j-1728),
\qquad
\frac{D^2j-(E_2/6)Dj}{E_4}
=\frac{7j}{6}-1152.
\tag{5}
\]

They follow directly from the Ramanujan identities in the \(E_4,E_6\) normalization. Equation (3) does not assert that the bracket descendant is integral in an ordinary graded state lattice.

## CM residue of the correction

At \(j=1728\), (4) reduces to

\[
\Psi(R)(1728)=864R(1728).
\tag{6}
\]

Let \(\kappa=c_4(E,\eta)\) for the good-reduction CM lift. A correction \(A(j)F_{b_u}\), with \(A\in\mathcal O[[j]]\), consequently has geometric CM value

\[
\kappa\,864\,A(1728)R_u(1728).
\tag{7}
\]

The evaluation converges because \(1728\) is topologically nilpotent at both primes. Thus this correction preserves the selected residue modulo \(\kappa\). At two, even \(\tfrac12A(j)F_{b_u}\) preserves it, since \(864/2=432\) is integral. The normalized correction has dyadic valuation at least four in that case. Integral primary-weight-four corrections \(B(j)F_v\) also preserve the residue, since their CM value is \(\kappa B(1728)S_v(1728)\).

These statements concern trace values. They do not establish that a halved descendant is an integral state, or that the ordinary and bracket state lattices agree.

## Finite trace repair ideal

Choose generators \(u_i\) for \(\Pi_2\), and write \(R_i=\Phi_2(u_i)\). The selected stress trace is \(F_a=E_4Q_P\), with

\[
60Q_P
=60j(j-1728)P''+(70j-69120)P'+nP.
\tag{8}
\]

Consider the following specific trace-level correction classes:

\[
\begin{array}{c|c}
p&\text{corrected normalized trace}\\ \hline
3&Q_P-\displaystyle\sum_i A_i(j)\Psi(R_i)
      -\displaystyle\sum_\ell B_\ell(j)S_\ell\\[2pt]
2&Q_P-\displaystyle\frac12\sum_i A_i(j)\Psi(R_i)
      -\displaystyle\sum_\ell B_\ell(j)S_\ell,
\end{array}
\tag{9}
\]

where \(A_i,B_\ell\in\mathcal O[[j]]\), and \(S_\ell\) come from (1). These functions are constructed from actual nonvacuum traces. Allowing the half at two is an explicit enlargement of the proposed trace carrier; it is not silently included in the state lattice.

The corrected geometric function \(c_4\) times (9) is regular on the full supersingular neighborhood exactly when its normalized expression is integral. This follows from the same \(p\)-saturation and injectivity argument used in [supersingular stress descent](supersingular-stress-descent.md#why-the-original-rational-section-cannot-be-used). Multiplication by \(60\) leaves the following exact obstruction classes:

\[
\begin{array}{c|c|c}
p&\text{stress class}&\text{descendant correction image}\\ \hline
3&nP+jP'\pmod3
&j\,\langle R_i\rangle\subseteq(\mathcal O/3)[[j]]\\[2pt]
2&nP+2jP'\pmod4
&j\,\langle 3R_i+2jR_i'\rangle\subseteq(\mathcal O/4)[[j]].
\end{array}
\tag{10}
\]

The primary-weight-four terms in (9) disappear from this obstruction because \(60S_\ell\) is divisible by \(3\) and \(4\). To check the dyadic descendant entry, use

\[
30\Psi(R)
=30j(j-1728)R'+(35j-34560)R
\equiv j(2jR'+3R)\pmod4.
\tag{11}
\]

Thus (10) is an actual VOA-dependent ideal-membership test for this correction class. It is not a hypothesis that a section with the required residue already exists.

Several consequences delimit its strength.

* Every correction image in (10) lies in \((j)\). Therefore its constant obstruction is still \(nP(0)\) modulo \(3\) or \(4\). This computation does not force that constant to vanish.
* If some \(R_i(0)\) is a local unit, the relevant ideal in (10) is exactly \((j)\). In that case this correction class removes every nonconstant obstruction, and the selected constant is the only one left.
* At three over an unramified coefficient ring, let \(e\) be the smallest order in \(j\) of a nonzero reduced \(R_i\). Then the correction image is \((j^{e+1})\). Writing \(P=\sum_kP_kj^k\), its additional finite conditions are
  \[
  (n+k)P_k=0\pmod3,\qquad 0\le k\le e.
  \tag{12}
  \]
  If every reduced \(R_i\) vanishes, the entire polynomial \(nP+jP'\) must vanish.
* If only integral descendant coefficients are allowed at two, the image is instead \(2j\langle R_i\rangle\) modulo four. For odd \(n\), reduction of the stress class modulo two is the nonzero monic polynomial \(P\). Hence this smaller correction class cannot give a regular trace, irrespective of the available primary states. The explicit half in (9) removes this particular obstruction, but its realization in an actual integral trace carrier remains extra input.

Equation (10) specifies both a constructive nonconstant correction mechanism and its precise limitation. A unit value of \(\Phi_2\), the required half-integral glue at two, and the vanishing of the constant obstruction are not automatic consequences of genus-one modularity.

## Actual ordinary-coordinate glue

There is also a finite state-level construction. Suppose an actual ordinary quasiprimary \(x\in V_2\) satisfies

\[
L_2x=d\mathbf1,\qquad d\in\mathcal O^\times,
\tag{13}
\]

and the indicated states and ordinary operations are integral. Then

\[
u=\omega-\frac{12n}{d}x
\tag{14}
\]

is an actual weight-two primary. It is congruent to \(\omega\) modulo three, and modulo four at two.

A concrete possible source is the current Casimir

\[
x=\sum_i a_i(-1)a^i,\qquad d=\dim V_1,
\tag{15}
\]

provided the dual-current tensor is integral and \(d\) is a local unit. Here \(L_1x=0\) follows from the contracted current bracket, and \(L_2x=d\mathbf1\) follows by applying the current commutator. These are hypotheses on an actual current lattice; no universal unimodularity or unit dimension is claimed.

Put

\[
\gamma=24n+\frac{22}{5},
\qquad \delta=12n+\frac{22}{5},
\qquad \rho=\frac{\gamma}{\delta}
=\frac{60n+11}{30n+11}.
\tag{16}
\]

The number \(\rho\) is a unit at both relevant primes. In either Virasoro mode system,

\[
L_1b_u=L_3b_u=L_4b_u=0,\qquad L_2b_u=\delta u,
\qquad R_fb_u=b_u+\delta h(f)u.
\tag{17}
\]

In ordinary coordinates, \(q_{\mathrm{ord}}-\rho b_u^{\mathrm{ord}}\) therefore has anomaly

\[
\gamma h(f)(\omega-u)
+\frac{\gamma c}{4}h(f)^2\mathbf1.
\tag{18}
\]

Both terms vanish modulo four at two and modulo three at three under (13)–(14). The ordinary descendant is integral even at two in this construction: its potentially divided translation satisfies

\[
\frac12L_{-1}^2u
=L_{-4}\mathbf1-\frac{6n}{d}L_{-1}^2x.
\tag{19}
\]

Thus actual nonvacuum glue can repair the ordinary finite coordinate action, beyond the raw vacuum carrier.

It does not yet repair the bracket insertion. The exact transport formula is

\[
\boxed{
a-\rho b_u^{\mathrm{br}}
=q_{\mathrm{ord}}-\rho b_u^{\mathrm{ord}}
-\frac{n\gamma}{d}x
+\frac{n(60n+11)}{60}\mathbf1.
}
\tag{20}
\]

Indeed, \(b_u^{\mathrm{br}}=b_u^{\mathrm{ord}}-\delta u/12\), while

\[
a=q_{\mathrm{ord}}-\frac{\gamma}{12}\omega
+\frac{n(60n+11)}{60}\mathbf1.
\]

This is the same ordinary/bracket shift \(Q_{\mathrm{ord}}(r)=Q_{\mathrm{br}}(r-1/12)\) retained in the preceding note.

The distinction also appears directly in the anomaly: \(w_{\mathrm{br}}=\omega-n\mathbf1\), so

\[
w_{\mathrm{br}}-u=\frac{12n}{d}x-n\mathbf1.
\tag{21}
\]

After the ordinary glue is applied, its bracket-coordinate anomaly retains

\[
-\gamma n\,h(f)\mathbf1
\quad\text{modulo four or three}.
\tag{22}
\]

At three this need not vanish when \(3\nmid n\); at two it need not vanish when \(n\) is odd. Even when (22) vanishes, the scalar in (20) can remain nonintegral. Under the stated ordinary integral-lattice hypotheses every other term in (20) is integral. Its remaining vacuum scalar has valuation \(v_2(n)-2\) at two and \(v_3(n)-1\) at three.

The correction trace itself has the favorable CM factor (6). The unresolved issue is precisely its arithmetic transport together with the central term, rather than the existence of the ordinary nonvacuum vector.

## A finite vanishing branch

The maps (1) also give an obstruction that does not depend on choosing a lattice saturation. If \(n=1\), every weight-two primary trace vanishes, because the degree bound for \(R_u\) is negative. A weight-four primary trace is then a constant multiple of \(E_4\), and that constant is

\[
\operatorname{Tr}_{V_1}o(v).
\tag{23}
\]

Consequently, if \(n=1\) and \(V_1=0\), all weight-two and weight-four primary traces vanish. Odd-weight primary traces vanish by the action of \(-I\), and the genus-one Virasoro recursion and translation identity make their descendants through weight four vanish as well.

Thus, on this structural branch, every nonvacuum Virasoro-descendant correction supported through weight four is trace-invisible, even with rational coefficients or regular \(j\)-dependent coefficients. Such corrections cannot change the selected stress trace. This is a finite obstruction to this nonvacuum repair strategy, not a claim that the desired scalar trace-level descent is impossible.

The remaining mechanisms are therefore distinct: actual primary trace images can supply the correction ideal (10); actual ordinary glue can supply (18); and a trace-only construction can potentially absorb the central transport term without realizing an integral insertion. None of these implications may be substituted for the others.
