# Charged higher commutator source

Author derivation, 2026-10-27, batch 44. The [entry](../ENTRY.md) and current next step were read in full. The higher-Zhu commutator defect has an explicit finite integer expression in divided translation Ward relations. Right multiplication converts that expression into full higher circles, and an explicit left transport gives a complete circle witness for the wrapped commutator term in [the primitive state source](charged-primitive-state-source.md).

The final circle inputs are neutral–neutral or opposite charged pairs. They retain the two original top duals and have the original two-dual conductor under the stated three-sector state maps. These are magnetic higher-circle sources. Their output neutrality does not identify them with physical permutation tensor circles.

## Actual relation and scalar kernel

Fix a nonnegative level \(h\). For homogeneous states \(a,b\) of weights \(p,q\), use the actual finite higher-Zhu product

\[
a*_h b
=\sum_{s=0}^{h}(-1)^s\binom{h+s}{s}
\operatorname{Res}_z
\frac{(1+z)^{p+h}}{z^{h+s+1}}Y(a,z)b.
\tag{1}
\]

Put

\[
\begin{aligned}
K(a,b)&=\operatorname{Res}_z(1+z)^{p-1}Y(a,z)b,\\
\mathfrak Q_h(a,b)&=a*_h b-b*_h a-K(a,b),\\
S_h(z)&=\sum_{s=0}^{h}(-1)^s
\binom{h+s}{s}z^{-h-s-1},\\
f_{h,p}(z)&=(1+z)^{p+h}S_h(z).
\end{aligned}
\tag{2}
\]

Generalized binomial coefficients with an integer upper argument are integers; a negative lower argument means zero.

The required finite Laurent identity is

\[
\boxed{
\sum_{s=0}^{h}\binom{h+s}{s}
\frac{(-1)^s(1+z)^{h+1}-(-1)^h(1+z)^s}
{z^{h+s+1}}
=1.}
\tag{3}
\]

One coefficient proof multiplies by \(z^{2h+1}\). The first numerator differs from \(z^{2h+1}\) by a polynomial of degree at most \(h\), since \(S_h(z)\) is the Laurent expansion of \((1+z)^{-h-1}\) truncated through \(z^{-2h-1}\). Its Taylor coefficients at \(z=-1\) agree with the second numerator by

\[
\sum_{s=0}^{k}\binom{h+s}{s}\binom{h-s}{k-s}
=\binom{2h+1}{k},
\qquad 0\leq k\leq h.
\tag{4}
\]

The latter identity follows by taking the coefficient of \(t^k\) in \((1+t)^h\sum_{s\geq0}\binom{h+s}{s}(t/(1+t))^s=(1+t)^{2h+1}\). Thus (3) is a finite identity over \(\mathbb Z\).

## Divided translation witness

For a homogeneous state \(c\) of weight \(w\), define

\[
\boxed{
\mathsf D_r(c)=L_{-1}^{[r]}c-\binom{-w}{r}c,
\qquad r\geq1.}
\tag{5}
\]

