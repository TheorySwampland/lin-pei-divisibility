# Charged higher associator source

Author derivation, 2026-10-27, batch 44, continuing from `6566892`. The [entry](../ENTRY.md) was reread in full, together with the current next step. The higher-Zhu associator has an explicit finite integer witness in the existing full higher-circle presentation. An additional literal residue formula transports every such circle through the left product appearing in the primitive quartic source.

The witness keeps all homogeneous components of nonprimary inputs and every original field label. After the primitive coevaluation is inserted, it contains neutral, opposite-charge, and charge-\((-2,+2)\) circle inputs. The latter do not cancel in this displayed labelled source. One specified top/top circle coefficient is divisible by six, with an integral half retained; no evenness of the remaining charged source is inferred. These are magnetic circle witnesses and are not a magnetic-to-physical source map.

## Actual presentation

Let \(h\geq0\) be the higher level. For homogeneous \(a\) of weight \(A\), put

\[
\begin{aligned}
\alpha_r&=(-1)^r\binom{h+r}{r},\qquad 0\leq r\leq h,\\
\beta_{r,i}&=\binom{h+r+i}{i},\qquad i\geq0,\\
a*_h b
&=\sum_{r=0}^h\alpha_r\operatorname{Res}_z
\frac{(1+z)^{A+h}}{z^{h+r+1}}Y(a,z)b,\\
\mathsf C_{h,q}(a,b)
&=\operatorname{Res}_z
\frac{(1+z)^{A+h}}{z^{2h+2+q}}Y(a,z)b,
\qquad q\geq0.
\end{aligned}
\tag{1}
\]

