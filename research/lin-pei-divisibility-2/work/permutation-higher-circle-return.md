# Permutation higher circle return

Author derivation, 2026-10-27, batch 43. The [entry](../ENTRY.md) and current next step were read in full. The unit permutation-circle mechanism extends to the higher level that retains the selected seed space \(V_n\). One algebraic kernel has an explicit, integral Fourier-circle witness at every parameter coefficient. Different tensor-slot terms cancel as actual states, and its returned seed states lie in the full level-\(n\) circle module.

This is a relation-space identity at the selected level, not a computation of the complete charged defect. A magnetic charged-circle source still needs an actual identification with the displayed permutation tensor family. No equality of traces or generic higher-Zhu classes is used as a substitute for that identification.

## Kernel at the selected level

Let \(\mathscr A\) be the supplied fully coordinate-stable seed order over a characteristic-zero DVR \(R\), of residue characteristic \(p\). Let

\[
n\geq0,\qquad m>2n,\qquad m\in R^\times.
\tag{1}
\]

Adjoin the \(m\)-th roots of unity when using Fourier labels. This is a finite étale change. Use the actual coordinate operator \(D_m=\Delta_m(1)\) from [the permutation-circle return](permutation-circle-return.md), and put

\[
w=(1+z)^{1/m},\qquad f_m(z)=w-1,\qquad
G_m(w)=1+w+\cdots+w^{m-1}.
\]

Thus \(z=(w-1)G_m(w)\). Both \(D_m\) and its inverse preserve the supplied coordinate-stable order; their individual logarithmic coefficients are not used as an integral presentation.

For \(u\in\mathscr A_d\), \(v\in\mathscr A\), define

\[
\begin{aligned}
\mathcal K_{m,n}(z,t)
&=\frac{w^{\,n-m+1}}
 {m(w-1)^{2n+1}(w-1-t)},\\
\mathcal H_{m,n}(u,v;t)
&=\operatorname{Res}_z
(1+z)^d\mathcal K_{m,n}(z,t)Y(u,z)v.
\end{aligned}
\tag{2}
\]

Expand first in \(t\). Each coefficient has a finite lower Laurent bound in \(z\), so each actual state residue is finite. The only displayed scalar denominator outside the coordinate series is the unit \(m\).

Write \(D_mu=\sum_eu'_e\) by actual weight and \(v'=D_mv\). For homogeneous \(a\), define the full higher-circle family

\[
\mathsf C_{n,q}(a,b)
=\operatorname{Res}_x
\frac{(1+x)^{\operatorname{wt}a+n}}{x^{2n+q+2}}Y(a,x)b,
\qquad q\geq0.
\tag{3}
\]

