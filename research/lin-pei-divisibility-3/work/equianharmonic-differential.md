# Differential normalization of the equianharmonic cover

For the cover

\[
\mathcal C:\quad y^3=x(x-1),
\qquad
\omega_{\mathrm{cov}}=\frac{dx}{y^2},
\]

the differential specified in the cover equation is three times the differential of the minimal rational Weierstrass model. Consequently its algebraic modular discriminant is \(-3^{-9}\), not \(-27\). After an explicit good-reduction extension at three, its ratio to a Néron differential has valuation \(3/4\).

All factors below are derived from this curve and its differentials. They do not fix a scalar in a twist-fusion isomorphism.

## Minimal model

Put \(U=y\), \(V=x\), and choose the point at infinity as the identity. Then

\[
E:\quad V^2-V=U^3,
\qquad
\omega_{\min}=\frac{dU}{2V-1}.
\tag{1}
\]

The Weierstrass coefficients are \([0,0,-1,0,0]\), giving

\[
b_2=b_4=b_8=0,\quad b_6=1,
\qquad c_4=0,\quad c_6=-216,\quad\Delta_{\min}=-27,\quad j=0.
\tag{2}
\]

This equation is integral and minimal over \(\mathbb Q\). Away from three its discriminant is a unit. At three its valuation is \(3<12\), so an integral change to a smaller discriminant is impossible: valuations of discriminants of isomorphic Weierstrass models differ by a multiple of twelve.

Differentiating \(y^3=x(x-1)\) gives

\[
3y^2\,dy=(2x-1)\,dx,
\qquad
\boxed{\omega_{\mathrm{cov}}=3\omega_{\min}.}
\tag{3}
\]

