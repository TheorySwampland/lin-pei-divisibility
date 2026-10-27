# Formal permutation circle source

Research date: 2026-10-27, batch 43. The [entry](../ENTRY.md) and current next step were read in full. The full formal-parameter kernel from the [permutation circle return](permutation-circle-return.md) has an explicit actual Fourier tensor source. Every parameter coefficient is a finite combination of generalized twisted circles, with denominators supported only on the unit permutation length. The complete source lands exactly in the single-slot tensor image, where the previously proved return gives a uniform family of original full-circle witnesses.

This extends the constant-parameter identity to all parameter orders. It does not identify a magnetic charged remainder with this tensor source. No primary projection, inverse state Gram matrix, or division by a growing circle index is used.

## Actual source presentation

Retain the actual fully coordinate-stable order \(A\) over the characteristic-zero DVR \(R\), and fix a positive integer \(m\in R^\times\). Work over the allowed unramified extension containing \(\zeta=\zeta_m\). Let \(T_A=A^{\otimes m}\), with the cyclic permutation \(g\). For homogeneous \(u\in A_h\) and any actual state \(v\in A\), put

\[
\begin{aligned}
\mathsf S(u)&=\sum_{j=0}^{m-1}u^{(j)},\\
U_r(u)&=\sum_{j=0}^{m-1}\zeta^{-jr}u^{(j)},\\
V_{-r}(v)&=\sum_{j=0}^{m-1}\zeta^{jr}v^{(j)}.
\end{aligned}
\tag{1}
\]

Thus \(U_0(u)=\mathsf S(u)\) and \(V_0(v)=\mathsf S(v)\). Define the actual generalized tensor circles by

\[
\begin{aligned}
\mathfrak C_{0,q}(u,v)
&=\operatorname{Res}_z
 \frac{(1+z)^h}{z^{q+2}}
 Y(\mathsf S(u),z)\mathsf S(v),\\
\mathfrak C_{r,q}(u,v)
&=\operatorname{Res}_z
 \frac{(1+z)^{h-1+r/m}}{z^{q+1}}
 Y(U_r(u),z)V_{-r}(v),
&&1\le r<m,
\end{aligned}
\qquad q\ge0.
\tag{2}
\]

These are finite actual states. We use the full generalized twisted-circle presentation, which includes these residue forms for actual homogeneous \(g\)-eigenlabels. The witness below uses the residues themselves; translation is handled by the supplied integral Hasse identities. No assertion that every higher-index residue is generated integrally by only the ordinary \(q=0\) twisted circles is needed.

The fractional powers in (2) have coefficients in \(\mathbb Z[1/m]\subset R\). One can construct \(w=(1+z)^{1/m}\) coefficientwise from \(w^m=1+z\), \(w(0)=1\): the coefficient at each new order is solved by dividing only by \(m\). Integral powers of \(w\), including negative powers, give all fractional factors in (2). The Hasse creation identity is likewise integral:

\[
Y(u,z)\mathbf1=\sum_{d\ge0}z^dT^{(d)}u.
\tag{3}
\]

## Uniform source formula

Set

\[
\begin{aligned}
w&=(1+z)^{1/m},&
f_m(z)&=w-1,\\
\gamma(t)&=(1+t)^m-1,&
\sigma_j(t)&=\sum_{b=0}^{j-1}(1+t)^b
\quad(j\ge1).
\end{aligned}
\tag{4}
\]

In particular \(\gamma=t\sigma_m\), \(\sigma_m(0)=m\), and \(\gamma\) has parameter order one. The target kernel and its actual residue family are

\[
\begin{aligned}
\mathcal K_m(z,t)
&=\frac1{m w^{m-1}(w-1)(w-1-t)},\\
\mathcal H_m(u,v;t)
&=\operatorname{Res}_z
 (1+z)^h\mathcal K_m(z,t)Y(u,z)v.
\end{aligned}
\tag{5}
\]

Every inverse involving \(t\) is expanded first in \(t\), so the kernel belongs to \(R((z))[[t]]\).

Define the actual Fourier source

\[
\boxed{
\begin{aligned}
\mathfrak F_m(u,v;t)
=\frac1m\sum_{q\ge0}\gamma(t)^q
\Bigg\{&
\sigma_m(t)\mathfrak C_{0,q}(u,v)\\
&+\sum_{r=1}^{m-1}
\Bigl(
 \sigma_m(t)\mathfrak C_{r,q+1}(u,v)
+\sigma_{m-r}(t)\mathfrak C_{r,q}(u,v)
\Bigr)
\Bigg\}.
\end{aligned}
}
\tag{6}
\]

