# Charged seed transfer

Author derivation, 2026-10-27, batch 41. The [entry](../ENTRY.md) was reread in full. The ordinary and reflected selected-return matrices at every charged level are coefficients of one explicit seed sewing operator. The construction retains the actual seed coevaluations, the full permutation coordinate, and all internal seed grades. It does not turn the return into a power of a finite matrix on the critical seed top.

The two placements occurring in the relative trace are now two coefficient extractions of the same expression. The derivation and its vacuum and current normalization checks are exact. A uniform conductor for the selected coefficients is not proved.

## Formal setting

Use the nonperfect fully coordinate-stable seed order \(S\) and the literal opposite charged dual of [the top-lattice construction](permutation-top-lattice.md). Work over its coefficient field after adjoining \(\zeta=\zeta_m\), where \(m>\max(2n,3)\) is prime. Put

\[
h=nm,\qquad N=2h,\qquad H=V_n,\qquad P_n:V\longrightarrow V_n.
\]

The projector \(P_n\) is an ordinary seed grading projector. Write \(Y\) for the seed vertex operator and \(Y_m\) for the canonical permutation-twisted neutral action. Let \(D_m\) be the complete coordinate operator in [the root calculation](permutation-return-root-operator.md#root-evaluation-of-the-neutral-action). Its whole coordinate action is retained; separate exponential coefficients are not declared integral.

Choose homogeneous \(B_V\)-dual bases \(e_{d,\alpha},e_d^\alpha\) in each seed weight \(d\). These are the actual seed coevaluations, even when \(S_d\) is not perfect. Let

\[
Q=\zeta^{L_0},\qquad
(\Theta f)(x)=f(\zeta^{-2}x),\qquad
\Sigma_\epsilon=Q\Theta^\epsilon\quad(\epsilon=0,1).
\tag{1}
\]

Here \(Q\) acts on seed states and \(\Theta\) acts on the formal scalar variable \(x\). Both have order \(m\) and commute. The variable \(z\) below records **neutral weight**. The variable \(x\) records seed separation; its \(m\)th power \(y=x^m\) records **charged level**. Neither variable is the rational-evaluation operation denoted by \(\operatorname{Rat}\).

Define the one-factor seed expression

\[
\begin{aligned}
\mathcal K_m(z,x)
={}&\sum_{d\ge0}z^d\sum_\alpha
Y\left(D_m e^{L_1/(1-x^m)}e_d^\alpha,1\right)\\
&\hspace{30mm}\cdot
Y\left(x^{L_0}D_m e^{-x^mL_1/(1-x^m)}e_{d,\alpha},x\right).
\end{aligned}
\tag{2}
\]

The two fields have the displayed order. On input states of fixed weight \(d\), both \(L_1\) exponentials are finite. Their scalar coefficients are expanded at \(x=0\). Equation (2) is initially a seed field distribution, not an assertion that \(\mathcal K_m\) is a bounded operator or an integral endomorphism of \(S_n\).

## Exact transfer theorem

Let \(M^0_{a,i}=\mathcal C_{a,i}\) and \(M^1_{a,i}=\mathcal R_{a,i}\) be the original kernels, with the literal top and opposite-top dual normalization of [the actual two-mode trace](charged-positive-level-reciprocity.md#actual-trace-of-two-charged-modes). Define

\[
\mathcal F_m^\epsilon(z,x)
=P_n\operatorname{Rat}\left[
\left(
\mathcal K_m\bigl(-z(1-x^m)^2,x\bigr)\Sigma_\epsilon
\right)^m
\right]P_n.
\tag{3}
\]

Then, for every \(a,i\ge0\),

\[
\boxed{
M^\epsilon_{a,i}
=[z^a x^{mi}](1-x^m)^{-N}\mathcal F_m^\epsilon(z,x).
}
\tag{4}
\]

All coefficients in (4) are formal coefficients taken **after** the specified rational product has been formed. There is no extra charged multiplication scalar, averaging denominator, or change of the top lattice in this identity.

The power in (3) means the ordered product

\[
\prod_{j=0}^{m-1}
Q^j\mathcal K_m\bigl(-z(1-x^m)^2,\zeta^{-2\epsilon j}x\bigr)Q^{-j},
\tag{5}
\]

with increasing \(j\). Its equality with the semilinear power uses \(\Sigma_\epsilon^m=1\). Expand a coefficient of \(z^a\) into its finite sum of tensor tuples and homogeneous transformed labels. Introduce independent positions for the resulting \(2m\) seed fields, form their common rational matrix coefficient between the external copies of \(V_n\), and only then specialize the outer positions to \(\zeta^j\) and the paired inner positions to

\[
x\zeta^{(1-2\epsilon)j}.
\tag{6}
\]

Finally expand at \(x=0\). This is \(\operatorname{Rat}\) in (3). Ordinary seed locality identifies the original product with all outer fields first and all inner fields second with the interleaved product (5), after clearing their common poles. It does not authorize ordinary multiplication of finite top-compressed field matrices.

For each fixed \(a\), (3) is a rational formal matrix expression with Laurent expansion bounded below by \(x^{-n}\). Indeed, move the inner fields into one group: their simultaneous scaling by \(x\), including their state factors \(x^{L_0}\), records an intermediate seed weight \(r\ge0\) as \(x^{r-n}\). All other displayed coordinate factors have nonnegative powers of \(x^m\). Negative integer charged levels therefore vanish because \(m>n\).

Every coefficient has a finite calculation by the pole-clearing construction in [the root calculation](permutation-return-root-operator.md#finite-ordinary-mode-formula). In particular, computing the equivalent original creation and annihilation formula gives the available seed-weight bound

\[
H_{a,i,m}=n+m(n+a)+m^2i.
\tag{7}
\]

This bound is allowed to grow; it is not replaced by the external weight \(n\).

## Möbius reduction before the cover

Write

\[
E_-=L_{-1}^{\mathrm{tw}}=L_{-m}/m,\qquad
E_+=L_1^{\mathrm{tw}}=L_m/m,\qquad
H_0=L_0^{\mathrm{tw}}.
\]

For a homogeneous neutral state \(b\in U_a\), the full creation expression is

\[
\mathscr C_b(t)=e^{tE_-}Y_m(b,-t).
\tag{8}
\]

Its coefficient of \(t^{i-a}\) is the actual creation map from the top to seed weight \(n+mi\). The transpose of the opposite charged creation map, with the literal dual normalization, is

\[
\mathscr A_b(s)
=Y_m\left(e^{-sL_1^U}(-s^{-2})^{L_0^U}b,-s^{-1}\right)e^{sE_+}.
\tag{9}
\]

Its coefficient of \(s^{i-a}\) is the annihilation numerator in the root calculation. Thus (9) uses the contragredient action, without identifying a nonperfect seed lattice with its invariant-form dual.

Since \(m>n\), the external top kills the two outer tails:

\[
E_+P_n=0,\qquad P_nE_-=0.
\tag{10}
\]

The ordinary \(\mathfrak{sl}_2\) Gauss identity is

\[
e^{sE_+}e^{tE_-}
=e^{tE_-/(1-st)}(1-st)^{-2H_0}
e^{sE_+/(1-st)}.
\tag{11}
\]

Put \(y=st\). Move the first exponential in (11) left through the first field, and the last exponential right through the second field. Use (10), twisted-module Möbius covariance, and the external weight \(h\). Before rescaling the two field positions, this gives

\[
\begin{aligned}
&P_n\mathscr A_{b'}(s)\mathscr C_b(t)P_n\\
&\quad=(1-y)^{-2h}P_n
Y_m\left(e^{-sL_1^U}(-s^{-2})^{L_0^U}b',
-\frac1{s(1-y)}\right)
Y_m\left(e^{sL_1^U}b,-\frac{t}{1-y}\right)P_n.
\end{aligned}
\tag{12}
\]

For the second field, the calculation uses

\[
e^{gE_+}Y_m(b,w)e^{-gE_+}
=Y_m\left(e^{g(1-gw)L_1^U}(1-gw)^{-2L_0^U}b,
\frac{w}{1-gw}\right).
\]

Here \(g=s/(1-y)\), \(w=-t\), followed by scaling by \((1-y)^{-2H_0}\), leaves the transformed label \(e^{sL_1}b\) and position \(-t/(1-y)\) in (12).

Both \(b,b'\) have weight \(a\). Rescale the positions by \(-s(1-y)\), so they become \(1,y\). The two transformed label factors multiply to \((-1)^a(1-y)^{2a}\). Therefore

\[
\boxed{
\begin{aligned}
&P_n\mathscr A_{b'}(s)\mathscr C_b(t)P_n\\
&\quad=(-1)^a(1-y)^{2a-N}P_n
Y_m\left(e^{L_1^U/(1-y)}b',1\right)
Y_m\left(e^{-L_1^U/(1-y)}b,y\right)P_n.
\end{aligned}}
\tag{13}
\]

The left side is \(\sum_i\mathscr A_{a,i}(b')\mathscr C_{a,i}(b)y^{i-a}\): equal exponents are forced by the common intermediate grade. Contract with the actual neutral coevaluation and insert physical reflection in its first factor for \(\epsilon=1\). The result is

\[
\boxed{
\begin{aligned}
\sum_{i\ge0}M^\epsilon_{a,i}y^i
={}&(-1)^ay^a(1-y)^{2a-N}\sum_\alpha P_n\\
&\cdot Y_m\left(e^{L_1^U/(1-y)}r_0^\epsilon b^\alpha,1\right)
Y_m\left(e^{-L_1^U/(1-y)}b_\alpha,y\right)P_n.
\end{aligned}}
\tag{14}
\]

No intermediate projection was discarded. Its charged grade is retained by the power of \(y\).

## Tensor factorization and the invariant selector

Set \(y=x^m\). For an original homogeneous tensor \(b=\bigotimes_j b_j\) of total weight \(a\), the explicit root formula gives

\[
\begin{aligned}
&Y_m\left(e^{-L_1^U/(1-y)}b,y\right)\\
&\quad=y^{-a}\operatorname{Rat}\prod_{j=0}^{m-1}
Y\left((x\zeta^j)^{L_0}D_m
e^{-yL_1/(1-y)}b_j,x\zeta^j\right).
\end{aligned}
\tag{15}
\]

The \(y\) in the second exponential is necessary: each \(L_1\) operation lowers the original input weight, contributing one extra factor of \(y\) in the root formula. The scalar \(y^{-a}\) cancels \(y^a\) in (14). The outer field contributes labels \(D_m e^{L_1/(1-y)}b'_j\) at the outer roots.

First contract with the full tensor coevaluation of \(V^{\otimes m}\). Its coefficient of total weight \(a\) is the tensor product of the original seed coevaluations with factor weights adding to \(a\). For \(\epsilon=0\), each outer label is paired with the inner label in the same tensor position. For \(\epsilon=1\), reflection pairs outer position \(j\) with inner position \(-j\). Rationally interleaving those pairs gives (2), (5), and (6).

The original neutral coevaluation is the invariant one. With the self-adjoint cyclic projector \(e=m^{-1}\sum_{r=0}^{m-1}g^r\),

\[
\Gamma_{U_a}=(1\otimes e)\Gamma_{(V^{\otimes m})_a}.
\tag{16}
\]

In the root expression, applying \(g\) to the inner tensor rotates \(x\) to \(\zeta x\), up to reversing the cycle convention. Thus (16) is exactly the selector

\[
\operatorname{Av}_mF(x)
=\frac1m\sum_{r=0}^{m-1}F(\zeta^r x).
\tag{17}
\]

The coefficient of \(x^{mi}\) in (17) equals that in \(F\). This explains the absence of an extra factor \(1/m\) in (4); it does not assert that the unaveraged expression has no other powers.

Finally, the factor \((-1)^a(1-y)^{2a}\) is implemented by \(z\mapsto-z(1-x^m)^2\) in the factor-weight generating series. The remaining scalar is \((1-x^m)^{-N}\), proving (4).

## Normalization check

The vacuum factor of (2) is the identity. Hence the neutral-weight-zero term of (3) is \(P_n\), and

\[
M^\epsilon_{0,i}
=[x^{mi}](1-x^m)^{-N}I_H
=\binom{N+i-1}{i}I_H.
\tag{18}
\]

This checks the divided translations, top weight, and charged dual normalization in the new formula.

For currents, let \(d_1=\dim V_1\) and use the fixed seed operator

\[
\mathsf K_1=\sum_\alpha(e_\alpha)_0(e^\alpha)_0\big|_{V_n}
\]

from [the low neutral calculation](charged-low-neutral-return.md#exact-image-conductor-and-trace-conductor). Currents satisfy \(L_1e=0\) and \(D_me=m^{-1}e\). Before the substitution \(z\mapsto-z(1-y)^2\) and the common prefactor, the one-current term is the sum of \(m\) rotated copies of

\[
m^{-2}x\sum_\alpha Y(e^\alpha,1)Y(e_\alpha,x).
\tag{19}
\]

After selecting powers \(x^{mi}\), positive seed current modes of index \(mr\) kill \(V_n\) for \(r>0\). The current commutator, symmetric coevaluation, and \(\kappa=-B_V\) give

\[
\operatorname{Av}_m\left(
P_nx\sum_\alpha Y(e^\alpha,1)Y(e_\alpha,x)P_n
\right)
=\mathsf K_1-md_1\frac{y}{(1-y)^2}I_H.
\tag{20}
\]

The reflected transfer performs the same average in (19), since multiplication by \(2\) is invertible modulo \(m\). Both selected current series are consequently

\[
\sum_{i\ge0}M^\epsilon_{1,i}y^i
=d_1y(1-y)^{-N}I_H
-\frac1m(1-y)^{2-N}\mathsf K_1.
\tag{21}
\]

Their coefficients are

\[
M^\epsilon_{1,i}
=d_1\binom{N+i-2}{i-1}I_H
-\frac1m\binom{N+i-3}{i}\mathsf K_1,
\tag{22}
\]

exactly the established current formula. This checks the neutral Gram factor, the sign in (3), and the reflected root permutation of the new theorem.

## Relative coefficient and compression countertest

The relative trace from [the Frobenius reduction](charged-relative-frobenius.md#exact-square-and-secondary-term) now has the form

\[
\boxed{
\tau_{\mathrm{rel}}
=\left([z^h x^{mh}]-[z^N x^0]\right)
\operatorname{Tr}_{V_n}\left((1-x^m)^{-N}\mathcal F_m^1(z,x)\right).
}
\tag{23}
\]

Thus the selected \(U_h\leftrightarrow P^+_N\) return and reversed \(P^-_h\leftrightarrow U_N\) return use the same seed transfer. Their different intermediate projections are the displayed coefficient extractions. Equation (23) neither identifies those coefficients nor proves their arithmetic cancellation.

There is a universal actual-mode obstruction to compressing internal seed grades to \(V_n\). Since \(m>n\), \(L_mV_n=0\). The seed Virasoro relation at central charge \(24n\) gives

\[
\boxed{
P_nL_mL_{-m}P_n
=\left(2mn+\frac{24n}{12}(m^3-m)\right)P_n
=2nm^3P_n.
}
\tag{24}
\]

This is the coefficient of \(x^{m-2}\) in \(P_nY(\omega,1)Y(\omega,x)P_n\). Inserting \(P_n\) between the fields makes that coefficient zero, losing a nonzero operator whenever \(V_n\ne0\). The omitted path has intermediate seed weight \(n+m\). Likewise, inserting the top projector between \(E_+\) and \(E_-\) erases the actual coefficient \(P_nE_+E_-P_n=2hP_n\) in the vacuum check. These are actual VOA identities.

Consequently the external compression in (3) cannot be distributed among seed fields or sewing factors without a separate exact reduction. The neutral trace has become a matrix coefficient on the seed top, not a trace over every seed weight. Cyclicity does not turn the individual factors in (5) into cancellable cyclic orbits with an unchanged top projector. A finite-matrix power argument must first supply a stable finite carrier retaining the excursions and the rational evaluation.

## Arithmetic scope

Every inverse pairing in (2) is an explicitly displayed seed coevaluation. The coordinate substitutions, cyclotomic rotations, and cyclic selector use the prescribed coordinate structure and units at the arithmetic primes. Outer-root differences and inner-root differences after their explicit powers of \(x\) are units. Mixed differences \(\zeta^j-x\zeta^k\) are formal units at \(x=0\). None of these operations repairs or discards a seed Gram denominator.

The transfer is a concrete common expression for the ordinary and reflected trace tests, including the two selected terms in (23). It supplies a place to prove cancellations of seed coevaluation denominators before estimating the neutral image. No such cancellation is established universally here. The external finite-dimensional space \(V_n\) does not make the rational transfer power-bounded: the growing finite cutoff (7), original seed Gram data, and selected coefficient extractions remain part of the arithmetic problem.
