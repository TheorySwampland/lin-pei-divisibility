# Charged inserted fractional moment

Author derivation, 2026-10-27, batch 44, continuing from `6566892`. The [entry](../ENTRY.md) was reread in full, together with the current Next step. This note extends the [actual twisted-mode identity](charged-inserted-twisted-mode.md) to a finite moment that eliminates every neutral return and every higher charged coefficient. It transports that moment to the original selected Ward component. The prescribed neutral vacuum gives a further, nonhomogeneous moment with a character on its right side; removing the whole vacuum polynomial, together with the actual neutral weight-one vanishing, shortens the reconstruction by two samples.

The construction uses the actual magnetic twisted **columns**, not the physical permutation-twisted rows. It retains the regular product through its exact reconstruction from the same samples. Its projector has a sharp dyadic denominator, which is kept separate from the half-grid binomial denominator and from the conductor of the actual twisted products. No new divisibility of the original Ward scalar is asserted.

## Actual column and allowed sample

Keep \(h=nm\), \(N=2h\), \(A=\bigoplus_aU_{a,0}\), \(\gamma|_{U_{a,0}}=\zeta_m^a\), and the original \(r,J,Q,x_I,y^I\). Put

\[
K=3h-1,\qquad L=4h-1=2N-1,
\qquad d=\dim(M_1)_h.
\tag{1}
\]

For \(1\leq j<m\), use DLM's convention from the preceding note and the actual module

\[
g_j=\gamma^{-j}\otimes R,
\qquad
\mathcal M_j=A(\gamma^{-j})\otimes A(R),
\qquad
\alpha_j=\frac jm.
\tag{2}
\]

With \(T_U(a,b)=\zeta_m^{ab}\), the first factor restricts to

\[
\boxed{A(\gamma^{-j})\big|_U
=\bigoplus_aU_{a,-j}.}
\tag{3}
\]

For example, an input of magnetic charge \(c\) shifts \(U_{a,-j}\) to \(U_{a+c,-j}\), and its allowed mode indices have fraction \(cj/m\). This agrees with \(g_ju=\zeta_m^{-cj}u\). It does not assemble the row \(\bigoplus_bU_{a,b}\).

Write

\[
T_j(v)=\operatorname{Tr}_{\mathcal M_j}
o_{g_j}(v)q^{L_0-N},
\qquad
Z_j=\operatorname{Tr}_{\mathcal M_j}q^{L_0-N},
\tag{4}
\]

and retain the original unnormalized parity fields

\[
u_I^\epsilon=Qx_I+\epsilon Jx_I,
\qquad v^{I,\epsilon}=y^I+\epsilon ry^I.
\tag{5}
\]

Define the two actual trace polynomials

\[
P_j(t)=T_j(\mathcal W_Q(t)),
\qquad R_j(t)=T_j(\mathcal W_J(t)).
\tag{6}
\]

Their degree bounds are \(\deg P_j\leq K\), \(\deg R_j\leq L\). For every integer \(n\), set

\[
\epsilon_n=(-1)^n,\qquad
s_{j,n}=\alpha_j+\frac n2,
\qquad
H_{j,n}=P_j(s_{j,n})+(-1)^nR_j(s_{j,n}).
\tag{7}
\]

Every evaluation in (7) lies on its field's allowed mode grid. The preceding twisted commutator gives the literal source expression

\[
\boxed{
\begin{aligned}
H_{j,n}
&=(1-q^{s_{j,n}})A_{j,n},\\
A_{j,n}
&=\sum_I\operatorname{Tr}_{\mathcal M_j}
(u_I^{\epsilon_n})_{N-1+s_{j,n}}
(v^{I,\epsilon_n})_{N-1-s_{j,n}}
q^{L_0-N}.
\end{aligned}}
\tag{8}
\]

These are actual ordered fractional-mode returns with the original coevaluation. A negative \(s_{j,n}\) merely shifts the Laurent series in (8). For \(j\ne0\), none of the displayed \(s_{j,n}\) is zero. No fractional zero mode has been inserted.

