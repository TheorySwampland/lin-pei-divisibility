# Annular circle endpoint repair

Author derivation, batch 46. The [entry](../ENTRY.md) and current next step were reread. This is one bounded continuation of the [actual circle topology](annular-circle-tail-topology.md), restricted to its fixed divided-translation carrier.

A finite-rank endpoint correction repairs the annulus on this carrier. It preserves every original bottom zero-mode return, forms a semigroup, and sends each literal full vacuum circle to an explicit finite sum of circles with the same field labels. The coefficients are integral polynomials in the annulus parameter. This does not extend the construction to arbitrary two-state OPE sources.

## Fixed source and its remainder

Fix a positive physical weight \(d\), let \(P=U_d\), and retain the split Schwartz carrier

\[
\mathscr T=\left\{\sum_{j\ge0}I_jx_j:(x_j)\in s(P)\right\}
\subset E,\qquad I_j=D^{[j]}|_P.
\tag{1}
\]

The accepted coefficient maps satisfy \(\beta_jI_l=\delta_{jl}\). Put

\[
c_j=(-1)^j\binom{d+j-1}{j},\qquad
\mu(x)=\sum_{j\ge0}c_j\beta_j(x),\qquad
\pi=I_0\mu.
\tag{2}
\]

The sequence \(c_j\) has polynomial growth, so \(\mu:\mathscr T\to P\) is continuous. Since \(c_0=1\), one has

\[
\mu I_0=1,\qquad
\pi^2=\pi,\qquad
\operatorname{im}\pi=I_0P,\qquad
\ker\pi=\ker\mu.
\tag{3}
\]

If \(W\) is any original ordinary \(U\)-bottom and \(f=o_W|_P\), its return on every finite state in this carrier is exactly \(f\mu\), by the actual divided-translation identity. Thus \(\mu\) retains the full \(P\)-valued remainder before choosing a charged-bottom matrix or scalar trace.

## Exact finite circle module

For \(a\in P\), write \(a_j=I_ja\) and retain the literal full circles

\[
C_q(a,\mathbf1)
=\operatorname{Res}_w
\frac{(1+w)^d}{w^{q+2}}Y(a,w)\mathbf1,
\qquad q\ge0.
\tag{4}
\]

Their highest descendant is \(a_{q+1}\), with coefficient one:

\[
C_q(a,\mathbf1)
=\sum_{l=0}^{\min(d,q+1)}
\binom dl a_{q+1-l}.
\tag{5}
\]

The exact triangular inverse is

\[
\boxed{
I_ja-c_ja
=\sum_{s=0}^{j-1}c_{j-s-1}C_s(a,\mathbf1)
\qquad(j\ge1).
}
\tag{6}
\]

Indeed, if \(F_a(t)=\sum_{j\ge0}a_jt^j\), then

\[
(1+t)^dF_a(t)
=a+\sum_{q\ge0}C_q(a,\mathbf1)t^{q+1},
\qquad
(1+t)^{-d}=\sum_{j\ge0}c_jt^j.
\tag{7}
\]

Comparing coefficients proves (6) without division.

Let \(\mathscr T^{\mathrm{fin}}=\bigoplus_{j\ge0}I_jP\), and let \(\mathscr C^{\mathrm{fin}}\) be the span of all displayed circles, with \(a\in P\). Equations (5)–(7) give

\[
\boxed{
\mathscr C^{\mathrm{fin}}
=\ker(\mu|_{\mathscr T^{\mathrm{fin}}}),
\qquad
\mathscr T^{\mathrm{fin}}/\mathscr C^{\mathrm{fin}}\cong P.
}
\tag{8}
\]

There is an explicit witness for every finite remainder:

\[
x-I_0\mu(x)
=\sum_{j=1}^N\sum_{s=0}^{j-1}
c_{j-s-1}C_s(x_j,\mathbf1),
\qquad x=\sum_{j=0}^NI_jx_j.
\tag{9}
\]

For the supplied lattice \(P_R\), the same formulas hold over \(R\) on the labelled tower \(\bigoplus_jI_jP_R\). All coefficients are integers. This assertion concerns the original displayed source lattice; it does not identify it with a larger saturated intersection inside \(U_R\).

The closure is also exact:

\[
\boxed{\overline{\mathscr C^{\mathrm{fin}}}^{\,\mathscr T}
=\ker\mu.}
\tag{10}
\]

One inclusion follows from continuity of \(\mu\). For the other, truncate \(x\in\ker\mu\) to \(x^{\le N}\). Then
\[
x^{\le N}-I_0\mu(x^{\le N})\in\mathscr C^{\mathrm{fin}}
\]
by (9), and these corrected finite truncations converge to \(x\) in the Schwartz topology. This is closure of the same full vacuum-circle module, not a statement about every circle in \(U\).

## Corrected annulus

