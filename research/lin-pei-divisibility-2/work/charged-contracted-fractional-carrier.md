# Charged contracted fractional carrier

Author derivation, batch 45, from synchronized \(\mathtt{3e3b2d6}\). The [entry](../ENTRY.md) and current next step were reread. This note applies the accepted integer circle compiler to the prescribed, fully contracted primitive source. Its neutral-labelled part has an explicit physical tensor-circle witness. The remaining common-shift family has only three nontrivial fractional branches and one essential rational Taylor term, with an explicit finite coefficient carrier after all original coevaluations are summed.

The source here is \(F_h-X_h-Y_h\). It is not the complete \(E/m\) lift \(e_m\), whose same-source comparison uses \(\kappa_N=\mu_r(K_N-C_{2N})\). The physical-square and secondary-source comparison remains separate.

## Fixed source and original contraction

Set
\[
c(V)=24n,\qquad m>\max(2n,3),\qquad h=nm.
\]
Retain the actual magnetic extension \(A=\bigoplus_cP^c\), its neutral algebra \(U\subset V^{\otimes m}\), and the original dual tops \(u_i\in P^+_h\), \(v^i\in P^-_h\). The one prescribed four-input tensor is
\[
\mathfrak t=\sum_{i,j}v^i\otimes u_i\otimes v^j\otimes u_j.
\tag{1}
\]
No intermediate coevaluation is added.

