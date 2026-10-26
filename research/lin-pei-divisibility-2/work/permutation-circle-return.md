# Integral permutation circle return

Research date: 2026-10-27, batch 42. The [entry](../ENTRY.md) and current next step were read in full. A complete permutation Fourier-circle combination has an explicit return to the original full circle module with only unit denominators. A single algebraic kernel gives the return simultaneously for every generalized-circle index. This supplies a concrete relation-space route for the missing [mixed-field realization](mixed-field-coordinate-certificate.md#finite-realization-hypothesis).

The identity below is proved for actual seed states and their permutation tensor states. A circle of a magnetic extension is not automatically one of these twisted tensor circles. In particular, the presently available charged trace identity has not been converted into the required relation-space input.

## Actual coordinate map

Let \(A\) be the actual fully coordinate-stable order over a characteristic-zero DVR \(R\), with residue characteristic \(p\). Fix a positive integer \(m\in R^\times\), and, when Fourier labels are used, extend \(R\) by the \(m\)-th roots of unity. This is an unramified extension. Write

\[
F_m(x)=(1+x)^m-1,
\qquad f_m(z)=(1+z)^{1/m}-1.
\tag{1}
\]

Both series are actual mutually inverse coordinates over \(R\), with derivatives \(m\) and \(m^{-1}\). For example, every coefficient \(\binom{1/m}{j}\) is \(p\)-integral because \(1/m\in\mathbb Z_p\) and the binomial polynomial maps \(\mathbb Z_p\) to itself.

Use the permutation coordinate operator

\[
D_m=\Delta_m(1)
=\exp\left(\sum_{j\ge1}a_jL_j\right)m^{-L_0},
\qquad
\exp\left(-\sum_{j\ge1}a_jx^{j+1}\partial_x\right)x
=\frac{F_m(x)}m.
\tag{2}
\]

The exponential in (2) denotes the actual coordinate action. Its individual logarithmic coefficients need not be integral. The coordinate \(F_m(x)/m\), its inverse, and the scaling by \(m\) are integral, so the supplied full coordinate stability gives

\[
D_mA=A,
\qquad D_m^{-1}A=A.
\tag{3}
\]

For homogeneous \(u\in A_h\), decompose the finite actual state

\[
D_mu=\sum_{d=0}^{h}u'_d,
\qquad u'_d\in A_d,
\qquad v'=D_mv.
\tag{4}
\]

The coordinate covariance of \(\Delta_m\) gives

\[
D_mY(u,z)D_m^{-1}
=Y(\Delta_m(1+z)u,f_m(z)),
\qquad
\Delta_m(1+z)u
=\sum_{d=0}^{h}(1+z)^{d/m-h}u'_d.
\tag{5}
\]

The characteristic-zero permutation formula is [Dong–Xu–Yu, Proposition 3.1 and Theorem 3.7](https://arxiv.org/html/2003.12927#S3.SS1): their level-zero map sends the class of \(\sum_i u^{(i)}\) to \([mD_mu]\). The argument here uses (5) as an actual coordinate identity and proves the displayed circle returns directly; it does not assume an integral associative twisted-Zhu isomorphism at two.

## Uniform full-circle kernel

For an additional formal parameter \(t\), define

\[
\mathcal K_m(z,t)
=\frac{1}
 {m(1+z)^{(m-1)/m}f_m(z)(f_m(z)-t)}.
\tag{6}
\]

Expand first in \(t\):

\[
\mathcal K_m(z,t)
=\sum_{q\ge0}
\frac{t^q}
 {m(1+z)^{(m-1)/m}f_m(z)^{q+2}}.
\tag{7}
\]

Each coefficient belongs to \(R((z))\) and has a finite lower Laurent bound. For fixed actual states, the residue below is a finite sum at every parameter coefficient. Put

\[
\mathcal H_m(u,v;t)
=\operatorname{Res}_z
(1+z)^h\mathcal K_m(z,t)Y(u,z)v.
\tag{8}
\]

Let

\[
\mathsf C_q(a,b)
=\operatorname{Res}_x
\frac{(1+x)^{\operatorname{wt}a}}{x^{q+2}}Y(a,x)b,
\qquad q\ge0,
\tag{9}
\]

for homogeneous \(a\), extended linearly by weight. Applying (5) to (8) and substituting \(z=F_m(x)\) gives the exact actual identity

\[
\boxed{
D_m\mathcal H_m(u,v;t)
=\sum_{q\ge0}t^q\sum_{d=0}^{h}
\mathsf C_q(u'_d,v')
\in O^{\mathrm{pres}}_0(A)[[t]].
}
\tag{10}
\]

Indeed, the entire scalar cancellation is

\[
\mathcal K_m(F_m(x),t)F'_m(x)
=\frac1{x(x-t)}
=\sum_{q\ge0}\frac{t^q}{x^{q+2}},
\tag{11}
\]

and \((1+z)^h\Delta_m(1+z)u\) becomes \(\sum_d(1+x)^du'_d\). Thus every state output is retained with its correct weight. No primary projection, inverse state Gram matrix, or cancellation of target torsion occurs.

Formula (10) is one uniform witness for all circle indices. It is stronger than a separate assertion that each coefficient belongs to the generic relation space. If the labels themselves are coefficient-finite formal state families, the same proof applies coefficientwise after their actual weight decomposition. Multiplication by an integral scalar series preserves the witness.

## Complete Fourier circle at the constant parameter

The constant term of (6) is the finite fractional-power kernel

\[
\mathcal K_m(z,0)
=\frac1{z^2}
+\sum_{r=1}^{m-1}
\left(
\frac{(1+z)^{r/m}}{z^2}
-\frac rm\frac{(1+z)^{r/m-1}}z
\right).
\tag{12}
\]

To verify (12), substitute \(z=F_m(x)\) and multiply by \(m(1+x)^{m-1}\). The right side becomes \(x^{-2}\). After multiplication by \(F_m(x)^2\), this is a finite Laurent-polynomial identity obtained from the geometric sum for \(((1+x)^m-1)/x\). It is also the scalar cancellation in [Dong–Xu–Yu, Lemma 3.6](https://arxiv.org/html/2003.12927#S3.SS2).

The full tensor relation accounting for (12) is explicit. Put \(T_A=A^{\otimes m}\), let \(g\) cyclically permute its factors, and write

\[
\begin{aligned}
\mathsf S(u)&=\sum_{j=0}^{m-1}u^{(j)},\\
U_r(u)&=\sum_{j=0}^{m-1}\zeta_m^{-jr}u^{(j)},\\
V_{-r}(v)&=\sum_{j=0}^{m-1}\zeta_m^{jr}v^{(j)},\\
K_r(u,v)&=\operatorname{Res}_z
\frac{(1+z)^{h-1+r/m}}zY(u,z)v.
\end{aligned}
\tag{13}
\]

For \(1\le r<m\), let \(\mathfrak C_r(u,v)=U_r(u)\circ_gV_{-r}(v)\) be the actual twisted circle with kernel \((1+z)^{h-1+r/m}/z\). The rational exponents in this kernel have integral binomial coefficients over \(R\). Set

\[
X_i(u,v)=\sum_{j=0}^{m-1}u^{(j)}v^{(j+i)},
\qquad 1\le i<m.
\tag{14}
\]

Same-slot and different-slot contractions give the exact state equality

\[
\mathfrak C_r(u,v)
=\mathsf S(K_r(u,v))
+\sum_{i=1}^{m-1}\zeta_m^{ir}X_i(u,v).
\tag{15}
\]

The Fourier inverse is

\[
X_i(u,v)
=\frac1m\sum_{r=1}^{m-1}
(\zeta_m^{-ir}-1)
\bigl(\mathfrak C_r(u,v)-\mathsf S(K_r(u,v))\bigr).
\tag{16}
\]

Only the unit \(m\) is divided here. Summing (16) over \(i\), expanding the invariant ordinary circle, and using \(Y(Tu,z)=\partial_zY(u,z)\) yields

\[
\boxed{
\begin{aligned}
&\mathsf S(u)\circ\mathsf S(v)
+\sum_{r=1}^{m-1}
\bigl(h\mathfrak C_r(u,v)+\mathfrak C_r(Tu,v)\bigr)\\
&\hspace{2em}
=\mathsf S\bigl(\mathcal H_m(u,v;0)\bigr).
\end{aligned}
}
\tag{17}
\]

For clarity, integration by parts says

\[
hK_r(u,v)+K_r(Tu,v)
=\operatorname{Res}_zY(u,z)v
\left(
\frac{(1+z)^{h+r/m}}{z^2}
-\frac rm\frac{(1+z)^{h-1+r/m}}z
\right),
\tag{18}
\]

which gives exactly (12). Applying the single-slot return \(\mathsf S(w)\mapsto mD_mw\) to the right side of (17) gives

\[
\boxed{
mD_m\mathcal H_m(u,v;0)
=m\sum_{d=0}^{h}u'_d\circ v'
\in O^{\mathrm{pres}}_0(A).
}
\tag{19}
\]

This is the return of the complete Fourier-circle combination. Returning only its same-slot or invariant piece would omit the terms that produce the scalar cancellation. The higher-index family (10) supplies the corresponding uniform original-circle target without requiring a division by a growing circle index.

## Next actual target

The useful next calculation is now specific: express the complete neutral remainder of the charged field identity as a finite uniform combination of the permutation circle family (17), or its generating-kernel version (8), with actual integral tensor labels and unit scalar normalization. Then (10) returns the whole remainder to the original \(O^{\mathrm{pres}}_0(A)\). If the other side is the required coordinate family and finitely many mixed field outputs, this produces the input to the [finite-envelope compiler](finite-mixed-zhu-envelope.md#realization-into-a-rational-matrix).

This route uses full relation families with variable circle index. It does not ask a finite static relation list to eliminate every binomial digit, and it does not require the coordinate vacuum to equal a finite exact collision sum. Its action is the actual relation-space return (10), rather than ordinary zero modes on a returned weight block.

Two scope distinctions remain essential. First, a neutral expression built from magnetic charged fields is not, merely by charge balance or integrality of its opposite products, a twisted circle in \(A^{\otimes m}\). That representation is the next missing full-state identity. Second, this is a level-zero return for the coordinate certificate. The [charged higher-Zhu calculation](charged-higher-zhu-operator.md#actual-higher-zhu-quotient) retains the selected seed block \(V_n\) in \(A_n(V)\); applying the level-zero map directly to its class would erase that block and cannot compute its selected trace.

The construction proves the displayed unit-normalized circle return. It does not yet prove a unit mixed realization of the coordinate vacuum, finite coordinate spectrum, or the Lin–Pei assertion.