Use the established [full higher presentation](higher-zhu-relative-trace.md#the-integral-definition-matters): \(O_n^{\mathrm{pres}}(\mathscr A)\) is the \(R\)-span of the circles (3) and all divided-translation relations \(L_{-1}^{[j]}a-\binom{-\operatorname{wt}a}{j}a\). No saturation is understood. The return below uses only its circle part, so it requires neither a deduction of the divided relations from the first translation relation nor an associativity theorem at residue two.

The coordinate covariance and the substitution \(z=(1+x)^m-1\) give

\[
\boxed{
D_m\mathcal H_{m,n}(u,v;t)
=\sum_{q\geq0}t^q\sum_e
\mathsf C_{n,q}(u'_e,v')
\in O_n^{\mathrm{pres}}(\mathscr A)[[t]].}
\tag{4}
\]

Indeed, the complete scalar cancellation is

\[
\mathcal K_{m,n}((1+x)^m-1,t)\,
m(1+x)^{m-1}
=\frac{(1+x)^n}{x^{2n+1}(x-t)}.
\tag{5}
\]

The remaining factor from \((1+z)^d\Delta_m(1+z)u\) is precisely \(\sum_e(1+x)^eu'_e\). Thus (4) retains every nonprimary output. At \(n=0\), (2) and (4) recover the existing full level-zero kernel and its [all-parameter source](permutation-formal-circle-source.md).

## Actual twisted circle family

Put \(T_{\mathscr A}=\mathscr A^{\otimes m}\), and choose the cyclic orientation so that

\[
U_r(u)=\sum_{j=0}^{m-1}\zeta_m^{-jr}u^{(j)}
\]

has the eigenlabel \(r\) for the twisted-circle convention. Set \(V_{-r}(v)=\sum_j\zeta_m^{jr}v^{(j)}\) and \(\mathsf S(u)=U_0(u)\).

For \(0\leq r<m\), put

\[
\delta_r=\begin{cases}1,&0\leq r\leq n,\\0,&n<r<m,\end{cases}
\qquad
\widehat\delta_r=\begin{cases}1,&m-n\leq r<m,\\0,&\text{otherwise},\end{cases}
\qquad
d_r=1+\delta_r+\widehat\delta_r.
\tag{6}
\]

In particular \(d_0=2\). Because \(m>2n\), the nonzero labels near either endpoint have \(d_r=2\), and the middle labels have \(d_r=1\).

The full twisted higher-circle generators at level \(n/m\) used here are

\[
\mathsf C^{\,g,n/m}_{r,k}(u,v)
=\operatorname{Res}_z
\frac{(1+z)^{d-1+\delta_r+r/m}}{z^{d_r+k}}
Y(U_r(u),z)V_{-r}(v),
\qquad k\geq0.
\tag{7}
\]

This is the standard higher twisted-circle normalization; see [Petersen, Section 3.1, equation (3.1.1)](https://escholarship.org/uc/item/5kq1h5rz), in the ordinary VOA case. We use the full displayed family as actual presentation relations. No integral elimination of nonfixed eigenspaces or integral associative-algebra isomorphism is assumed.

The fractions in the exponent of (7) lie in \(\mathbb Z_p\), so its binomial coefficients are integral. A direct mode calculation below also shows why these are relations on all the seed grades through \(n\).

## Integral Fourier coefficient

Fix \(q\geq0\), and write \(L=2n+q+2\). Form the finite Laurent polynomial

\[
A_{n,q}(w)
=w^{\,n-m+1}G_m(w)^L
=\sum_{r=0}^{m-1}w^rP_{n,q,r}(w^m),
\qquad
P_{n,q,r}\in\mathbb Z[y,y^{-1}].
\tag{8}
\]

This decomposition merely groups integer exponents modulo \(m\). Define

\[
Q_{n,q,r}(z)
=(1+z)^{1-\delta_r}P_{n,q,r}(1+z).
\tag{9}
\]

These are ordinary integral polynomials, with the exact bound

\[
\boxed{
Q_{n,q,r}(z)\in\mathbb Z[z],
\qquad
\deg Q_{n,q,r}\leq L-d_r.}
\tag{10}
\]

To check the lower bound, the least exponent of \(w\) in (8) is \(n-m+1>-m\). A negative power of \(y\) is therefore only \(y^{-1}\), and occurs only for \(r\geq n+1\); the multiplier in (9) removes it. The greatest exponent in (8) is

\[
(L-1)m+n+1-L.
\]

Since \(L\geq2n+2\), this makes \(\deg P_{n,q,r}\leq L-2\). If \(r\geq m-n\), the stronger bound \(\deg P_{n,q,r}\leq L-3\) holds. After the multiplier in (9), these are exactly (10), including the two endpoint ranges in (6).

Write \(Q_{n,q,r}(z)=\sum_j a_{n,q,r,j}z^j\). The explicit source identity is

\[
\boxed{
\begin{aligned}
\mathsf S\bigl([t^q]\mathcal H_{m,n}(u,v;t)\bigr)
&=\frac1m\sum_{r=0}^{m-1}
\sum_{j=0}^{L-d_r}
a_{n,q,r,j}\,
\mathsf C^{\,g,n/m}_{r,L-d_r-j}(u,v).
\end{aligned}}
\tag{11}
\]

Every coefficient in (11) is an integer divided only by \(m\). The kernel (2), the finite polynomial power in (8), and the fixed residue decomposition modulo \(m\) give one uniform formula for all \(q\). The identity is coefficient-finite as a state series in \(t\); it does not divide by a growing circle index.

## Cancellation of different slots

For completeness, the cancellation in (11) takes place before passing to any relation quotient or applying a trace.

Let

\[
K_q(w)=\frac{w^{\,n-m+1}}{m(w-1)^L},
\qquad
K_{q,r}(w)
=\frac{w^rP_{n,q,r}(w^m)}{m(w^m-1)^L}.
\tag{12}
\]

Then \(K_q=\sum_rK_{q,r}\), and the exact Fourier projection is

\[
K_{q,r}(w)
=\frac1m\sum_{a=0}^{m-1}
\zeta_m^{-ar}K_q(\zeta_m^a w).
\tag{13}
\]

Consequently

\[
\sum_{r=0}^{m-1}\zeta_m^{ir}K_{q,r}(w)
=K_q(\zeta_m^i w).
\tag{14}
\]

For \(i\ne0\), the right side is regular in \(z\) at \(z=0\), because \(\zeta_m^iw-1\) has unit constant term. The actual different-slot field is regular too:

\[
Y(u^{(j)},z)v^{(j+i)}
=(e^{zL_{-1}}u)^{(j)}v^{(j+i)}.
\]

Its residue against (14), multiplied by \((1+z)^d\), is therefore zero. For \(i=0\), the same-slot field is \(Y(u,z)v\), and summing its scalar kernels gives \(K_q\). This proves (11).

Equivalently, the \(m\) Fourier components have the same Laurent principal part; their differences are actual regular kernels. This is the common-tail cancellation responsible for the state identity. It uses neither an inverse state pairing nor a projection onto primary states.

## Selected block and arithmetic scope

The family (7) has zero mode zero on the actual permutation-twisted module through relative grade \(n/m\), hence on the underlying seed spaces \(V_0,\ldots,V_n\). This can be checked without invoking semisimplicity.

For homogeneous tensor states \(a,b\) of weights \(A,B\), with complementary eigenlabels \(r,-r\), put

\[
s=A-1+\delta_r+r/m,\qquad
D=d_r+k,\qquad
t_0=B-1+D-\delta_r-r/m.
\tag{15}
\]

The iterate form of the twisted Jacobi identity expresses the zero mode of the circle as a sum of two ordered mode products. In every first product the rightmost mode is \(b_{t_0+j}\), and in every second product it is \(a_{s+j}\), for \(j\geq0\). Their respective weight decreases are

\[
\widehat\delta_r+(m-r)/m+k+j,
\qquad
\delta_r+r/m+j.
\tag{16}
\]

For \(r=0\), the first decrease in (16) means \(1+k+j\). Each decrease is strictly greater than \(n/m\). Both rightmost modes therefore kill every indicated truncated module grade, proving the assertion. The same proof with integer level \(n\) proves that the zero modes of (3) kill \(V_{\leq n}\).

The combined result (4), (11) is thus a unit-normalized actual state witness at the level appropriate to the selected block. It does not erase \(V_n\) by replacing \(A_n(V)\) with \(A_0(V)\). The single-slot return \(\mathsf S(a)\mapsto mD_ma\) from [the higher-Zhu operator](charged-higher-zhu-operator.md#exact-state-lift) returns (11) to

\[
m\sum_{q\geq0}t^q\sum_e\mathsf C_{n,q}(u'_e,v')
\in O_n^{\mathrm{pres}}(\mathscr A)[[t]].
\tag{17}
\]

All scalar operations in (4), (8)–(11), and (17) preserve a supplied coefficient conductor. Thus a displayed integral tensor-circle source acquires no extra factor of \(2\), \(3\), a factorial, or a seed Gram determinant under this return. If its labels already contain a nonintegral original coevaluation, that original cost remains; the theorem does not cancel it.

The missing application remains concrete: identify the complete retained magnetic source difference with an actual family of the form (11), or supply an integral combination of these families and controlled finite returns. A circle in the magnetic extension, even one with a proved higher-circle witness there, is not automatically a circle of \(T_{\mathscr A}\). The [magnetic higher-level boundary](permutation-tensor-normal-form.md#magnetic-relation-and-selected-higher-level) gives a specific neutral state showing why such a blanket inclusion is false. Equality only on the magnetic top \(P^1_h\cong V_n\) does not supply the other seed grades \(V_s\), which belong to different deck eigenspaces.

One can instead retain a finite relative correction. The [circle return carrier](circle-relative-return-carrier.md) keeps the nonzero \(V_n\) action of the whole ordinary-circle family in \(2n\) actual returns through \(V_{n-r}\), without adding a conductor. That is a different conclusion from the full higher-circle annihilation above. A source identification must specify which of these two relation families it supplies.

The theorem supplies the higher-level relation-space interface. It does not assert that the original complete charged source already lies in it, nor establish a uniform conductor for the selected defect.

## Individual circle endpoint

There is a more general relative interface for a tensor source already presented as a sum of individual ordinary twisted circles. Its labels need not be single-slot states.

Let \(a\in(T_{\mathscr A})^r_A\), \(b\in(T_{\mathscr A})^{-r}_B\) be actual homogeneous tensor states, and for \(r\ne0\) define

\[
\mathsf B_{r,q}(a,b)
=\operatorname{Res}_z
\frac{(1+z)^{A-1+r/m}}{z^{q+1}}Y(a,z)b,
\qquad
\mathcal B_r(t)=\sum_{q\geq0}t^q\mathsf B_{r,q}(a,b).
\tag{18}
\]

For \(r=0\), use the invariant ordinary-circle numerator \((1+z)^A\) and denominator \(z^{q+2}\). Let \(\mathcal C_r^{\,n}(t)\) be the higher-circle series with the kernels (7), now on the specified labels \(a,b\).

Comparing the actual scalar kernels gives the literal state identities

\[
\boxed{
\mathcal B_r(t)=
\begin{cases}
\mathcal C_r^{\,n}(t),
&r=0\ \text{or}\ n<r<m-n,\\[2mm]
\displaystyle
\frac{\mathsf B_{r,0}+t\mathcal C_r^{\,n}(t)}{1+t},
&1\leq r\leq n,\\[3mm]
\mathsf B_{r,0}+t\mathcal C_r^{\,n}(t),
&m-n\leq r<m.
\end{cases}}
\tag{19}
\]

For the first endpoint range, the coefficient relation is
\(\mathsf C^{\,n}_{r,q}=\mathsf B_{r,q+1}+\mathsf B_{r,q}\).
For the second, it is
\(\mathsf C^{\,n}_{r,q}=\mathsf B_{r,q+1}\).
Thus (19) gives a full higher-circle remainder with no division beyond the formal unit \(1+t\).

Write \(a^g_\lambda,b^g_\lambda\) for the modes of the actual permutation-twisted module, and retain its seed grading projectors. On \(V_n\), the entire remaining action is

\[
\boxed{
o_g(\mathcal B_r(t))|_{V_n}=
\begin{cases}
0,&r=0\ \text{or}\ n<r<m-n,\\[1mm]
\displaystyle\frac1{1+t}
P_n b^g_{B-1-r/m}P_{n-r}a^g_{A-1+r/m}P_n,
&1\leq r\leq n,\\[3mm]
P_n a^g_{A-2+r/m}P_{n-(m-r)}b^g_{B-r/m}P_n,
&m-n\leq r<m.
\end{cases}}
\tag{20}
\]

For a direct verification, the twisted iterate of \(\mathsf B_{r,q}\) has rightmost decreases \(q+1-r/m+j\) and \(r/m+j\). Since \(n/m<1/2\), every term with \(j\geq1\) vanishes. At \(j=0\), the two ordered products are

\[
a^g_{A-q-2+r/m}b^g_{B+q-r/m}
 +(-1)^q b^g_{B-1-r/m}a^g_{A-1+r/m}.
\tag{21}
\]

The first survives only for \(q=0\) and \(r\geq m-n\); the second survives only for \(r\leq n\). This proves (20), and agrees with the state reduction (19) and higher-circle annihilation. The invariant \(r=0\) circles have both rightmost decreases at least one and vanish.

Thus only the \(2n\) endpoint charges can contribute to the selected action of an arbitrary ordinary twisted-circle source. The surviving outer paths pass through the specified strictly lower seed grades. For every fixed endpoint label pair, its entire selected operator or trace family has exactly the conductor of its \(q=0\) return: the factors in (20) are \(1\) and \((1+t)^{-1}\), both with unit constant coefficient. This statement retains the label's original conductor.

For the Fourier single-slot pair \(a=U_r(u)\), \(b=V_{-r}(v)\), the actual BDM mode formula makes the low-endpoint return in (20) equal to \(m^2B_r^{(m)}(u,v)\) from [the finite return carrier](circle-relative-return-carrier.md#return-of-the-permutation-kernel). The high-endpoint return is \(m^2A_{m-r}^{(m)}(u,v)\). All transformed weight components are included; the factor \(m^2\) is a unit. For arbitrary tensor labels, their twisted modes in (20) remain the full actual modes. In particular, no projector is inserted inside their root-field expansions.

Explicitly, in the chosen cyclic convention and with \(u'_e=(D_mu)_e\),

\[
\bigl(U_r(u)\bigr)^g_{A-1+r/m+j}
=m\sum_e(u'_e)_{e+r+mj-1},
\qquad j\in\mathbb Z.
\]

This supplies each of the four endpoint modes in (20), including the complementary eigenlabel of \(v\).

This applies to the actual circle remainder produced by [occupied-slot tensor reduction](permutation-tensor-normal-form.md): that reduction uses nonfixed circles with \(q=0\), and (20) specifies their exact selected correction. It avoids demanding that every such remainder vanish at the higher level. It does not make a magnetic state into an integral tensor state, remove its original coevaluation conductor, or bound the label-dependent twisted returns without the required actual lattice premise.

## Author check

The new integer coefficient formula was checked in 118 scalar parameter cases, including circle indices larger than \(m\). All 15,252 coefficient and degree comparisons passed: they test the endpoint bounds (10), equality of the Fourier Laurent principal parts, and the \(n=0,q=0\) normalization. These are checks of the new universal scalar identity, not VOA-family divisibility tests. The coordinate return, actual different-slot cancellation, and mode-lowering argument are proved above.