## Finite paired recurrence

Let \(E\) shift the sample index by one, and put \(\Delta=E-1\). For fixed \(j\), write

\[
p(x)=P_j(\alpha_j+x/2),\qquad
q(x)=R_j(\alpha_j+x/2).
\tag{9}
\]

Then \(H_{j,n}=p(n)+(-1)^nq(n)\). On the second summand, \(E+1\) acts as minus the ordinary forward difference of \(q\). Consequently

\[
\boxed{\Delta^{K+1}(E+1)^{L+1}H_j=0.}
\tag{10}
\]

This is an order-\(K+L+2=7h\) recurrence with integer coefficients, leading coefficient one and constant coefficient \((-1)^{K+1}\). Every sample, in either direction, is therefore an integer combination of any consecutive block of \(7h\) samples. Separate interpolation of the two degree-\(L\) parity polynomials would use \(8h\) samples; (10) also uses the actual charged gap.

The recurrence is in the mode index. It is not a recurrence for character coefficients in the energy variable.

## Ward moment

For any \(\alpha\), define

\[
c_\ell(\alpha;K,L)
=[X^\ell](1+X)^{-2\alpha}(2+X)^{-L-1},
\qquad 0\leq\ell\leq K,
\tag{11}
\]

and the finite shift polynomial

\[
\mathscr L_{\alpha;K,L}(E)
=(E+1)^{L+1}
\sum_{\ell=0}^{K}c_\ell(\alpha;K,L)(E-1)^\ell
=\sum_{n=0}^{K+L+1}w_n(\alpha;K,L)E^n.
\tag{12}
\]

Then

\[
\boxed{P_j(0)
=\mathscr L_{\alpha_j;K,L}(E)H_{j,0}
=\sum_{n=0}^{K+L+1}w_n(\alpha_j;K,L)H_{j,n}.}
\tag{13}
\]

**Proof.** Put \(U=(E+1)^{L+1}H_j\). The alternating neutral polynomial is annihilated, so \(U=(2+\Delta)^{L+1}p\). On polynomials of degree at most \(K\), \(\Delta^{K+1}=0\), and

\[
p(-2\alpha_j)
=\left[(1+\Delta)^{-2\alpha_j}
(2+\Delta)^{-L-1}U\right]_{n=0}.
\tag{14}
\]

Truncating this exact nilpotent expansion gives (11)–(13). The left side is \(P_j(0)\). \(\square\)

Equivalently, the weights are the unique solution of the moment equations

\[
\boxed{
\begin{aligned}
\sum_nw_n(\alpha+n/2)^a&=\delta_{a0},
&&0\leq a\leq K,\\
\sum_n(-1)^nw_n(\alpha+n/2)^b&=0,
&&0\leq b\leq L.
\end{aligned}}
\tag{15}
\]

The block evaluation is invertible in characteristic zero: a zero block gives a zero sequence by (10), and its even and odd subsequences then force both polynomials to vanish. Thus the original Ward trace is isolated without dropping a higher charged or neutral return. One can start at any integer \(n_0\): replace \(-2\alpha\) in (11) by \(-2\alpha-n_0\), and use \(H_{j,n_0},\ldots,H_{j,n_0+K+L+1}\). This permits a block adapted to actual spectral zeros.

## Prescribed vacuum moment

The original coevaluation gives

\[
\sum_I(Jx_I)_{2N-1}y^I=d\mathbf1.
\tag{16}
\]

Hence the entire vacuum contribution to \(R_j(t)\), in its original ordinary-mode expansion, is

\[
\boxed{R_j^{\mathrm{vac}}(t)
=2d\binom{N+t-1}{L}Z_j.}
\tag{17}
\]

In particular \([t^L]R_j(t)=2dZ_j/L!\). Applying one less neutral annihilator than in (10) gives

\[
\boxed{
\Delta^{K+1}(E+1)^LH_{j,n}
=(-1)^{n+K+L+1}2^{K+2-L}dZ_j.}
\tag{18}
\]