At parameter order \(N\), only \(q\le N\) contribute. Thus every coefficient is a finite combination of the actual residues (2), with indices at most \(N+1\). The weights of the first labels remain \(h\); all outputs of their vertex products are retained.

The full-state identity is

\[
\boxed{
\mathfrak F_m(u,v;t)
=\mathsf S\bigl(\mathcal H_m(u,v;t)\bigr)
\quad\text{in }T_A[[t]].
}
\tag{7}
\]

The proof below gives the scalar decomposition and the exact cancellation of every different-slot output.

## Algebraic kernel decomposition

The finite identity behind (6) is

\[
\boxed{
\begin{aligned}
\mathcal K_m(z,t)
={}&\frac{\sigma_m(t)}{m z(z-\gamma(t))}\\
&+\sum_{r=1}^{m-1}
(1+z)^{r/m-1}
\left(
 \frac{\sigma_m(t)}{m z(z-\gamma(t))}
+\frac{\sigma_{m-r}(t)}{m(z-\gamma(t))}
\right).
\end{aligned}
}
\tag{8}
\]

To prove it, write \(a=1+t\), \(w^m=1+z\), so that \(w^m-a^m=z-\gamma(t)\). Multiplying the left side of (8) by \(m z(z-\gamma)\) gives the Laurent polynomial

\[
\begin{aligned}
w^{1-m}
\frac{w^m-1}{w-1}
\frac{w^m-a^m}{w-a}
&=\sum_{i,j=0}^{m-1}w^{i-j}a^j\\
&=\sigma_m(t)
+\sum_{r=1}^{m-1}
w^{r-m}\bigl(\sigma_m(t)+z\sigma_{m-r}(t)\bigr).
\end{aligned}
\tag{9}
\]

For the second equality, pair exponents \(r\) and \(r-m\). Their coefficients are respectively \(\sigma_{m-r}(t)\) and \(\sigma_m(t)-\sigma_{m-r}(t)\), and \(w^m=1+z\). This proves (8) with finite geometric sums and the single displayed unit denominator \(m\).

Expanding

\[
\frac1{z(z-\gamma)}
=\sum_{q\ge0}\frac{\gamma^q}{z^{q+2}},
\qquad
\frac1{z-\gamma}
=\sum_{q\ge0}\frac{\gamma^q}{z^{q+1}}
\tag{10}
\]

shows that the same-slot part of (6) is exactly the right side of (7).

## Different-slot cancellation

For \(1\le i<m\), the contribution with the second label \(i\) slots after the first has Fourier coefficient \(\zeta^{ir}\). Its state-valued creation series is

\[
\mathcal X_i(u,v;z)
=\sum_{j=0}^{m-1}
\bigl(Y(u,z)\mathbf1\bigr)^{(j)}
v^{(j+i)}
=\sum_{d\ge0}z^d
\sum_j\bigl(T^{(d)}u\bigr)^{(j)}v^{(j+i)}.
\tag{11}
\]

Slot indices are taken modulo \(m\). This series is regular in \(z\), and no states in it have been discarded.

In the algebraic identity (8), replace the symbol \(w\) by \(\zeta^i w\), before expanding at \(z=0\). Since \(w^m\) is unchanged, the constant Fourier term stays fixed and the \(r\)-th term acquires exactly \(\zeta^{ir}\). Therefore the complete scalar kernel multiplying (11) is

\[
\mathcal K_m^{(i)}(z,t)
=
\frac1{
 m(\zeta^i w)^{m-1}
 (\zeta^i w-1)
 (\zeta^i w-1-t)}.
\tag{12}
\]

For \(i\ne0\), this lies in \(R[\zeta][[z,t]]\). Indeed, \(\zeta^i-1\) is a unit: the product of \(1-\zeta^i\) over all nontrivial \(m\)-th roots is \(m\). These inverses require no new denominator primes; explicitly,

\[
(1-\zeta^i)^{-1}
=-\frac1m\sum_{j=1}^{m-1}j\zeta^{ij}.
\tag{13}
\]

Consequently

\[
\operatorname{Res}_z
(1+z)^h\mathcal K_m^{(i)}(z,t)
\mathcal X_i(u,v;z)=0
\qquad(1\le i<m).
\tag{14}
\]

This is equality of actual state series, not only of a trace, a primary component, or a quotient class. Summing the same-slot term and the vanishing terms (14) proves (7).

## Coefficient witness and constant term

For a fully explicit finite witness at parameter order \(N\), set