The reduced minimal equation \(V'^2+V'=U^3\), with \(V'=-V\), changes \(\omega_{\min}\) by a sign. We retain (1) to fix that sign.

For a differential \(\omega\), use the algebraic convention

\[
\Delta(E,a\omega)=a^{-12}\Delta(E,\omega).
\tag{4}
\]

Thus

\[
\boxed{\Delta(E,\omega_{\mathrm{cov}})=-3^{-9}.}
\tag{5}
\]

The coordinate and differential scaling convention agrees with the [SageMath Weierstrass-isomorphism documentation](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/weierstrass_morphism.html): for \(U=\alpha+u^2X\), \(V=t+u^3Y\), the pullback of the new standard differential is \(u\omega_{\min}\).

## Explicit good reduction at three

Normalize \(v_3(3)=1\). Choose

\[
\beta^2=-3,\qquad
\alpha^3=-\frac14,\qquad
u^2=-\beta\alpha.
\tag{6}
\]

One concrete field of definition is

\[
K=\mathbb Q_3(s,\gamma),
\qquad s^3=2,\quad \gamma^4=-3,
\qquad
\alpha=-s^{-2},\quad\beta=\gamma^2,\quad u=\gamma/s.
\tag{7}
\]

This is a totally ramified extension of degree twelve. The quartic is Eisenstein; \(s+1\) satisfies the Eisenstein cubic \(T^3-3T^2+3T-3\). The resulting value group contains \(1/4\) and \(1/3\), so the ramification degree of the degree-twelve compositum is twelve.

Apply the change of variables

\[
U=\alpha+u^2X,\qquad V-\frac12=u^3Y.
\]

Direct expansion gives

\[
\boxed{E_{\mathrm{good}}:\quad Y^2=X^3+\beta X^2-X.}
\tag{8}
\]

Indeed, \(3\alpha/u^2=\beta\), \(3\alpha^2/u^4=-1\), and \(\alpha^3+1/4=0\). Its invariants are

\[
c_4'=0,\qquad c_6'=-96\beta,\qquad
\boxed{\Delta_{\mathrm{good}}=16.}
\tag{9}
\]

Modulo the maximal ideal, (8) becomes \(Y^2=X^3-X\), which is nonsingular in characteristic three. Hence
\(\omega_{\mathrm{good}}=dX/(2Y)\) is a Néron differential over \(\mathcal O_K\).

The exact differential and discriminant comparisons are

\[
\boxed{
\begin{aligned}
u^{12}&=-\frac{27}{16},&
v_3(u)&=\frac14,\\
\omega_{\min}&=u^{-1}\omega_{\mathrm{good}},&
\omega_{\mathrm{cov}}&=\frac3u\,\omega_{\mathrm{good}},\\
v_3(\omega_{\min}/\omega_{\mathrm{good}})&=-\frac14,&
v_3(\omega_{\mathrm{cov}}/\omega_{\mathrm{good}})&=\frac34.
\end{aligned}}
\tag{10}
\]

With the integral valuation on \(K\), normalized by \(v_K(3)=12\), the last two valuations are \(-3\) and \(9\). Different choices of the roots in (6) change the displayed comparisons by units and roots of unity; the stated choices retain the exact signs in (8)–(10).

The three ramification points coalesce in the special fiber of this good model. The two finite points become

\[
(X,Y)=\left(\frac1\beta,\ \pm\frac1{2u^3}\right).
\tag{11}
\]

Their coordinate valuations are \(-1/2\) and \(-3/4\), so both reduce to the point at infinity, as does the original point at infinity. This is a concrete reason not to regard the three prescribed branch coordinates as disjoint integral parameters after reduction.

## Prescribed branch coordinate

Let \(\zeta=e^{2\pi i/3}\), or its chosen algebraic counterpart, and retain constants

\[
\epsilon_0^3=-1,\qquad\epsilon_1^3=\epsilon_\infty^3=1.
\]

For

\[
t_0=x^{1/3},\qquad
t_1=(x-1)^{1/3},\qquad
t_\infty=x^{-1/3},
\]

the exact local expressions are

\[
\begin{array}{c|c|c}
\text{point}&y&\omega_{\mathrm{cov}}\\ \hline
0&
\epsilon_0t_0(1-t_0^3)^{1/3}&
3\epsilon_0^{-2}(1-t_0^3)^{-2/3}\,dt_0\\
1&
\epsilon_1t_1(1+t_1^3)^{1/3}&
3\epsilon_1^{-2}(1+t_1^3)^{-2/3}\,dt_1\\
\infty&
\epsilon_\infty t_\infty^{-2}(1-t_\infty^3)^{1/3}&
-3\epsilon_\infty^{-2}(1-t_\infty^3)^{-2/3}\,dt_\infty
\end{array}
\tag{12}
\]

Every fractional-power series in this table has constant term one. Thus the leading differential factors are

\[
h_0=3\epsilon_0^{-2},\qquad
h_1=3\epsilon_1^{-2},\qquad
h_\infty=-3\epsilon_\infty^{-2}.
\tag{13}
\]

For \(\epsilon_0=-1\), \(\epsilon_1=\epsilon_\infty=1\), they are \(3,3,-3\). In general,

\[
h_0h_1h_\infty
=-27(\epsilon_0\epsilon_1\epsilon_\infty)^{-2}.
\tag{14}
\]

These phases should be retained when a later construction raises the factors to fractional conformal weights. They disappear from twelfth powers.

The global differential whose leading coefficient in the indicated \(t_i\) is one is

\[
\omega_0=\epsilon_0^2\omega_{\min},\qquad
\omega_1=\epsilon_1^2\omega_{\min},\qquad
\omega_\infty=-\epsilon_\infty^2\omega_{\min}.
\tag{15}
\]

Each satisfies \(\Delta(E,\omega_i)=-27\). Relative to the good Néron differential, these branch-normalized differentials have valuation \(-1/4\); equivalently, the leading coefficient of \(\omega_{\mathrm{good}}\) in every \(t_i\) has valuation \(1/4\).

The higher coefficients retain a further wild denominator. In the expansion of \(\omega_{\mathrm{cov}}/dt_i\), the coefficient of \(t_i^{3r}\), up to its sign and root of unity, is

\[
3\,\frac{(2/3)_r}{r!}
=3^{1-r}\frac{\prod_{j=0}^{r-1}(3j+2)}{r!},
\qquad
\boxed{v_3=1-r-v_3(r!).}
\tag{16}
\]

For \(\omega_{\min}\) the valuation is \(-r-v_3(r!)\); for \(\omega_{\mathrm{good}}\) it is \(1/4-r-v_3(r!)\). Thus the leading factor alone must not be promoted to coefficientwise integral control of the branch-coordinate expansion.

The corresponding local Abel coordinate for \(\omega_{\mathrm{good}}\), chosen to vanish at the branch point, is obtained by replacing each \((1\mp t^3)^{-2/3}dt\) in (12) by

\[
H_\mp(t)=
\sum_{r\ge0}\frac{(\pm1)^r(2/3)_r}{r!(3r+1)}t^{3r+1},
\qquad
H_-(t)=t+\frac{t^4}{6}+\frac{5t^7}{63}+\frac{4t^{10}}{81}+\cdots.
\tag{16a}
\]

Its prefactor is \(u\epsilon_0^{-2}\), \(u\epsilon_1^{-2}\), or \(-u\epsilon_\infty^{-2}\), respectively. Since \(3r+1\) is a three-adic unit, integration introduces no further three-adic valuation loss. This fixes the full formal coordinate comparison, not only its tangent.

The deck map \(y\mapsto\zeta y\) acts on these local parameters by \(t_i\mapsto\zeta t_i\), and
\(\omega_{\mathrm{cov}}\mapsto\zeta^{-2}\omega_{\mathrm{cov}}=\zeta\omega_{\mathrm{cov}}\).

## Complex period convention

On the interval \(0<x<1\), choose \(y=-[x(1-x)]^{1/3}\). Then

\[
\Omega=\int_0^1\omega_{\mathrm{cov}}
=B\!\left(\frac13,\frac13\right)
=\frac{\Gamma(1/3)^2}{\Gamma(2/3)}
=\frac{\sqrt3\,\Gamma(1/3)^3}{2\pi}.
\tag{17}
\]

The last equalities are Euler's [beta integral](https://dlmf.nist.gov/5.12.E1) and the [gamma reflection formula](https://dlmf.nist.gov/5.5.E3).

If \(\gamma\) is this path and \(g\) is the deck map, the closed cycle \(\gamma-g\gamma\) has period \((1-\zeta)\Omega\). Together with its deck translate it gives the usual homology basis from the three-sheeted cut presentation. Hence a basis with period ratio \(\tau=\zeta\) is

\[
\begin{aligned}
\Lambda_{\mathrm{cov}}
&=\Omega_{\mathrm{cov}}(\mathbb Z+\zeta\mathbb Z),
&\Omega_{\mathrm{cov}}&=(1-\zeta)\Omega,\\
\Lambda_{\min}
&=\Omega_{\min}(\mathbb Z+\zeta\mathbb Z),
&\Omega_{\min}&=\frac{1-\zeta}{3}\Omega
=\frac{\Omega}{1-\zeta^2}.
\end{aligned}
\tag{18}
\]

Here \(\Omega_{\min}\) is the chosen complex basis period, not the real period. The positive real periods are \(\Omega\) for \(\omega_{\min}\) and \(3\Omega\) for \(\omega_{\mathrm{cov}}\). Under the good-reduction change, the corresponding complex basis period for \(\omega_{\mathrm{good}}\) is \(u\Omega_{\min}\).

With \(q=e^{2\pi i\tau}\) and \(\Delta(\tau)=q\prod_{m\ge1}(1-q^m)^{24}\), the algebraic/analytic convention is

\[
\Delta(E,\omega)=
\left(\frac{2\pi}{\Omega_\omega}\right)^{12}\Delta(\tau).
\tag{19}
\]

Since \((1-\zeta)^{12}=3^6\), equations (2) and (18) yield the exact CM value

\[
\boxed{
\Delta(\zeta)
=-\frac{\Omega^{12}}{27(2\pi)^{12}}
=-\frac{27\,\Gamma(1/3)^{36}}{(2\pi)^{24}}.
}
\tag{20}
\]

Replacing \(2\pi\) by \(2\pi i\) in (19) changes nothing in weight twelve. Shifting \(\tau=\zeta\) to \(\zeta+1\) also leaves \(\Delta\) unchanged.

## Hodge coefficient at central charge \(24n\)

The normalized character form is

\[
f_V=\Delta^nP_V(j).
\]

Its algebraic evaluation on this \(j=0\) curve is therefore

\[
\boxed{
\begin{array}{c|c|c}
\text{differential}&f_V(E,\omega)&
v_3\text{ of the factor multiplying }P_V(0)\\ \hline
\omega_{\mathrm{cov}}&
(-1)^n3^{-9n}P_V(0)&-9n\\
\omega_{\min}\text{ or any }\omega_i\text{ of (15)}&
(-1)^n3^{3n}P_V(0)&3n\\
\omega_{\mathrm{good}}&
2^{4n}P_V(0)&0
\end{array}}
\tag{21}
\]

These are the exact curve/differential factors available for a comparison \(\kappa=C_nP_V(0)\). Any additional factor from a twist-fusion identification or its local state normalization must be specified separately and combined with (12)–(16); it is not determined by \(j=0\) alone.

A single Sage calculation with \([0,0,-1,0,0]\) returned discriminant \(-27\), conductor \(27\), and real period \(5.2999162508563498719\ldots\), agreeing with (2) and (17). The exact identities above follow from the displayed algebraic transformations and period integrals.

## Unramified attachment node

The collision tail has a different marked configuration from the three ramification points. Let its base coordinate be \(X_{\mathrm{tail}}\), with branch values \(-1,0,1\) and three unramified attachment points over infinity. The map

\[
x=\frac{X_{\mathrm{tail}}+1}{2X_{\mathrm{tail}}},
\qquad
q_{\mathrm{node}}=\frac1{X_{\mathrm{tail}}}=2x-1
\tag{22}
\]

sends the branch values to \(0,\infty,1\), and the attachment points to \(x=1/2\). These three points are

\[
P_j=(U,V)=\left(\zeta^j\alpha,\frac12\right),
\qquad j=0,1,2.
\tag{23}
\]

They are the three nonzero two-torsion points of (1), because negation is \((U,V)\mapsto(U,1-V)\).

Under (8), they become \((X,Y)=(r_j,0)\), where

\[
\boxed{
r_j=\frac{1-\zeta^j}{\beta},
\qquad
r_0=0,\quad
r_1=\frac{-\beta-1}{2},\quad
r_2=\frac{-\beta+1}{2}.
}
\tag{24}
\]

Here \(\zeta=(-1+\beta)/2\). The three reductions are \(0,1,2\), so these marked sections remain distinct in the good special fiber. They must not be confused with the ramification points in (11).

Write \(Q(X)=X^3+\beta X^2-X\). At the marked sections,

\[
Q'(r_j)=-\zeta^{2j}\in\mathcal O_K^\times.
\tag{25}
\]

Thus \(Y\) is an integral étale local parameter at every \(P_j\). Since

\[
q_{\mathrm{node}}=2V-1=2u^3Y,
\qquad
\omega_{\mathrm{good}}=\frac{dY}{Q'(X)},
\]

the exact tangent comparison is

\[
\boxed{
\left.\frac{dq_{\mathrm{node}}}{\omega_{\mathrm{good}}}\right|_{P_j}
=2u^3Q'(r_j)=-2u^3\zeta^{2j},
\qquad
v_3\!\left(\frac{dq_{\mathrm{node}}}{\omega_{\mathrm{good}}}\right)=\frac34.
}
\tag{26}
\]

The derivative \(Q'(r_j)\) multiplies \(2u^3\); it does not divide it.

The complete expansions are obtained without inversion of an unspecified power series:

\[
\begin{aligned}
U_j(q)&=\zeta^j\alpha(1-q^2)^{1/3},\\
\omega_{\mathrm{cov}}
&=\frac{\zeta^{-2j}}{2\alpha^2}(1-q^2)^{-2/3}\,dq,\\
\omega_{\mathrm{good}}
&=-\frac{\zeta^{-2j}}{2u^3}(1-q^2)^{-2/3}\,dq\\
&=\boxed{-\zeta^{-2j}(1+3\beta Y^2)^{-2/3}\,dY}.
\end{aligned}
\tag{27}
\]

In the last identity \(q=2u^3Y\) and \(4u^6=-3\beta\). Therefore the coefficient of \(q^{2r}dq\) in \(\omega_{\mathrm{good}}\) has valuation

\[
-\frac34-r-v_3(r!),
\tag{28}
\]

whereas the coefficient of \(Y^{2r}dY\) has valuation

\[
\boxed{
\frac r2-v_3(r!)=\frac{s_3(r)}2\ge0,
}
\tag{29}
\]

with \(s_3(r)\) the sum of the base-three digits of \(r\). The equality follows from Legendre's formula \(v_3(r!)=(r-s_3(r))/2\). Every positive-degree coefficient is divisible by an element of valuation at least \(1/2\).

The entire local algebraic chart is integral as well. Indeed,

\[
X_j(Y)=
\frac{\zeta^j\alpha(1+3\beta Y^2)^{1/3}-\alpha}{u^2}
=r_j-\zeta^jY^2+\zeta^j\beta Y^4+\cdots.
\tag{30}
\]

For \(r\ge1\), the coefficient of \(Y^{2r}\) has valuation
\((s_3(r)-1)/2\ge0\). Hence the unbounded denominators in the original \(q_{\mathrm{node}}\)-coordinate are exactly compensated by its nonunit tangent scale \(2u^3\) when one passes to the integral algebraic parameter \(Y\).

Integrating to an additive Abel coordinate is a separate step. Its \(Y^{2r+1}\) coefficient has valuation

\[
\frac{s_3(r)}2-v_3(2r+1).
\tag{31}
\]

For \(r=(3^m-1)/2\), this is \(-m/2\). Thus the good differential and algebraic marked-node chart are integral, while the Abel logarithm is not coefficientwise integral.

Finally, the exact products of the leading factors are

\[
\boxed{
\begin{aligned}
\prod_{j=0}^2
\left.\frac{\omega_{\mathrm{cov}}}{dq_{\mathrm{node}}}\right|_{P_j}
&=2,\\
\prod_{j=0}^2
\left.\frac{dq_{\mathrm{node}}}{\omega_{\mathrm{good}}}\right|_{P_j}
&=-8u^9,\\
(-8u^9)^4&=-3^9.
\end{aligned}}
\tag{32}
\]

The attachment-node product in the cover differential is therefore a three-adic unit, unlike the branch-coordinate product \(-27\) in the canonical choices of (14). Equations (26)–(32) give the arithmetic marked-node normalization available for the Jacobi or sewing comparison.