Indeed, \((E+1)^L((-1)^nq(n))=(-1)^{n+L}\Delta^Lq(n)\), and the latter difference is \(2^{1-L}dZ_j\). Each subsequent \(\Delta\) multiplies the alternating constant by \(-2\). The charged polynomial is killed by \(\Delta^{K+1}\).

For the uniform bounds (1), this is the integral-coefficient relation

\[
\boxed{
2^{h-2}\Delta^{3h}(E+1)^{4h-1}H_{j,n}
=(-1)^{n+h-1}dZ_j.}
\tag{19}
\]

It is a specified character return, not a homogeneous zero. In particular, if a scalar \(c\) clears the relevant coefficients of every \(H_{j,n}\) in this block over a DVR above two, (19) forces the same coefficients of \(cdZ_j\) to lie in \(2^{h-2}R\). This is an actual constraint on any proposed conductor for the fractional returns.

There is a companion highest charged moment,

\[
\Delta^K(E+1)^{L+1}H_{j,n}
=2^{L+1-K}T_j(\mathcal W_{Q,K}).
\tag{20}
\]

The factorial cancels in this finite difference. If the proven odd-\(h\) state vanishing lowers the charged degree to \(K=3h-2\), all formulas with general \(K\) remain valid. In (18), the vacuum coefficient then becomes \(2^{1-h}\), so its integral clearing factor is \(2^{h-1}\).

One may remove the whole known vacuum channel, rather than only its leading coefficient. Put

\[
\widehat H_{j,n}
=H_{j,n}
-2d(-1)^n\binom{N+\alpha_j+n/2-1}{L}Z_j.
\tag{21}
\]

The neutral weight-one coefficient also vanishes as an actual state. To see this, write

\[
c_{J,w}=\sum_I(Jx_I)_{2N-w-1}y^I,
\qquad \mathscr C_J(z)=\sum_{w\geq0}c_{J,w}z^w.
\]

The actual skew relation is \(\mathscr C_J(z)=e^{zT}(R\otimes R)\mathscr C_J(-z)\), where \(T\) is total translation. Since \(c_{J,0}=d\mathbf1\), its weight-one coefficient gives \(c_{J,1}=-(R\otimes R)c_{J,1}\). But \(c_{J,1}\in(U\otimes U)_1\), and \(R|_U=r_0\) fixes \(U_1=(V_1)_{\mathrm{diag}}\) pointwise. Hence \(c_{J,1}=0\). This state vanishing adds no conductor.

Consequently \(\widehat H_{j,n}=P_j(s_{j,n})+(-1)^n(R_j-R_j^{\mathrm{vac}})(s_{j,n})\), and the second polynomial has degree at most \(L-2\). Thus

\[
\boxed{
P_j(0)=\sum_{n=0}^{K+L-1}
w_n(\alpha_j;K,L-2)
\left[
H_{j,n}-2d(-1)^n\binom{N+\alpha_j+n/2-1}{L}Z_j
\right].}
\tag{22}
\]

This uses \(7h-2\) samples under the uniform bounds; the reduced recurrence is \(\Delta^{K+1}(E+1)^{L-1}\widehat H_j=0\). The character term and its half-grid binomial coefficients remain explicit.

## Original selected component

Let \(x_{a,b},y_{a,b},z_{a,b}\) denote the actual Ward functions of the [inserted modular transform](charged-inserted-modular-transform.md), with Ward weight \(L\). The column identification (3) gives

\[
P_j(0)=\sum_a(y_{a,-j}+z_{a,-j}).
\tag{23}
\]

The exact \(S_U\otimes S_{\mathrm{ins}}\) law therefore yields

\[
\boxed{
x_{1,0}|_LS
=\frac1{2m}\sum_{j=1}^{m-1}\zeta_m^jP_j(0)
=\frac1{2m}\sum_{j=1}^{m-1}\zeta_m^j
\sum_{n=0}^{K+L+1}w_n(\alpha_j;K,L)H_{j,n}.}
\tag{24}
\]