Apply the [integer associator compiler](charged-higher-associator-source.md) and [wrapped commutator compiler](charged-higher-commutator-source.md) to the five terms of [the primitive state identity](charged-primitive-state-source.md#explicit-associator-source), on exactly (1). Split every actual input into its homogeneous components. This fixes a finite, integer-labelled expression
\[
\mathfrak S_h=F_h-X_h-Y_h
=\sum_{\beta\in I}a_\beta C_{h,q_\beta}(a_\beta',b_\beta'),
\qquad a_\beta\in\mathbb Z.
\tag{2}
\]
The index includes the original \(i,j\), all residue indices, and the actual homogeneous components; it is not a family of independently chosen source pairs. Coefficients of coincident actual outputs may be combined before any subsequent estimate.

Write \(d_\beta=\operatorname{wt}a_\beta'\), \(e_\beta=\operatorname{wt}b_\beta'\), and \(c_\beta\) for the first magnetic charge. The actual compiler gives
\[
\boxed{c_\beta\in\{-2,-1,0,+1\}.}
\tag{3}
\]
There is no first charge \(+2\) in this fixed witness. The charge-\(-2\) rows are precisely the retained same-charge pair family in the associator note. The commutator compiler contributes only charges zero and \(-1\).

Define its fixed common-shift extension by
\[
\mathfrak S_h[Q]
=\sum_{\beta\in I}a_\beta
C_{h,q_\beta+Q}(a_\beta',b_\beta'),
\qquad Q\geq0.
\tag{4}
\]
Only \(Q=0\) is the original primitive defect. Every coefficient of (4) is nevertheless an actual neutral state, constructed with exactly the same input tensor and integer source coefficients.

If the compiled index set is empty, every source and residual below is zero. Otherwise, for every row put
\[
K_\beta=d_\beta+e_\beta+2h+q_\beta+1,\qquad
K=\max_{\beta\in I}K_\beta.
\]
The termwise bound is
\[
\boxed{K\leq10h,\qquad d_\beta+e_\beta\leq8h-1.}
\tag{5}
\]
For an associator of input weights \(A,B,C\), the forward circle in its accepted formula has maximal output weight
\(A+B+C+2h+r+s-\ell\leq A+B+C+4h\).
The reversed family has the same bound, with an additional nonnegative subtraction from expanding its numerator. The literal left-circle transport raises this bound by at most \(U+2h\), where \(U\) is the outer input weight. Inserting four top weights \(h\) therefore gives \(10h\). The commutator compiler has the same bound termwise. These estimates concern the fixed rows before cancellations, so a cancellation may lower \(K\).

## Whole neutral-labelled part

The neutral rows can be grouped explicitly before applying the physical circle map. Put
\[
\mathcal C_p=\sum_i(v^i)_p u_i,
\qquad
\alpha_r=(-1)^r\binom{h+r}{r},
\qquad
\beta_{r,\nu}=\binom{h+r+\nu}{\nu}.
\tag{6}
\]
These \(\mathcal C_p\) are actual opposite Casimir states, including all regular products used below. Define
\[
\begin{aligned}
\mathcal D_{r,s,\nu}
&=\sum_{\ell=0}^{2h+r}\binom{2h+r}{\ell}
\mathcal C_{\ell+\nu-h-s-1},\\
\mathcal E_\nu
&=\sum_{\ell=0}^{2h}\binom{2h}{\ell}
\mathcal C_{\ell+\nu}.
\end{aligned}
\tag{7}
\]
They are the accepted \(D\) and \(E\) input states after their full second top coevaluation has been contracted.

For a neutral state \(w\), define the actual neutral-circle operator
\[
\begin{aligned}
\mathcal N_{h,q}(w)
={}&\sum_{\rho=0}^{h}\alpha_\rho
\sum_{\substack{j,k\geq0\\j\leq2h,\ j+k\leq2h-1}}
\binom{2h}{j}\binom{-h-\rho-1}{k}\\
&\qquad\cdot
\sum_{e=0}^{h+k+1}\binom{h+k+1}{e}
C_{h,h+\rho+q+k+1-e}(\mathcal C_{j+k},w).
\end{aligned}
\tag{8}
\]
Each first input is the entire first top coevaluation. The inequality \(j+k\leq2h-1\) is the actual opposite-product weight cutoff. All circle indices in (8) are nonnegative.

The neutral-labelled associator contribution is exactly
\[
\boxed{
\begin{aligned}
\mathfrak N_h^{A}
={}&\sum_{r,s=0}^{h}\alpha_r\alpha_s
\Bigg[
-\sum_{\nu=h-r+1}^{3h+s}
\beta_{r,\nu}\,
\mathcal N_{h,r+\nu-h-1}(\mathcal D_{r,s,\nu})\\
&\quad+
(-1)^{h+r}\sum_{\nu=0}^{2h-1}
\beta_{r,\nu}
\sum_{e=0}^{r}\binom re
\mathcal N_{h,r+s+\nu-e}(\mathcal E_\nu)
\Bigg].
\end{aligned}}
\tag{9}
\]
The first line is the neutral correction from
\(-v^i*_h\mathfrak A_h(u_i,v^j,u_j)\).
The second is that from
\(v^i*_h\mathfrak A_h(v^j,u_i,u_j)\).
The two unwrapped associators have no neutral first input. Thus (9) accounts for every neutral associator row, with both original top sums already performed.

For the wrapped commutator let
\[
c_{ij,\ell}=(v^j)_\ell u_i,\qquad
w_\ell=2h-\ell-1.
\]
Using the literal integer coefficients \(\chi_{h,h}\) and \(\kappa_{h,w}\) of [its complete wrapped source](charged-higher-commutator-source.md#complete-wrapped-source), its neutral-labelled part is
\[
\boxed{
\mathfrak N_h^{Q}
=
\sum_{i,j}\sum_{\ell=-2h}^{2h-1}
\sum_{r=1}^{2h+\ell+1}\sum_{q=0}^{r-1}
\chi_{h,h}(\ell,r)\kappa_{h,w_\ell}(r,q)
C_{h,q}(c_{ij,\ell},v^i*_h u_j).
}
\tag{10}
\]
This is the crossed contraction of two opposite-product inputs. It is not replaced by a product of their scalar traces.

Equations (9) and (10) give the entire neutral-labelled state
\(\mathfrak N_h=\mathfrak N_h^A+\mathfrak N_h^Q\).
They use only opposite-charge state products and neutral operations. Each original dual occurs once in its indicated input. No charge-two state lattice is required to construct this part. For the common-shift family, increase every final circle index in (8)–(10) by \(Q\).

## Grouped weight cancellation

There is a further cancellation among the complete neutral associator rows. For the right Casimir mode \(p\), with \(-2h\leq p\leq2h-1\), define the actual coefficient before left-circle transport by
\[
\begin{aligned}
B_{q,p}
=\sum_{r,s=0}^{h}\alpha_r\alpha_s
\Bigg[&
\binom{2h+q+1}{h+q+1-r}
\binom{2h+r}{p+r+s-q}\\
&-(-1)^{h+r}\sum_{i=0}^{2h-1}
\beta_{r,i}\binom r{r+s+i-q}\binom{2h}{p-i}
\Bigg].
\end{aligned}
\tag{10a}
\]
An out-of-range lower binomial index gives zero. Grouping (9) by \(q,p\) gives
\(\mathfrak N_h^A=-\sum_{q,p}B_{q,p}\mathcal N_{h,q}(\mathcal C_p)\).
The reverse sum in (10a) goes through \(2h-1\), because these are opposite-charge right products; the same-charge cutoff \(h-1\) would be incorrect here.

Put
\[
A_h(w)=\sum_{r=0}^{h}\alpha_rw^r,\qquad
S_h(z)=z^{-h-1}A_h(z^{-1}).
\]
The two accepted contour orderings give the combined inner-circle kernel
\[
\begin{aligned}
H_h(z,x)=(1+x)^{2h}\Bigg[
&S_h(z)S_h(x)
-S_h(x)(1+x)^{-h-1}
S_h\!\left(\frac{z-x}{1+x}\right)\\
&-S_h(z)(1+z)^{-h-1}
S_h\!\left(\frac{x-z}{1+z}\right)
\Bigg].
\end{aligned}
\tag{10b}
\]
Both difference powers are expanded in \(x/z\). For \(q\geq0\),
\[
[z^{-2h-q-2}x^p]H_h(z,x)=-B_{q,p}.
\]
The first product in (10b) has only smaller outer pole orders; the remaining two terms give precisely the forward and reverse binomials in (10a).

The integral Bézout identity
\[
\boxed{
(1+w)^{h+1}A_h(w)
+(-w)^{h+1}A_h(-1-w)=1
}
\tag{10c}
\]
follows from congruences modulo \(w^{h+1}\) and \((1+w)^{h+1}\). The difference from one has degree at most \(2h+1\) and is divisible by their monic product of degree \(2h+2\).

To apply it, put \(x=zy\) and \(w=z^{-1}\). The two small-argument truncations obey
\[
A_h(w)\equiv(1+w)^{-h-1},\qquad
A_h(w/y)\equiv y^{h+1}(y+w)^{-h-1}
\pmod{w^{h+1}}.
\]
After extracting the factor \(w^2(y+w)^{2h}\) from (10b), the resulting bracket is, modulo \(w^{h+1}\),
\[
[(1+w)(y+w)]^{-h-1}
\left[
1-(1+\eta)^{h+1}A_h(\eta)
-(-\eta)^{h+1}A_h(-1-\eta)
\right],
\qquad \eta=\frac{y+w}{1-y}.
\]
It vanishes by (10c). Consequently
\[
\boxed{
H_h(z,zy)=O(z^{-h-3}),
\qquad
B_{q,p}=0\quad\text{if }p\geq h+q.
}
\tag{10d}
\]
This is a coefficient identity over the integers. It does not estimate the separate actual circle inputs.

For a surviving right Casimir, its weight is \(b=2h-p-1\). The left-circle transport in (8) produces an index \(J\geq q\). Every state coefficient of the resulting circle has weight at least
\[
b+h+J+1\geq3h-p+q\geq2h+1.
\]
Every charged residual circle also has that lower bound, because its right charge is nonzero and hence its right-input weight is at least \(h\). The neutral commutator rows have right input \(v^i*_h u_j\) of weights at least \(h\). Thus the complete actual state, after all its original sums, satisfies
\[
\boxed{
\mathfrak S_h[Q]\in
\bigoplus_{d=2h+Q+1}^{10h+Q}U_d,
\qquad Q\geq0.
}
\tag{10e}
\]
In particular, all output rows through weight \(2h\) cancel in the complete primitive canonical numerator. Internal neutral rows, including the vacuum and stress ranges, are not removed by this output cancellation.

The vacuum-right part is delayed rather than discarded. The first nonzero coefficient on the boundary is
\[
\boxed{
B_{q,h+q-1}
=\binom{2h+1}{h}
\binom{2h+q+1}{h}
\binom{h+q}{h},
\qquad 1\leq q\leq h.
}
\tag{10f}
\]
For example, the vacuum-right mode \(p=2h-1\) starts at \(q=h\). Formula (10f) follows by retaining the first truncation error
\(A_h(w)-(1+w)^{-h-1}=(-1)^h\binom{2h+1}{h}w^{h+1}+O(w^{h+2})\)
in the preceding calculation. The required coefficients of
\((1-y)^{-h-1}A_h(y/(1-y))\)
are \(1\) in degree zero, zero in degrees \(1,\ldots,h\), and
\((-1)^h\binom{h+k}{h}\binom{k-1}{h}\) in degree \(k\geq h+1\).

For an explicit entire vacuum state, put \(D=\dim H\) and
\[
\begin{aligned}
V_h(y)&=-\sum_{q=0}^{4h-1}B_{q,2h-1}y^q\in y^h\mathbb Z[y],\\
P_p(y)&=\sum_{\rho=0}^{h}\alpha_\rho y^\rho
\sum_{k=0}^{p}
\binom{2h}{p-k}\binom{-h-\rho-1}{k}
(1+y)^{h+k+1},\\
\lambda_{p,J}&=[y^J]V_h(y)P_p(y).
\end{aligned}
\]
The vacuum-right contribution to (9) is exactly
\[
\boxed{
(-1)^hD
\sum_{p=0}^{2h-2}\sum_J\lambda_{p,J}
\sum_{r\geq0}
\binom{3h-p-1}{2h+J+1-r}
T^{[r]}\mathcal C_p.
}
\tag{10g}
\]
This is the actual creation formula for
\(C_{h,J}(\mathcal C_p,\mathbf1)\).
All \(J\geq h\). The omitted \(p=2h-1\) has vacuum first input and its entire circle is zero. The scalar \(D\) and the Casimir \(\mathcal C_p\) are the two original contractions. No assertion that the retained state (10g) vanishes is made.

## Literal physical circle transfer

For arbitrary homogeneous invariant tensor states \(a,b\in U\), define the physical invariant-label full circle at level \(n/m<1\) by
\[
C^{\mathrm{phys}}_{0,k}(a,b)
=\operatorname{Res}_z
\frac{(1+z)^{\operatorname{wt}a}}{z^{k+2}}
Y(a,z)b,\qquad k\geq0.
\tag{11}
\]
This is the \(r=0\) specialization of the actual higher twisted-circle presentation: \(\delta_0=1\) and \(d_0=2\), as in [the selected-level physical family](permutation-higher-circle-return.md#actual-twisted-circle-family). The inputs in (11) are the actual invariant tensors themselves, so no Fourier normalization factor is introduced.

Polynomial expansion gives the literal state identity
\[
\boxed{
C_{h,q}(a,b)
=\sum_{j=0}^{h}\binom hj
C^{\mathrm{phys}}_{0,\,2h+q-j}(a,b).
}
\tag{12}
\]
All displayed physical indices are at least \(h+q\geq0\). The same identity holds componentwise for the inhomogeneous inputs in (9)–(10).

Apply (12) to those grouped expressions. This constructs an explicit physical tensor-circle source \(\mathfrak P_h[Q]\) such that
\[
\boxed{
\mathfrak S_h[Q]
=\mathfrak P_h[Q]+\mathfrak R_h[Q],
\qquad
\mathfrak R_h[Q]
=\sum_{\beta:\,c_\beta\ne0}
a_\beta C_{h,q_\beta+Q}(a_\beta',b_\beta').
}
\tag{13}
\]
Equation (13) is equality of actual states, not merely their bottom actions. The residual has only first charges \(-2,-1,+1\).

If a supplied canonical tensor order contains the displayed opposite-product inputs at their original clearings, (12) spends no further scalar or Gram denominator. A three-sector order abstractly contained in \(U\) does not by itself prove that canonical containment. Its actual [neutral numerator and correction costs](charged-neutral-source-reconstruction.md) remain part of an integral use of (13).

## Complete deck residual tuple

Fix a nonzero lower seed block \(V_s\), \(0\leq s<n\), and put
\[
t=n-s,\qquad
\lambda_s=h-\frac tm,\qquad
f(x)=(1+x)^{-t/m}.
\tag{14}
\]
Use the actual phases, sector bottoms and endpoint intervals
\([A_{s,c},B_{s,c}]\)
from [the exact deck return](charged-fractional-circle-return.md#exact-bottom-of-each-physical-deck). In particular, first charge \(-2\) has at most one retained path, while both charge-one orientations have \(O(h)\) paths.

For a fixed charged row write \(R_\beta=d_\beta+e_\beta+2h\) and \(\alpha_c=\{ct/m\}\). Set
\[
L_{\beta,r}
=(a_\beta')_{d_\beta-h-1+r+\alpha_c}
(b_\beta')_{e_\beta+h-1-r-\alpha_c},
\]
\[
J_{\beta,r}
=\sum_{j=0}^{d_\beta+e_\beta-1}
\binom{d_\beta-h-1+r+\alpha_c}{j}
(a_\beta')_j b_\beta'.
\tag{15}
\]
The second line is a literal neutral state. By (5), every such state has weight at most \(8h-2\).

Keep the residual as an actual tuple of operators and neutral states:
\[
\mathcal W_{\beta,r}^{s}=
\begin{cases}
0,&r<A_{s,c}\ \text{and}\ r\leq B_{s,c},\\
(L_{\beta,r}|_{V_s},0),&A_{s,c}\leq r\leq B_{s,c},\\
(0,J_{\beta,r}),&r>B_{s,c}.
\end{cases}
\tag{16}
\]
Its evaluation is \(\operatorname{ev}_s(T,w)=T+o(w)|_{V_s}\). The last case retains the actual singular state even in a gap where both ordered paths act by zero. Actual relations among states or among operators may be imposed before taking any coefficient span; the labels are not declared independent.

The complete fixed-source tuple is
\[
\mathscr R_s[Q]
=
\sum_{\beta:\,c_\beta\ne0}a_\beta
\sum_{r=0}^{R_\beta}
\sum_{i=0}^{R_\beta-r}
\binom{2h-r}{i}
\binom{-\alpha_{c_\beta}}{Q+q_\beta+1+r+i}
\mathcal W_{\beta,r}^{s}.
\tag{17}
\]
The accepted actual mode identity, now applied after the prescribed source contraction, gives
\[
\boxed{
\operatorname{ev}_s\mathscr R_s[Q]
=o(\mathfrak S_h[Q])|_{V_s}.
}
\tag{18}
\]
The physical-circle part (13) acts by zero. All original \(i,j\) sums in (17) are retained, and the whole singular state is their sum before its canonical neutral coefficient is estimated.

## Three fractional branches and rational return

Put \(k_{\beta,r,i}=q_\beta+1+r+i\leq K\). Define the actual coefficient polynomials
\[
\begin{aligned}
P_{s,c}(x)
&=\sum_{\beta:\,c_\beta=c}\sum_{r,i}
a_\beta\binom{2h-r}{i}
x^{K-k_{\beta,r,i}}\mathcal W_{\beta,r}^{s},
\qquad c=-2,-1,+1,\\
P_{s,\mathrm{rat}}(x)
&=-\sum_{\beta:\,c_\beta\ne0}\sum_{r,i}
a_\beta\binom{2h-r}{i}
x^{K-k_{\beta,r,i}}
\left(\sum_{\ell=0}^{k_{\beta,r,i}-1}
\binom{-\alpha_{c_\beta}}{\ell}x^\ell\right)
\mathcal W_{\beta,r}^{s}.
\end{aligned}
\tag{19}
\]
The ranges of \(r,i\) are those in (17). Every polynomial in (19) has degree at most \(K-1\). These are the already-summed actual source coefficients; no separate bound is imposed on an individual \(\beta\) row.

The full generating family is
\[
\boxed{
\begin{aligned}
\mathscr X_s(x)
:=\sum_{Q\geq0}x^Q\mathscr R_s[Q]
=x^{-K}\Big[
&P_{s,+1}(x)f(x)
+\frac{P_{s,-1}(x)f(x)^{-1}
+P_{s,-2}(x)f(x)^{-2}}{1+x}\\
&+P_{s,\mathrm{rat}}(x)
\Big].
\end{aligned}}
\tag{20}
\]
This follows by summing the exact tails
\[
\sum_{Q\geq0}
\binom{-\alpha_c}{Q+k}x^Q
=x^{-k}\left((1+x)^{-\alpha_c}
-\sum_{\ell=0}^{k-1}\binom{-\alpha_c}{\ell}x^\ell\right).
\]
All negative powers on the right of (20) cancel. This is a regular family by construction.

The rational polynomial \(P_{s,\mathrm{rat}}\) is essential. It is the combined Taylor subtraction from the charged circles. Removing actual neutral-labelled circles does not make this rational return vanish.

Since
\[
(1+x)^{-\alpha_{+1}}=f,\quad
(1+x)^{-\alpha_{-1}}=(1+x)^{-1}f^{-1},\quad
(1+x)^{-\alpha_{-2}}=(1+x)^{-1}f^{-2},
\]
the entire source lies in the single Kummer carrier
\[
\boxed{
\mathscr X_s(x)
=x^{-K}u_s(x)^{-1}
\left(C_0(x)+C_1(x)f+C_2(x)f^2+C_3(x)f^3\right),
}
\tag{21}
\]
where
\[
\begin{aligned}
u_s&=(1+x)f^2,\\
C_0&=P_{s,-2},&C_1&=P_{s,-1},\\
C_2&=(1+x)P_{s,\mathrm{rat}},&
C_3&=(1+x)P_{s,+1}.
\end{aligned}
\tag{22}
\]
Here \(u_s\) is an integral scalar unit at two and three. The bounds are
\[
\deg C_0,\deg C_1\leq K-1,\qquad
\deg C_2,\deg C_3\leq K.
\]
There is no fourth power of \(f\) in this primitive source. A differently oriented additional source may introduce it; it is not silently added to (21).

## Exact finite extraction and scope

Because \(m\) is prime and \(0<t<m\), the equation
\(f^m=(1+x)^{-t}\)
has Kummer degree \(m>3\). Apply the [joint coefficient-span theorem](joint-fractional-source-carrier.md#joint-coefficient-span) to the already-summed polynomial in (21). Its norm degree is bounded by
\[
D
=\max_{0\leq j\leq3}
\bigl(m\deg C_j-tj\bigr)+3t
\leq mK+t,
\tag{23}
\]
using \(m>2t\). Thus the first
\[
\boxed{
B_s=(m-1)K+t+1
\leq10h(m-1)+(n-s)+1
}
\tag{24}
\]
coefficients of \(\mathscr X_s\) span exactly the same integral coefficient module as the complete retained \(C_0,C_1,C_2,C_3\). Exact degrees or cancellations may lower this bound. The theorem supplies a unit-minor left inverse, not merely generic linear independence.

This statement can be applied to the actual tuple (16), preserving the literal neutral-state inputs, or after the evaluation map in (18), retaining cancellations between the path and zero-mode terms. Those are different carriers and their conductors need not agree. In either carrier, all original coevaluation sums are performed before the coefficient module is formed.

If the finite actual input maps carry an original clearing \(\Gamma^2\), every scalar coefficient used above is integral at two and three and the extraction preserves that clearing. This does not manufacture the fractional-mode lattice bounds, convert an abstract neutral order to the canonical tensor order, or infer separate charge-two integrality from the whole opposite-state construction.

The isolated coefficient \(Q=0\) is the original primitive source. Its conductor can be smaller than that of the whole common-shift family; (24) is an exact statement about the latter. Likewise, finite coefficient extraction at \(x=0\) does not justify substituting an infinite circle series at the second endpoint \(\xi=(1-y)/y\). That completion or finite cancellation remains part of the separate complete-\(E\) source comparison.

Equations (9)–(13) give an actual physical-circle part and a finite prescribed charged residual. Equations (17)–(24) give its complete lower-deck state/operator carrier with no omitted Taylor boundary. A vanishing of the complete residual, or its return to physical tensor circles at the original canonical normalization, is not established here.

Author check: the new opposite-pair coefficient formula (10a) gives 56 exact triangular zeros and 21 first-boundary values agreeing with (10d) and (10f). These are checks of the new grouped coefficient identities; no unchanged certificate or VOA family was scanned.