\[
\lambda_{Nq}
=\frac1m[t^N]\gamma(t)^q\sigma_m(t),
\qquad
\mu^{(r)}_{Nq}
=\frac1m[t^N]\gamma(t)^q\sigma_{m-r}(t).
\tag{15}
\]

Every coefficient in (15) lies in \(m^{-1}\mathbb Z\subset R\), since \(\gamma\) and the \(\sigma_j\) are integer polynomials. Equation (6) gives

\[
\begin{aligned}
[t^N]\mathfrak F_m
={}&\sum_{q=0}^{N}\lambda_{Nq}\mathfrak C_{0,q}\\
&+\sum_{r=1}^{m-1}\sum_{q=0}^{N}
\left(
 \lambda_{Nq}\mathfrak C_{r,q+1}
+\mu^{(r)}_{Nq}\mathfrak C_{r,q}
\right).
\end{aligned}
\tag{16}
\]

In particular,

\[
\lambda_{NN}=m^N\in R^\times.
\tag{17}
\]

There is no factorial or circle-index division. The finite witness (16) is obtained directly from one parameter family; it does not depend on separately clearing denominators at successive orders.

At \(t=0\), (6) becomes

\[
\mathfrak F_m(u,v;0)
=\mathfrak C_{0,0}(u,v)
+\sum_{r=1}^{m-1}
\left(
 \mathfrak C_{r,1}(u,v)
+\left(1-\frac rm\right)\mathfrak C_{r,0}(u,v)
\right).
\tag{18}
\]

Because \(U_r(Tu)=T_{T_A}U_r(u)\), the Hasse translation identity in degree one and residue integration by parts give the exact relation

\[
\mathfrak C_{r,0}(Tu,v)
=\mathfrak C_{r,1}(u,v)
+\left(1-h-\frac rm\right)\mathfrak C_{r,0}(u,v).
\tag{19}
\]

Thus (18) is exactly

\[
\mathsf S(u)\circ\mathsf S(v)
+\sum_{r=1}^{m-1}
\left(
 h\,\mathfrak C_{r,0}(u,v)
+\mathfrak C_{r,0}(Tu,v)
\right),
\tag{20}
\]

the complete constant-parameter source in equation (17) of the previous note. The new identity preserves that source and supplies all higher parameter coefficients.

## Actual return and remaining comparison

Use the actual coordinate operator \(D_m=\Delta_m(1)\) from the [coordinate return](permutation-circle-return.md#actual-coordinate-map), and retain its finite weight decomposition

\[
D_mu=\sum_{d=0}^{h}u'_d,
\qquad u'_d\in A_d,
\qquad v'=D_mv.
\tag{21}
\]

The full original generalized circle is

\[
\mathsf C_q(a,b)
=\operatorname{Res}_x
\frac{(1+x)^{\operatorname{wt}a}}{x^{q+2}}Y(a,x)b.
\tag{22}
\]

The complete source (7) lies in the single-slot tensor image, on which the specified return is \(\mathsf S(w)\mapsto mD_mw\). The uniform kernel substitution from the previous note therefore gives

\[
\boxed{
\mathfrak F_m(u,v;t)
\longmapsto
mD_m\mathcal H_m(u,v;t)
=
m\sum_{q\ge0}t^q\sum_{d=0}^{h}
\mathsf C_q(u'_d,v')
\in O^{\mathrm{pres}}_0(A)[[t]].
}
\tag{23}
\]

The scalar cancellation is \(\mathcal K_m(F_m(x),t)F'_m(x)=1/(x(x-t))\), where \(F_m(x)=(1+x)^m-1\). Its coordinate covariance retains every homogeneous component \(u'_d\), including nonprimary descendants. The return (23) uses the single-slot image of the complete source; it does not define a return on arbitrary magnetic charged circles.

Coefficient-finite actual label families and multiplication by integral scalar series are allowed by the same formulas and finite convolution. Such an identified source can consequently be inserted into the [mixed-field certificate](mixed-field-coordinate-certificate.md#finite-realization-hypothesis) and its finite-envelope construction.

The remaining substantive task is to express the complete relevant magnetic remainder as this actual Fourier tensor source, with the required unit normalization and all retained outputs. The present theorem supplies the full formal-parameter source and its original-circle return; it does not supply that charged comparison or a coordinate annihilating relation by itself.

Author verification checks the finite Laurent-polynomial identity (9), the different-slot regularity, parameter-order finiteness, the unit coefficient (17), and the exact recovery of the prior source through (19). The displayed identities are state identities throughout.