Here \(L_{-1}^{[r]}c=c_{-r-1}\mathbf1\). This is an actual integral state operation on a vertex lattice; no division by \(r!\) is performed. The full higher presentation retains all relations (5), as in [the higher-circle definition](permutation-higher-circle-return.md#kernel-at-the-selected-level).

Let \(\phi(z)=-z/(1+z)\). Actual skew symmetry gives the exact series identity

\[
\boxed{
\begin{aligned}
&Y(a,z)b-(1+z)^{-p-q}Y(b,\phi(z))a\\
&\qquad=
\sum_{j\in\mathbb Z}\sum_{r\geq1}
(-1)^{j+1}z^{r-j-1}\mathsf D_r(b_j a).
\end{aligned}}
\tag{6}
\]

Indeed, the homogeneous state \(b_j a\) has weight \(p+q-j-1\). Expand \(e^{zL_{-1}}\) in divided translations in the skew formula and subtract its binomial series \((1+z)^{-(p+q-j-1)}\). No primary projection is used.

Applying the residue kernel \(f_{h,p}\) to the second term on the left of (6), then substituting \(z=\phi(x)\), gives

\[
(-1)^h\sum_{s=0}^{h}\binom{h+s}{s}
\operatorname{Res}_x
\frac{(1+x)^{q+s-1}}{x^{h+s+1}}Y(b,x)a.
\]

By (3), subtracting \(b*_h a\) from this expression gives \(-K(b,a)\). Applying instead the kernel \((1+z)^{p-1}\) to that second term gives \(-K(b,a)\) directly. Subtracting these two exact residue statements proves

\[
\boxed{
\mathfrak Q_h(a,b)
=\operatorname{Res}_z
\bigl(f_{h,p}(z)-(1+z)^{p-1}\bigr)
\left(Y(a,z)b-(1+z)^{-p-q}Y(b,\phi(z))a\right).}
\tag{7}
\]

Equation (3) also puts its scalar kernel in the useful form

\[
f_{h,p}(z)-(1+z)^{p-1}
=(-1)^h\sum_{s=0}^{h}\binom{h+s}{s}
\frac{(1+z)^{p+s-1}}{z^{h+s+1}}.
\tag{8}
\]

Define the explicit integer coefficient

\[
\boxed{
\chi_{h,p}(j,r)
=(-1)^{h+j+1}
\sum_{s=0}^{h}\binom{h+s}{s}
\binom{p+s-1}{h+s+j+1-r}.}
\tag{9}
\]

Residue extraction from (6)–(8) gives the finite literal witness

\[
\boxed{
\mathfrak Q_h(a,b)
=\sum_{j=-2h}^{p+q-1}
\sum_{r=1}^{2h+j+1}
\chi_{h,p}(j,r)\,\mathsf D_r(b_j a).}
\tag{10}
\]

The upper bound on \(j\) is the actual nonnegative weight bound; the lower bound and the bound on \(r\) come from the lowest Laurent power \(-2h-1\) in (8). Every divided translation in (10) has weight at most \(p+q+2h\). Empty index ranges contribute zero.

For the charged top application \(p=q=h\geq1\), (8) has powers only from \(-2h-1\) to \(-2\). Hence

\[
\chi_{h,h}(j,r)=0\quad\text{unless }r\geq j+2.
\tag{11}
\]

The witness (10) uses only divided translation Ward inputs, with no circle input at this stage. In particular its zero mode is zero on every module grade, not only on the first \(h+1\) grades. That vanishing is a consequence of the displayed actual source, rather than a criterion used to infer it.

## Right Ward multiplication

For homogeneous \(c\) of weight \(w\), define the full magnetic higher circle

\[
\boxed{
\mathsf C_{h,q}(c,d)
=\operatorname{Res}_z
\frac{(1+z)^{w+h}}{z^{2h+q+2}}Y(c,z)d,
\qquad q\geq0.}
\tag{12}
\]

The case \(q=0\) is the ordinary level-\(h\) circle. Larger \(q\) are the generalized circles in the unsaturated full presentation.

The exact right multiplication formula is

\[
\boxed{
\mathsf D_r(c)*_h d
=\sum_{q=0}^{r-1}\kappa_{h,w}(r,q)\,
\mathsf C_{h,q}(c,d),}
\tag{13}
\]

where

\[
\boxed{
\begin{aligned}
\kappa_{h,w}(r,q)
={}&\sum_{s=0}^{h}(-1)^s\binom{h+s}{s}
\binom{2h+q+1}{h+q+1-s}\\
&\hspace{25mm}\cdot
\binom{s-w}{r-h-q-1+s}.
\end{aligned}}
\tag{14}
\]

All coefficients are integers, including when \(s-w<0\).

For a direct proof, sum the actual products in \(r\), expanding first in the formal variable \(t\). Taylor translation and the linear substitution \(x=z+t(1+z)\) give

\[
\begin{aligned}
\sum_{r\geq1}t^r\bigl(\mathsf D_r(c)*_h d\bigr)
={}&(1+t)^{-w}\operatorname{Res}_z
(1+z)^{w+h}Y(c,z)d\\
&\quad\cdot
\left[
(1+t)^{-h-1}S_h\left(\frac{z-t}{1+t}\right)-S_h(z)
\right].
\end{aligned}
\tag{15}
\]

Replacing \(S_h(z)\) by the full Laurent expansion of \((1+z)^{-h-1}\) at infinity makes the square bracket exactly zero. Their first difference begins with \(z^{-2h-2}\), so the bracket in (15) has only circle poles of order at least \(2h+2\). Its coefficient of \(t^r\) is a finite Laurent polynomial with largest pole order \(2h+r+1\), which can be used directly in the state residue at zero. Thus only \(0\leq q<r\) occurs. Expanding

\[
(1+t)^{-h-1}S_h\left(\frac{z-t}{1+t}\right)
=\sum_{s=0}^{h}(-1)^s\binom{h+s}{s}
\frac{(1+t)^s}{(z-t)^{h+s+1}}
\]

gives (14) coefficientwise. This proves (13) without an ideal-closure theorem or a divided scalar. Its first case is

\[
\mathsf D_1(c)*_h d
=(-1)^h(2h+1)\binom{2h}{h}\,
\mathsf C_{h,0}(c,d).
\tag{16}
\]

## Left circle transport

To make the final outer product explicit, retain the actual transport from [the higher associator source](charged-higher-associator-source.md). For homogeneous \(a,c\), with \(\operatorname{wt}a=p\), set

\[
\begin{aligned}
\mathsf L_{h,q}(a;c,d)
={}&\mathsf C_{h,q}(c,a*_h d)\\
&+\sum_{s=0}^{h}\sum_{j,k\geq0}
(-1)^s\binom{h+s}{s}\binom{p+h}{j}
\binom{-h-s-1}{k}\\
&\quad\cdot
\sum_{e=0}^{h+k+1}\binom{h+k+1}{e}
\mathsf C_{h,h+s+q+k+1-e}(a_{j+k}c,d).
\end{aligned}
\tag{17}
\]

The bounds \(j\leq p+h\) and \(j+k\leq p+\operatorname{wt}c-1\) make the sum finite. Each circle index is at least \(s+q\), hence nonnegative. The identity is

\[
\boxed{a*_h\mathsf C_{h,q}(c,d)=\mathsf L_{h,q}(a;c,d).}
\tag{18}
\]

For its mode mechanism, commute the outer mode through the circle field and expand \(\binom{\ell-h-s-1}{j+k}\) by Vandermonde. The extra numerator relative to the actual weight of \(a_{j+k}c\) is \((1+z)^{h+k+1}\); expanding that numerator gives precisely the last sum in (17). This retains each nonprimary product \(a_{j+k}c\), with its actual weight, and spends no denominator.

## Complete wrapped source

Return to the charged setting \(h=nm\), with original dual tops \(u_i\in P^+_h\), \(v^j\in P^-_h\). Define

\[
c_{ij,\ell}=(v^j)_\ell u_i,
\qquad
w_\ell=2h-\ell-1,
\qquad
-2h\leq\ell\leq2h-1.
\tag{19}
\]

These are actual neutral states, not their primary parts. The wrapped commutator term from the quartic associator source is

\[
\mathfrak V_h
=\sum_{i,j}v^i*_h
\bigl(\mathfrak Q_h(u_i,v^j)*_h u_j\bigr).
\tag{20}
\]

Combining (10), (13), and (18) proves its complete integer circle recipe:

\[
\boxed{
\begin{aligned}
\mathfrak V_h
={}&\sum_{i,j}
\sum_{\ell=-2h}^{2h-1}
\sum_{r=1}^{2h+\ell+1}
\sum_{q=0}^{r-1}
\chi_{h,h}(\ell,r)\,
\kappa_{h,w_\ell}(r,q)\\
&\hspace{28mm}\cdot
\mathsf L_{h,q}(v^i;c_{ij,\ell},u_j).
\end{aligned}}
\tag{21}
\]

Every \(\mathsf L\) in this formula is the explicit circle sum (17). Thus (9), (14), (17), and (21) give a finite coefficient recipe using only integer binomial coefficients and actual mode labels. No generic membership or unrecorded relation reduction remains in this commutator contribution.

Its circle input pairs are exactly

\[
\boxed{
\bigl(c_{ij,\ell},\,v^i*_h u_j\bigr)
\quad\text{and}\quad
\bigl((v^i)_t c_{ij,\ell},\,u_j\bigr),
\qquad t\geq0.}
\tag{22}
\]

The first pair has charges \((0,0)\), and the second has charges \((-1,+1)\). Every resulting circle state is neutral. The charge gap further makes the second kind zero for \(t>w_\ell-1\), although the general finite bound in (17) already suffices.

All state weights occurring in the wrapped construction are at most \(10h\). For example \(w_\ell+r\leq4h\) in (10), the right Ward product has weights at most \(7h\), and the final outer product has weights at most \(10h\). The same bounds hold termwise in (21): \(q+1\leq r\) and the actual weight of the first circle input in (17) supply the bound. These estimates retain the high-weight states rather than discarding them.

## Integral scope and source type

Supply a neutral vertex lattice \(L_0\subset U\) and charged lattices \(L_\pm\), with the actual products \(Y(L_0,z)L_0\subseteq L_0((z))\), both \(Y(L_0,z)L_\pm\) and \(Y(L_\pm,z)L_0\) in \(L_\pm((z))\), and both opposite-charge products \(Y(L_\pm,z)L_\mp\subseteq L_0((z))\), through the finite weights just specified. Choose \(u_i\) in the positive top lattice and let \(c=\pi^\delta\) satisfy \(cv^i\in L_-\).

The state \(c_{ij,\ell}\) contains one original dual insertion. In the first pair of (22), the second dual lies in \(v^i*_h u_j\). In the second pair, it lies in the mode \((v^i)_t c_{ij,\ell}\). Therefore the displayed formula proves the literal integral source statement

\[
\boxed{
c^2\mathfrak V_h
\in\operatorname{span}_R
\left\{
\mathsf C_{h,q}(a,b):
q\geq0,\quad
(a,b)\in(L_0\times L_0)\cup(L_-\times L_+)
\right\}
\subseteq L_0.}
\tag{23}
\]

The source coefficients and labels are explicitly given by (21) and (22), with the two dual clearings distributed to the indicated input states. Formula (23) requires no same-charge state product or charge-two lattice. A bound only for the old traced matrices does not supply the stated state maps.

The ordinary circle, generalized higher circles, and divided translation sources have been distinguished throughout: (10) is a divided Ward witness; (13) converts its right products to ordinary and generalized circles; (17) transports those circles through the final left product. No saturation, division by a growing index, or integral ideal theorem is used.

This completes the commutator part of the primitive quartic source at the original \(2\delta\) conductor. The associator contribution remains the separately specified source in the companion note. Neither source is automatically a physical permutation tensor-circle source. The [magnetic-to-physical boundary](permutation-tensor-normal-form.md#magnetic-relation-and-selected-higher-level) still requires an actual comparison retaining every lower seed grade and the original coevaluation. No secondary term, positive-level partner, or stress-square contribution in the complete charged defect is removed by (21).