Let \(A_\rho=\rho^{L_0}|_{\mathscr T}\), initially for \(|\rho|<1\), and retain its actual physical weight:

\[
A_\rho I_ja=\rho^{d+j}I_ja.
\tag{11}
\]

Define

\[
\boxed{\widehat A_\rho=\pi+(1-\pi)A_\rho.}
\tag{12}
\]

This is a continuous finite-rank correction of the actual annulus:

\[
\widehat A_\rho-A_\rho
=I_0(\mu-\mu A_\rho).
\tag{13}
\]

On an original source coefficient it reads

\[
\boxed{
\widehat A_\rho I_ja
=\rho^{d+j}I_ja
+(1-\rho^{d+j})c_ja.
}
\tag{14}
\]

Thus the correction is a finite endpoint term on every finite labelled input. It has coefficients in \(\mathbb Z[\rho]\), with no new Gram inverse.

The exact identities are

\[
\mu\widehat A_\rho=\mu,\qquad
\widehat A_\rho I_0=I_0,\qquad
\boxed{\widehat A_\rho\widehat A_\sigma
=\widehat A_{\rho\sigma}.}
\tag{15}
\]

For the semigroup identity, use \(A_\rho\pi=\rho^d\pi\), hence
\((1-\pi)A_\rho\pi=0\). Expanding the product in (12) then leaves
\(\pi+(1-\pi)A_\rho A_\sigma\). The formulas also give \(\widehat A_0=\pi\) and \(\widehat A_1=1\), with the latter understood as the continuous endpoint action on the Schwartz carrier.

In particular \(f\mu\widehat A_\rho=f\mu\) for every original bottom return described above. The correction mixes physical weights through its finite base \(P\); it is not being identified with an unmodified geometric annulus or a vertex-algebra homomorphism.

## Explicit same-label circle witness

Define the integral polynomials

\[
\begin{aligned}
H_m^{(d)}(\rho)
&=[t^m]\left(\frac{1+t}{1+\rho t}\right)^d\\
&=\sum_{l=0}^{\min(d,m)}
\binom dl\,c_{m-l}\rho^{m-l}
\in\mathbb Z[\rho].
\end{aligned}
\tag{16}
\]

Then the corrected image of every full circle has the finite literal witness

\[
\boxed{
\widehat A_\rho C_q(a,\mathbf1)
=\sum_{s=0}^q
\rho^{d+s+1}H_{q-s}^{(d)}(\rho)
C_s(a,\mathbf1).
}
\tag{17}
\]

This keeps the same pair \((a,\mathbf1)\) and uses no circle index greater than the original \(q\).

To prove it, put \(\mathcal C_a(t)=\sum_{q\ge0}C_q(a,\mathbf1)t^{q+1}\). Equations (7) and (14) give the coefficient-finite formal identity

\[
\boxed{
\widehat A_\rho\mathcal C_a(t)
=\rho^d
\left(\frac{1+t}{1+\rho t}\right)^d
\mathcal C_a(\rho t).
}
\tag{18}
\]

Taking the coefficient of \(t^{q+1}\) proves (17). Equivalently, apply the integral reduction (6) to the finite state \((1-\pi)A_\rho C_q\).

For example,

\[
\begin{aligned}
\widehat A_\rho C_0(a,\mathbf1)
&=\rho^{d+1}C_0(a,\mathbf1),\\
\widehat A_\rho C_1(a,\mathbf1)
&=\rho^{d+2}C_1(a,\mathbf1)
+d(1-\rho)\rho^{d+1}C_0(a,\mathbf1).
\end{aligned}
\tag{19}
\]

The first identity cancels exactly the earlier naive-annulus defect
\(d\rho^d(1-\rho)o_W(a)\), by the retained endpoint in (14).

If \(\rho\in R\), every coefficient in (17) lies in \(R\). A fixed scalar clearing the original state label therefore clears the entire witness with no additional conductor. Formula (17) proves finite algebraic circle membership, rather than inferring it only from the vanishing returned matrix.

## Scope

The construction supplies an actual positive repair on the fixed divided-translation source: its finite circle quotient is \(P\), its completed kernel is \(\ker\mu\), and the corrected annulus preserves that quotient and the literal finite circle module.

It does not repair the earlier undamped divergent circle approximants by declaring their discarded endpoint zero. That endpoint is retained through \(\mu\). Nor does it prove the analogous statement for a pair \((a,b)\) with nonvacuum \(b\): the remainder map for such an evaluation kernel need not have an annulus-stable finite range, and the proof of (15) uses precisely that stability here. A further comparison must retain the actual kernel and its original source normalization.

The author check covers the triangular inverse, the explicit finite circle image and the semigroup law on source coefficients. A total of 728 exact checks passed for weights one through eight and circle indices through twelve, including parameters \(0,2/5,1\) and composition with \(3/7\). No independent review or divisibility conclusion is claimed.