The last line is the full higher-circle family already used in [the integral presentation](higher-zhu-relative-trace.md#the-integral-definition-matters). Its span is not saturated. Inhomogeneous first inputs are split into their actual homogeneous components; no quasiprimary projection is used. The enlarged presentation also contains the specified divided-translation relations, but the associator witness below needs only the circles in (1).

For \(m\geq k\geq0\), write the generalized circle as the following literal finite sum:

\[
\begin{aligned}
\mathsf C^{[k]}_{h,m}(a,b)
&=\operatorname{Res}_z
\frac{(1+z)^{A+h+k}}{z^{2h+2+m}}Y(a,z)b\\
&=\boxed{\sum_{e=0}^{k}\binom ke\mathsf C_{h,m-e}(a,b).}
\end{aligned}
\tag{2}
\]

Every index \(m-e\) is nonnegative. This equality is polynomial expansion, not an integral deduction from only the single circle \(\mathsf C_{h,0}\).

## Finite associator witness

Let \(a,b,c\) be homogeneous of nonnegative weights \(A,B,C\). Define actual finite right-input states

\[
\begin{aligned}
D_{r,s,i}(b,c)
&=\operatorname{Res}_z
(1+z)^{B+h+r}z^{i-h-s-1}Y(b,z)c\\
&=\sum_{t=0}^{B+h+r}\binom{B+h+r}{t}
b_{t+i-h-s-1}c,\\
E_i(a,c)
&=\operatorname{Res}_z(1+z)^{A+h}z^iY(a,z)c\\
&=\sum_{t=0}^{A+h}\binom{A+h}{t}a_{t+i}c.
\end{aligned}
\tag{3}
\]

Nonnegative grading gives

\[
D_{r,s,i}=0\quad(i>B+C+h+s),
\qquad E_i=0\quad(i>A+C-1).
\tag{4}
\]

A sum with an upper limit below its lower limit is understood to be empty. The exact unscaled associator is

\[
\boxed{
\begin{aligned}
\mathfrak A_h(a,b,c)
&:=(a*_h b)*_h c-a*_h(b*_h c)\\
&=\sum_{r,s=0}^h\alpha_r\alpha_s
\Bigg[
\sum_{i=h-r+1}^{B+C+h+s}
\beta_{r,i}
\mathsf C_{h,r+i-h-1}\bigl(a,D_{r,s,i}(b,c)\bigr)\\
&\hspace{22mm}
 +(-1)^{h+r}\sum_{i=0}^{A+C-1}
\beta_{r,i}
\mathsf C^{[r]}_{h,r+s+i}\bigl(b,E_i(a,c)\bigr)
\Bigg].
\end{aligned}}
\tag{5}
\]

In the first family, \(r+i-h-1\geq0\). In the second, (2) has \(m=r+s+i\geq r=k\). Thus (5), followed by (2), is a finite integer combination of precisely the circles in (1), with coefficient one on the original associator. No scalar multiple of the associator, translation factorial, or generic semisimplicity argument is used.

The identity is trilinear. Consequently it applies componentwise when an input is a previously fused, inhomogeneous state such as \(b*_h c\). All modes in (3), including those with charged output, remain actual source labels.

## Two-contour derivation

The proof starts from the actual residue expansion used for [Dong–Li–Mason, Theorem 2.3(i)](https://arxiv.org/html/q-alg/9612010#S2). Here every discarded high-pole term is retained as the explicit circle in (5).

Weight bookkeeping in the first star product gives the iterate kernel

\[
\begin{aligned}
(a*_h b)*_h c
=\sum_{r,s=0}^h\alpha_r\alpha_s
\operatorname{Res}_y\operatorname{Res}_x
Y(Y(a,x)b,y)c\,
\frac{(1+x+y)^{A+h}(1+y)^{B+h+r}}
{x^{h+r+1}y^{h+s+1}}.
\end{aligned}
\tag{6}
\]

This formula uses the actual weight of every \(a_m b\), rather than assuming that it is primary. The Jacobi identity changes (6) into the difference of the two ordered expansions of

\[
\frac{(1+z_1)^{A+h}(1+z_2)^{B+h+r}}
{(z_1-z_2)^{h+r+1}z_2^{h+s+1}}.
\tag{7}
\]

The first ordering has

\[
\iota_{z_1,z_2}(z_1-z_2)^{-h-r-1}
=\sum_{i\geq0}\beta_{r,i}
z_1^{-h-r-1-i}z_2^i.
\tag{8}
\]

For \(i>h-r\), its \(z_1\) pole is a full higher circle. Taking the \(z_2\) residue gives exactly the first family in (5).

The reverse expansion is

\[
\iota_{z_2,z_1}(z_1-z_2)^{-h-r-1}
=(-1)^{h+r+1}\sum_{i\geq0}\beta_{r,i}
z_1^iz_2^{-h-r-1-i}.
\tag{9}
\]

The Jacobi subtraction changes its sign to \((-1)^{h+r}\). The \(z_1\) residue is \(E_i(a,c)\), and the remaining \(z_2\) residue is \(\mathsf C^{[r]}_{h,r+s+i}(b,E_i)\). This is the second family in (5).

The low forward part, \(0\leq i\leq h-r\), is exactly \(a*_h(b*_h c)\). Its entire scalar cancellation is the polynomial identity

\[
\boxed{
\sum_{r=0}^{h}\alpha_r u^r(1+y)^r
\sum_{i=0}^{h-r}\beta_{r,i}(yu)^i
=\sum_{r=0}^{h}\alpha_r u^r.}
\tag{10}
\]

Indeed, the coefficient of \(u^k\), \(0\leq k\leq h\), on the left is

\[
\begin{aligned}
\sum_{r=0}^k\alpha_r\beta_{r,k-r}(1+y)^r y^{k-r}
&=\binom{h+k}{k}
\sum_{r=0}^k(-1)^r\binom kr(1+y)^r y^{k-r}\\
&=(-1)^k\binom{h+k}{k}=\alpha_k.
\end{aligned}
\tag{11}
\]

This proves (5) by an integer cancellation before passing to any quotient. A new exact calculation also compared the direct mode expansion of the associator with the circle expansion (5) on free ordered mode words, for \(h=0,1,2,3\) and \(A,B,C=1,2,3\). All 108 comparisons passed. These are coefficient checks of the displayed witness, not tests of VOA families or an audit of unchanged results.

## Literal left product

The primitive source also contains a star product to the left of an associator. For homogeneous \(u,a\), with \(U=\operatorname{wt}u\), the needed transport is

\[
\boxed{
\begin{aligned}
u*_h\mathsf C_{h,q}(a,b)
={}&\mathsf C_{h,q}(a,u*_h b)\\
&+\sum_{\rho=0}^h\alpha_\rho
\sum_{j=0}^{U+h}\sum_{k\geq0}
\binom{U+h}{j}\binom{-h-\rho-1}{k}\\
&\hspace{9mm}\cdot
\mathsf C^{[h+k+1]}_{h,h+\rho+q+k+1}
\bigl(u_{j+k}a,b\bigr).
\end{aligned}}
\tag{12}
\]

The mode output is zero when \(j+k>U+\operatorname{wt}a-1\), so this is finite. Every generalized circle satisfies

\[
(h+\rho+q+k+1)-(h+k+1)=\rho+q\geq0.
\tag{13}
\]

Thus (2) again makes (12) an explicit integer combination of full circles. In particular, all wrapped associators in the primitive source have literal witnesses; an abstract ideal theorem is not needed for this step.

For a direct proof, commute \(Y(u,z_1)\) past \(Y(a,z_2)\) in the two independent residues. The reordered term is the first line of (12). In the commutator residue, expand the first kernel at \(z_1=z_2+x\):

\[
\begin{aligned}
(1+z_2+x)^{U+h}
&=\sum_{j=0}^{U+h}\binom{U+h}{j}
(1+z_2)^{U+h-j}x^j,\\
(z_2+x)^{-h-\rho-1}
&=\sum_{k\geq0}\binom{-h-\rho-1}{k}
z_2^{-h-\rho-1-k}x^k.
\end{aligned}
\tag{14}
\]

The \(x\) residue supplies \(u_{j+k}a\), of its actual weight \(U+\operatorname{wt}a-j-k-1\). Relative to that weight, the remaining numerator has the extra exponent \(h+k+1\), while the circle index is \(h+\rho+q+k+1\). This proves (12), including all nonprimary terms.

## Primitive quartet charge

Return now to the actual magnetic problem, with \(h=nm>0\), odd \(m>3\), \(P^0=U\), and original top bases \(u_i\in P^+_h\), \(v^i\in P^-_h\). Insert

\[
(a,b,c,d)=(v^i,u_i,v^j,u_j)
\tag{15}
\]

in the [primitive source identity](charged-primitive-state-source.md#explicit-associator-source). Its four associator terms are

\[
\begin{aligned}
&\mathfrak A_h(a,b,c*_h d)
-\mathfrak A_h(a,c,b*_h d)\\
&\hspace{8mm}-a*_h\mathfrak A_h(b,c,d)
+a*_h\mathfrak A_h(c,b,d).
\end{aligned}
\tag{16}
\]

Apply (5) to each actual homogeneous component and then (12) where needed. The final ordered circle-input charges are as follows. Charges in the table are magnetic charges in \(A\), not physical tensor-slot labels.

| Source term | Inner circle-input charge | Final circle-input charge |
| --- | --- | --- |
| \(\mathfrak A_h(a,b,c*_h d)\) | \((-1,+1)\), \((+1,-1)\) | The same pairs |
| \(-\mathfrak A_h(a,c,b*_h d)\) | \((-1,+1)\) | \((-1,+1)\); its right label still contains the actual \(+2\) state \(b*_h d\) |
| \(-a*_h\mathfrak A_h(b,c,d)\) | \((+1,0)\), \((-1,+2)\) | \((+1,-1)\), \((0,0)\), \((-1,+1)\), \((-2,+2)\) |
| \(+a*_h\mathfrak A_h(c,b,d)\) | \((-1,+2)\), \((+1,0)\) | \((-1,+1)\), \((-2,+2)\), \((+1,-1)\), \((0,0)\) |

The [commutator source](charged-higher-commutator-source.md) supplies the remaining \(a*_h(\mathfrak Q_h(b,c)*_h d)\). Its divided-translation right product is a full-circle sum with inner charges \((0,+1)\). Formula (12) gives only final charges \((0,0)\) and \((-1,+1)\) for that contribution. Thus it does not remove the charge-\((-2,+2)\) family in the two wrapped associators by an opposite labelled family of its own.

The first two rows in the table do not justify a three-sector assertion for every construction: the second row contains a same-charge intermediate state even though its final circle labels are opposite. Both final labels and their actual mode paths must be retained.

## Retained charge-two source

The entire \((-2,+2)\) part of the displayed witness for

\[
\sum_{i,j}\left[
-v^i*_h\mathfrak A_h(u_i,v^j,u_j)
+v^i*_h\mathfrak A_h(v^j,u_i,u_j)\right]
\tag{17}
\]

has an explicit finite coefficient formula. Set binomial coefficients with a negative lower index, or a lower index above a nonnegative upper index, to zero. Negative upper indices use the integral generalized binomial convention. For
\(0\leq q\leq3h-1\) and \(-2h\leq n\leq h-1\), put

\[
\begin{aligned}
B_{q,n}
=\sum_{r,s=0}^h\alpha_r\alpha_s
\Bigg[&
\binom{2h+q+1}{h+q+1-r}
\binom{2h+r}{n+r+s-q}\\
&-(-1)^{h+r}\sum_{i=0}^{h-1}
\beta_{r,i}\binom r{r+s+i-q}\binom{2h}{n-i}
\Bigg].
\end{aligned}
\tag{18}
\]

These are exactly the coefficients of
\(\mathsf C_{h,q}(v^j,(u_i)_n u_j)\)
before the outer left product is transported. The first line comes from the forward family of \(\mathfrak A_h(v^j,u_i,u_j)\); the second comes from the reverse family of \(-\mathfrak A_h(u_i,v^j,u_j)\). The same-charge gap gives the upper bound \(n\leq h-1\), with no vacuum substitution.

For \(0\leq p\leq h-1\) and \(0\leq J\leq6h-1\), define the left-transport coefficient

\[
T_{q,p,J}
=\sum_{\rho=0}^h\alpha_\rho
\sum_{k=0}^{p}
\binom{2h}{p-k}\binom{-h-\rho-1}{k}
\binom{h+k+1}{h+\rho+q+k+1-J}.
\tag{19}
\]

It is the coefficient from (12) of the first input \((v^i)_p v^j\). The full retained pair is therefore

\[
\boxed{
\sum_{i,j}\sum_{q=0}^{3h-1}\sum_{n=-2h}^{h-1}
\sum_{p=0}^{h-1}\sum_{J=0}^{6h-1}
B_{q,n}T_{q,p,J}
\mathsf C_{h,J}\bigl((v^i)_p v^j,(u_i)_n u_j\bigr).}
\tag{20}
\]

All inputs in (20) are actual charged states. Their weights are respectively \(2h-p-1\in[h,2h-1]\) and \(2h-n-1\in[h,4h-1]\). No additional charge-two coevaluation has been introduced. An exact comparison of (18) and (19) with their unsummed residue coefficients checked all their displayed index ranges for \(h=1,2,3,4\): all 2,070 new coefficient comparisons passed.

## Local source coefficient

One labelled component of (20) survives the full \(i,j\) contraction. Put

\[
M(h)=\binom{2h+1}{h},
\qquad \gamma_h=M(h)\bigl(M(h)-(-1)^h\bigr).
\tag{21}
\]

Then the coefficient of the top/top, index-zero family is

\[
\boxed{
\gamma_h\sum_{i,j}
\mathsf C_{h,0}\bigl((v^i)_{h-1}v^j,(u_i)_{h-1}u_j\bigr).}
\tag{22}
\]

To see this, \(J=0\) in (19) forces \(\rho=q=0\). Vandermonde gives

\[
T_{0,p,0}
=\sum_{k=0}^{p}\binom{2h}{p-k}\binom{-h-1}{k}
=\binom{h-1}{p},
\tag{23}
\]

so \(T_{0,h-1,0}=1\). The inner coefficient (18) reduces to

\[
\begin{aligned}
B_{0,h-1}
=M(h)(-1)^{h+1}\left[
1-\left(\binom{2h}{h+1}-(-1)^{h+1}M(h)\right)
+\binom{2h}{h-1}\right]
=\gamma_h.
\end{aligned}
\tag{24}
\]

For this reduction, use
\(\alpha_r\beta_{r,h+1-r}=(-1)^r M(h)\binom{h+1}{r}\)
and the coefficient of \(x^{h+1}\) in
\((1+x)^{3h+1}(1+x)^{-h-1}\), retaining the omitted last term of its truncated sum. The two displayed central binomial coefficients in (24) agree.

For \(h>0\), \(\gamma_h\neq0\). Interchanging \(i,j\) multiplies each charged top product in (22) by \((-1)^h\), so their two signs cancel. Thus coevaluation symmetry does not remove this component. This is a surviving component of the **displayed labelled source**; it is not a claim that its evaluation is nonzero in every eligible VOA, or that every possible alternative witness must retain the same labels.

There is an exact local coefficient gain:

\[
\boxed{\gamma_h\in6\mathbb Z,
\qquad \gamma_h/2\in\mathbb Z.}
\tag{25}
\]

Evenness follows because the two factors in (21) are consecutive up to sign. For the factor three, Lucas's identity gives
\(M(h)\equiv0\) or \((-1)^h\pmod3\). One direct digit proof separates \(h=3k,3k+1,3k+2\). The middle case is zero. The last reduces to \(M(k)\), with the same parity sign. In the first case it reduces to \(\binom{2k}{k}\): this is zero if a ternary digit of \(k\) is two, and otherwise equals \((-1)^{s_3(k)}=(-1)^h\). Hence three divides the product in (21).

The factor need not be four: at the integer parameter \(h=5\), \(M(5)=462\) and \(\gamma_h=213906\equiv2\pmod4\). The integral half in (25) must therefore remain in a secondary residue. This is only the coefficient of (22); no evenness or divisibility by three has been shown for all the other terms of (20), or for the full charged source.

## Integral model and source boundary

Let a supplied full magnetic vertex model be mode closed, with the divided-coordinate operations required by the existing presentation. Choose \(u_i\) in its positive top lattice and retain the original scalar \(c=\pi^{\delta_{\mathrm{top}}}\) with \(cv^i\) in the opposite top lattice. Formulas (3), (5), and (12) are multilinear in the original inputs and have integer coefficients. Every substituted quartic source term therefore contains exactly the two original dual insertions \(v^i,v^j\). Consequently multiplying by \(c^2\) places the complete associator witness and all its outer transports in the literal integral full-circle span of that model.

The coefficient gain in (25) can be used on its particular source component at this same normalization, with its integral half retained. It supplies no conductor reduction for the other components and no uniform bound as the auxiliary prime varies.

The weaker three-sector state-map premise still constructs the original neutral \(F_h\) and \(X_h\). It does not automatically construct the charge-two intermediate in the second row of the table, or the two charged labels in (20). Conversely, a bound for traced matrices alone supplies no state-level witness here. The actual charge paths, not only the neutral total output, determine the required premise.

Together with [the commutator witness](charged-higher-commutator-source.md), equations (5) and (12) give an integral magnetic full-circle source for the exact primitive difference \(F_h-X_h-Y_h\), at coefficient one and at the original two-dual conductor when the full model is supplied. This removes its generic-associativity gap. It does not identify the magnetic circle inputs with physical Fourier tensor inputs or prove their return to the original physical relation module. In particular, the retained \((-2,+2)\) labels are not neutral tensor-circle labels merely because their output is neutral. The remaining magnetic-to-physical comparison, all lower seed-grade corrections, and the complete arithmetic endpoint remain unresolved.