The omitted \(j=0\) column sum is zero by charge conjugation and odd Ward weight: its summands at \(a\) and \(-a\) cancel. Equation (24) uses magnetic columns before applying the modular transport; it does not identify them with physical rows.

One can replace the inner sum in (24) by the complete vacuum-subtracted expression (22). In particular the original scalar has the exact transported moment representation

\[
\boxed{
b_{N-1}=[q^0]\left\{\left(
\frac1{2m}\sum_{j=1}^{m-1}\zeta_m^j
\mathscr L_{\alpha_j;K,L}(E)H_{j,0}
\right)\big|_LS^{-1}\right\}.}
\tag{25}
\]

The slash acts on the whole isolated Ward function. The individual sampled functions have mixed square-bracket weights, so they are not separately assigned weight \(L\). The factor \(1/2\) is exactly the reflection modular matrix factor. At the actual operator level, \(P_j(0)/2=T_j(\mathcal C_{Q,0})\); it is not removed by replacing the target with a doubled selector difference.

## Regular return retained

The finite block also reconstructs both complete singular polynomials. In (11), replace \(-2\alpha\) by \(2(t-\alpha)\) to obtain \(P_j(t)\). To obtain \(R_j(t)\), apply the same formula to \((-1)^nH_{j,n}\) and interchange \(K,L\).

For \(j\ne0\), both twist eigenvalues \(\mu_\epsilon=\epsilon\zeta_m^j\) are nontrivial. The exact DLM relation from the preceding note is consequently

\[
\boxed{
T_j(\mathcal S_{\epsilon,-1})
=\sum_{a=0}^{L}
\mathsf Q_{a+1}(\mu_\epsilon,1;\tau)
\,a![t^a]\bigl(P_j(t)+\epsilon R_j(t)\bigr).}
\tag{26}
\]

Here \(\mathcal S_{\epsilon,-1}=\mathcal W_{Q,-1}+\epsilon\mathcal W_{J,-1}\) retains the genuine regular kernel
\((1+z)^{N-1}/\log(1+z)\). Substituting the finite reconstructions into (26) eliminates that regular trace in favor of the same actual mode block, with its full \(\mathsf Q\)-coefficient functional. It has not been set to zero or discarded. Its arithmetic denominators are not inferred from those of the Ward projector alone.

## Exact conductor separation

Let \(R\) be a DVR above two or three, containing the tame roots of unity, and retain the original source scalar \(c=\pi^\delta\). Three different denominator calculations occur here.

First, the projector itself has the explicit coefficients

\[
c_\ell
=\sum_{a=0}^{\ell}
\frac{(-1)^a\binom{L+a}{a}}{2^{L+1+a}}
\binom{-2\alpha}{\ell-a}.
\tag{27}
\]

Since \(\alpha=j/m\) is integral at two and three, every \(\binom{-2\alpha}{r}\) is integral at those primes. Hence all \(w_n\) are integral at three. At two, their exact coefficient ideal is

\[
\boxed{
(w_0,\ldots,w_{K+L+1})
=2^{-\nu(K,L)}R,
\qquad
\nu(K,L)=\max_{0\leq a\leq K}
\left(L+1+a-v_2\binom{L+a}{a}\right).}
\tag{28}
\]

To prove sharpness, multiplication by \((1+X)^{-2\alpha}\) is an integral unitriangular change on truncated series through degree \(K\). Thus it preserves the coefficient ideal of \((2+X)^{-L-1}\). Passing from the coefficients \(c_\ell\) to the polynomial (12) also preserves that ideal: its monic highest terms permit integral recovery of the \(c_\ell\) from the top down. This proves (28). The same reasoning applies to any starting index \(n_0\).

No universal use of extra samples lowers (28): by the integral recurrence (10), every additional sample is already an integral combination of the chosen block. An improvement must therefore use additional actual source relations, such as the prescribed vacuum relation or spectral zeros. The vacuum-subtracted projector in (22), using the actual neutral weight-one vanishing, has the corresponding exact exponent \(\nu(K,L-2)\).

Second, a sample is itself a fractional evaluation of the original integer-valued state polynomial. In ordinary modes write

\[
\mathcal S_\epsilon(t)
=\sum_{a=0}^{L}\binom{N+t-1}{a}\mathcal K_{\epsilon,a},
\qquad
\mathcal K_{\epsilon,a}=\sum_I(u_I^\epsilon)_a v^{I,\epsilon}.
\tag{29}
\]

At three all the binomial coefficients in (29), evaluated at \(t=\alpha+n/2\), are integral. At two the same is true for even \(n\); for odd \(n\), every factor in the falling numerator has valuation \(-1\), giving the exact scalar formula

\[
\boxed{
v_2\binom{N+\alpha+n/2-1}{a}
=-a-v_2(a!)\qquad(n\text{ odd}).}
\tag{30}
\]

Thus a sufficient universal binomial clearing factor for an odd sample is \(2^{L+v_2(L!)}\), before using cancellations of actual state coefficients. This cost is separate from \(\nu(K,L)\). After the entire vacuum subtraction (21) and the actual weight-one vanishing, the remaining ordinary-mode polynomial has degree at most \(L-2\), so its corresponding binomial bound is \(2^{L-2+v_2((L-2)!)}\). The displayed character subtraction must still be performed exactly.

Third, integer-valued dependence on \(t\) does not imply integral monomial or square-bracket coefficients. The exact conversion retained in (26) is

\[
\boxed{
\mathcal S_{\epsilon,r}
=r!\sum_{a=r}^{L}
[t^r]\binom{N+t-1}{a}\,\mathcal K_{\epsilon,a}.}
\tag{31}
\]

The scalar entries in (31) have denominators dividing \(a!/r!\). Their actual finite conversion cost can be recorded as

\[
\sigma_p^{[\ ]}
=\max_{0\leq r\leq a\leq L}
\left(-v_p\left(r![t^r]\binom{N+t-1}{a}\right)\right)_+,
\tag{32}
\]

with zero entries omitted. Omitting \(r!\) gives the monomial conversion cost instead. These costs can be nonzero at three. No such conversion is used to claim integrality of (13), (22), or (24): those moment identities work directly with the integer-valued family. If the regular relation (26) is used arithmetically, its conversion matrix and \(\mathsf Q\)-coefficients must both be retained.

None of (28), (30), or (32) supplies an integral action of the original states on \(\mathcal M_j\). Any extra conductor for the actual traces of \(\mathcal K_{\epsilon,a}\), or for the actual products \(A_{j,n}\), is separate from these explicit scalar costs. In particular the original conductor \(c\) is never silently enlarged to clear all twisted modules.

For a precise dyadic Ward test, put \(v_n=2^{\nu(K,L)}w_n\). These coefficients are integral and generate the unit ideal. The finite identity gives

\[
\boxed{
c\,T_j(\mathcal C_{Q,0})\in R
\quad\Longleftrightarrow\quad
c\sum_nv_nH_{j,n}\in2^{\nu(K,L)+1}R,}
\tag{33}
\]

coefficient by coefficient wherever the trace coefficients lie in the chosen coefficient field. This is an exact congruence on specified actual fractional returns at the original normalization. It is not the assertion that those returns are integral. At three, two is a unit and the projector is integral, so no scalar projector or half-grid factor is added; the actual twisted-return conductor remains necessary.

The new source information is the finite moment (13), its original-component transport (24)–(25), the fixed character moment (18)–(19), and the complete vacuum subtraction (22). The finite reconstruction also keeps the regular term through (26). These identities can incorporate an independently established spectral zero or source relation; the formal modular carrier alone does not supply them as relations among actual mode products.

An exact rational calculation checked the new projector moment equations and denominator formula in 15 abstract polynomial cases, and the vacuum sign and power in three such cases. These were checks of the new finite formulas, not a VOA-family scan or an independent review.
