# Charged complete transfer state

Author derivation, 2026-10-27, batch 44. The [entry](../ENTRY.md) and current next step were read in full. The complete [common seed transfer](charged-seed-transfer.md) has a finite actual tensor-state compilation before either original coefficient extraction. Its source contains only neutral tensor states, their original coevaluations, actual divided Möbius operations, and ordinary vertex products. The same compilation acts on every seed deck bottom, not only on the selected \(V_n\).

Both placements of \(\tau_{\rm rel}\), and both placements of the full \(E_0/m\), remain in one source family. The positive-level branch is a finite family of actual singular OPE states; it retains paths that never pass below the selected seed grade. The complete source has an explicitly computed ordinary vacuum component. This component must be retained, but it is not an arithmetic unit assertion and is not an obstruction to a coordinate-normalized Fourier-circle source.

There is also a literal circle identity for the compiled principal part. Its full circle tail cannot simply be substituted into the original \(y\)-expansion: the second original placement at \(y^0\) receives infinitely many circle indices. Consequently the compilation does not yet supply the required complete magnetic-to-Fourier-circle relation.

## Finite exterior state

For homogeneous states \(c\in U_A\), \(d\in U_B\), define the actual state polynomial

\[
\boxed{
\mathfrak P(c,d;v)
=\operatorname{Res}_w
\frac{(1+w)^A}{w(1-vw)}Y(c,w)d
=\sum_{q=0}^{A+B}v^q
\sum_{j=0}^{A}\binom Aj c_{q+j-1}d.
}
\tag{1}
\]

Terms with zero state output are harmless. The bound \(q\le A+B\) follows from the nonnegative state grading. The constant term is the ordinary Zhu product \(c*d\); every other term contains an actual singular product \(c_\ell d\), \(\ell\ge0\). Every output has weight at most \(A+B\).

Set

\[
v=\frac y{1-y},\qquad
\mathfrak Z(c,d;y)=\mathfrak P\left(c,d;\frac y{1-y}\right).
\tag{2}
\]

This is a rational finite-state family, regular at \(y=0\), with denominator a power of \(1-y\). Its coefficients are finite actual states and have integer coefficients in the displayed products. No pairing or primary projection is used in (1).

Let \(W\) be the lowest space of any ordinary \(U\)-module. The actual two-field identity is

\[
\boxed{
y^B P_WY(c,1)Y(d,y)P_W
=o_W(\mathfrak Z(c,d;y)).
}
\tag{3}
\]

The left side is interpreted by its rational matrix coefficient and its expansion at \(y=0\). To prove (3), its coefficient of \(y^i\) is

\[
c_{A+i-1}d_{B-i-1}|_W,\qquad i\ge0.
\tag{4}
\]

For \(i=0\), this is \(o_W(c*d)\). For \(i>0\), the reversed ordering kills the bottom, so the actual commutator gives

\[
c_{A+i-1}d_{B-i-1}|_W
=o_W\left(\sum_{\ell\ge0}\binom{A+i-1}{\ell}c_\ell d\right).
\tag{5}
\]

The coefficient of \(y^i\) in (1)–(2) is exactly the state in (5): for \(i>0\), use
\([y^i](y/(1-y))^q=\binom{i-1}{q-1}\), followed by the binomial theorem. This proves (3) without discarding an intermediate positive level. In particular, (5) is the retained branch that raises from the bottom and returns; it is not a lower-grade circle return.

## One actual tensor family

Retain the original notation

\[
U=(V^{\otimes m})^{C_m},\qquad
h=nm,\qquad N=2h,\qquad
r_0:U\longrightarrow U.
\tag{6}
\]

For each \(a\), choose the actual invariant-form dual bases \(b_\lambda,b^\lambda\) of \(U_a\), with their original normalization. Write every actual weight component of the two Möbius-transformed labels as

\[
\begin{aligned}
c^{\epsilon}_{\lambda,A}(y)
&=\operatorname{pr}_{U_A}
e^{L_1/(1-y)}r_0^\epsilon b^\lambda,\\
d_{\lambda,B}(y)
&=\operatorname{pr}_{U_B}
e^{-L_1/(1-y)}b_\lambda,
\qquad \epsilon=0,1.
\end{aligned}
\tag{7}
\]

Here \(0\le A,B\le a\). The exponentials denote the full divided coordinate actions; all sums are finite on the displayed labels. Define the literal neutral tensor-state family

\[
\boxed{
\begin{aligned}
\mathcal B_m^\epsilon(z,y)
=\sum_{a\ge0}(-z)^a(1-y)^{2a-N}
\sum_{\lambda,A,B}y^{a-B}
\mathfrak Z\left(c^\epsilon_{\lambda,A}(y),
d_{\lambda,B}(y);y\right).
\end{aligned}}
\tag{8}
\]

Every coefficient of \(z^ay^i\) is a finite actual state in \(U\), of weight at most \(2a\). The factor \(y^{a-B}\) has nonnegative exponent, so (8) belongs to \(U[[z,y]]\) coefficientwise. It keeps the original neutral coevaluation rather than replacing it by an orthonormal tensor.

The common transfer first groups all outer and all inner root fields into their original neutral fields. Before the root substitution, its grade-\(a\) expression is

\[
(-1)^ay^a(1-y)^{2a-N}
\sum_\lambda
Y_m\left(e^{L_1/(1-y)}r_0^\epsilon b^\lambda,1\right)
Y_m\left(e^{-L_1/(1-y)}b_\lambda,y\right).
\tag{9}
\]

This is the established expression with the original permutation coordinate and original root pairing. Applying (3) componentwise to (9) gives exactly (8).

For precision, every seed grade \(V_s\) with \(0\le s<m\) is an ordinary \(U\)-bottom: invariant fields change seed weight by a multiple of \(m\). On each of these bottoms, (8) acts as the complete common rational transfer, after its actual cyclic selector and with \(y=x^m\). Thus, with

\[
\mathcal B^\epsilon_{a,i}=[z^ay^i]\mathcal B_m^\epsilon,
\tag{10}
\]

the original selected kernels satisfy

\[
\boxed{
o_m(\mathcal B^0_{a,i})|_{V_n}=\mathcal C_{a,i},\qquad
o_m(\mathcal B^1_{a,i})|_{V_n}=\mathcal R_{a,i}.
}
\tag{11}
\]

The same compilation simultaneously identifies the continuation on all \(V_s\), \(s<m\). The scalar \(N=2nm\) in that continuation is kept fixed. It is not replaced by twice the different physical conformal weight of another deck bottom, and those other blocks are not called the original charged kernels.

No external \(P_n\) was inserted between root fields in this derivation. The positive intermediate levels in (4)–(5) correspond to seed grades \(s+mi\). They are summed by actual OPE products in (1), not omitted. On higher seed grades that are not \(U\)-bottoms, the reversed terms in (5) need not vanish; no equality with the uncorrected transfer on those grades is asserted.

## Both original placements

The relative scalar now has the explicit tensor-state lift

\[
\boxed{
\mathfrak t_m
=\mathcal B^1_{h,h}-\mathcal B^1_{N,0},
\qquad
\tau_{\rm rel}=\operatorname{Tr}_{V_n}o_m(\mathfrak t_m).
}
\tag{12}
\]

For the complete defect, use the ordinary product \(*\) in \(U\), taken componentwise for an inhomogeneous first label, and define

\[
\boxed{
\begin{aligned}
\mathfrak e_m
={}&\sum_{\substack{a+b=N\\i+j=N}}
\mathcal B^0_{a,i}*\mathcal B^1_{b,j}\\
&-\sum_{a+b=2N}
\mathcal B^0_{a,0}*\mathcal B^1_{b,0}.
\end{aligned}}
\tag{13}
\]

All indices in (13) are nonnegative. This is a finite actual state in \(U\), of weight at most \(4N\), before passing to any quotient. Since the ordinary product acts as composition on every \(U\)-bottom,

\[
\boxed{
E_0/m=\operatorname{Tr}_{V_n}o_m(\mathfrak e_m).
}
\tag{14}
\]

The product order in (13) is the original \(\mathcal C\mathcal R\) order. Its action on \(V_n\) retains the actual \(P_n\) junction between the two complete kernels. It is not obtained by joining two unprojected rational powers. The first line retains every positive charged-level partner, and the second retains every original zero-level summand. Thus (13) is the full defect lift, rather than a lift only of \(\tau_{\rm rel}^2\) or of a vacuum part.

Equations (8), (12), and (13) contain no charged state labels. They are a specified actual tensor-state compilation of the complete neutral transfer on every deck bottom. The separate [canonical magnetic-source reconstruction](charged-neutral-source-reconstruction.md), (13)–(17), constructs the actual magnetic state \(F_h-X_h\), and its (27) records the reflection/correction matrix. Agreement of bottom zero modes does not identify those actual states or give an identity on every seed grade. No such equality, or inclusion of the magnetic associator source in a physical circle module, is asserted here.

## Complete vacuum component

Let \(\varepsilon_U\) be the ordinary weight-zero component in \(U\), with \(\varepsilon_U(\mathbf1)=1\), and put

\[
\alpha_a=\operatorname{Tr}_{U_a}r_0,
\qquad
d_a=\dim U_a,
\qquad
\beta_N=\sum_{a+b=N}d_a\alpha_b
=\operatorname{Tr}_{(U\otimes U)_N}(1\otimes r_0).
\tag{15}
\]

There is an exact whole-family formula

\[
\boxed{
\varepsilon_U(\mathcal B_m^\epsilon(z,y))
=(1-y)^{-N}\sum_{a\ge0}(zy)^a
\operatorname{Tr}_{U_a}(r_0^\epsilon).
}
\tag{16}
\]

To verify it without a primary decomposition, apply (3) to the ordinary vacuum bottom of \(U\). Put \(q=1-y\). Translation and invariant-form covariance give

\[
\left\langle\mathbf1,
Y\left(e^{L_1/q}c,1\right)
Y\left(e^{-L_1/q}d,y\right)\mathbf1\right\rangle
=(-1)^a q^{-2a}B(c,d)
\tag{17}
\]

for \(c,d\in U_a\). One can see the cancellation directly by moving the translation \(e^{yL_{-1}}\) to the left and using
\((-q^{-2})^{L_0}e^{L_1/q}
=e^{-qL_1}(-q^{-2})^{L_0}\)
in the invariant-form identity. The two \(L_1\) exponentials then cancel against the chosen transformed labels. Contracting (17) with the actual reflected coevaluation in (9) proves (16).

Ordinary vacuum augmentation is multiplicative for the product \(*\): a product with a positive-weight second label has positive output weight, while \(a*\mathbf1\) has the same augmentation as \(a\). Equations (12), (13), and (16) therefore give

\[
\boxed{
\varepsilon_U(\mathfrak t_m)=\alpha_h,
\qquad
\varepsilon_U(\mathfrak e_m)=\beta_N.
}
\tag{18}
\]

The first placements supply these constants; the second placements have a strictly positive factor of \(y\) in (16).

The integer \(\beta_N\) is positive. For the unshifted seed series \(f(t)=\sum_s\dim V_s\,t^s\), the permutation trace is

\[
\sum_a\alpha_at^a=f(t)f(t^2)^{(m-1)/2},
\tag{19}
\]

so its coefficients are nonnegative. Also \(U_N\ne0\): the invariant sum of a nonzero seed Virasoro vacuum descendant of weight \(N\) supplies a vector. Thus the term \(d_N\alpha_0=d_N\) in (15) is positive. No assertion that \(\beta_N\) is a unit at two or three follows.

## Agreement with the original even vacuum term

Write

\[
\mathfrak t_m=\alpha_h\mathbf1+\mathfrak t_m^+,
\qquad
\mathfrak e_m=\beta_N\mathbf1+\mathfrak e_m^+,
\qquad D=\dim V_n.
\tag{20}
\]

The superscript indicates zero ordinary vacuum component. Let \(q\) and the already established even integer \(V\) retain the convention of [the selected single-grade return](charged-single-grade-return.md):

\[
\tau_{\rm rel}=q+V,
\qquad V=D(\alpha_h-1)\in2\mathbb Z.
\tag{21}
\]

Equations (12) and (18) give the exact conversion

\[
\boxed{\operatorname{Tr}_{V_n}o_m(\mathfrak t_m^+)=q-D.}
\tag{22}
\]

Thus the earlier rank-one correction \(-D\) has not vanished; in this lift it belongs to the selected action of a state with zero ordinary vacuum component.

Likewise the complete defect has both exact expressions

\[
\boxed{
\begin{aligned}
E_0/m
&=D\beta_N+\operatorname{Tr}_{V_n}o_m(\mathfrak e_m^+)\\
&=q^2+\Xi+2\Omega+V^2+2Vq.
\end{aligned}}
\tag{23}
\]

The scalar \(D\beta_N\) is exactly the first vacuum contribution in [the charge-averaged complete state return](charged-average-state-return.md#exact-charge-support-at-one-physical-grade). It is not the scalar \(V^2\). Removing \(V^2+2Vq\) modulo four at its established conductor therefore does not authorize removing \(D\beta_N\) from the first line of (23). Its compensation remains in the positive-state trace. The original \(\Xi\), \(2\Omega\), elementary-symmetric correction and stress-square contribution are still part of (23).

There is a useful, but narrower, source obstruction. Every ordinary or higher full circle in \(U\), and every endpoint representative constructed as a sum of those circles, has zero ordinary vacuum component. Thus the particular complete state \(\mathfrak e_m\) cannot be a sum of only such states; its explicit scalar \(\beta_N\mathbf1\) must remain.

This is an **ordinary tensor-vacuum** statement. It does not apply unchanged to the coordinate-normalized Fourier source. Nonfixed twisted circles can have nonzero ordinary vacuum component, and \(D_m^{-1}\) can mix a positive state with the vacuum; for example \(D_m^{-1}\omega=m^2\omega-n(m^2-1)\mathbf1\). The returned seed-vacuum functional is different. No obstruction to the full Fourier-circle family is inferred from (18).

## Literal circle split and the second endpoint

The polynomial (1) has an exact state-level origin. For an independent variable \(\xi\), put

\[
\mathcal C_0(c,d;\xi)
=\sum_{q\ge0}\xi^q
\operatorname{Res}_w\frac{(1+w)^A}{w^{q+2}}Y(c,w)d.
\tag{24}
\]

The Laurent series of the actual OPE splits literally as

\[
\boxed{
(1+\xi)^A Y(c,\xi)d
=\mathfrak P(c,d;\xi^{-1})
+\xi\mathcal C_0(c,d;\xi).
}
\tag{25}
\]

The first term is its finite nonpositive-power part; the second contains its positive powers. This is equality of actual state Laurent series, obtained directly from their coefficients. The last term is an actual full-circle witness. The [finite relative state identity](circle-relative-state-witness.md) further decomposes it into the \(2n\) endpoint states and the retained explicit higher-circle series, in its original \(\xi\)-expansion.

Only the **finite principal part** in (25) may immediately be substituted at

\[
\xi=\frac{1-y}{y},\qquad \xi^{-1}=\frac y{1-y},
\tag{26}
\]

to obtain (1)–(2). The full circle series in (24) was expanded at \(\xi=0\). Substitution (26) does not define a coefficient-finite state series at \(y=0\). Already

\[
\boxed{[y^0]\xi^{q+1}=(-1)^{q+1}\qquad(q\ge0),}
\tag{27}
\]

so its bare second endpoint receives a contribution from every circle index. The original second coefficient in (12) and the second line of (13) cannot be dropped during this change of expansion. The coordinate factors in (7)–(8) likewise must be kept before any attempted interchange of sums.

Equation (25) consequently supplies a literal circle split, but not a coefficient-finite \(U[[y]]\) circle witness for (8). The OPE tail and circle tail cancel to the finite principal part before (26); their separate substitutions require an additional completion and a proof that its returned class descends to the prescribed algebraic circle module. No such descent, or finite cancellation of the whole paired source after this substitution, is proved here.

## Retained orientation source

The never-below-input branch can also be matched to a regular kernel correction without losing its source. Let \(a',b'\) be actual tensor labels of weights \(A,B\), with opposite Fourier charges, and let the charge of \(a'\) be \(\alpha\in(0,1)\), with \(m\alpha\in\mathbb Z\). For an integral regular kernel \(H(w,t)\), the actual correction is

\[
\mathfrak S_H(t)
=\operatorname{Res}_w(1+w)^{A-1+\alpha}
H(w,t)Y(a',w)b'.
\tag{28}
\]

Only finitely many coefficients \(H(w,t)=\sum_{p=0}^{L}h_p(t)w^p+O(w^{L+1})\) can contribute, by the actual singular OPE truncation. Since \(w^p=((1+w)-1)^p\), there is a literal state equality

\[
\boxed{
\begin{aligned}
\mathfrak S_H(t)&=\sum_{i=0}^{L}\gamma_i(t)S_i,\\
\gamma_i(t)&=\sum_{p=i}^{L}(-1)^{p-i}\binom pi h_p(t),\\
S_i&=\operatorname{Res}_w(1+w)^{A-1+\alpha+i}Y(a',w)b'.
\end{aligned}}
\tag{29}
\]

All coefficients remain integral when \(m\) is a unit. Twisted Borcherds gives

\[
o_m(S_i)=[a'_{A-1+\alpha+i},b'_{B-1-\alpha-i}].
\tag{30}
\]

On an actual seed grade \(s\), put \(e_i=m\alpha+mi\). The two paths in (30) have intermediate projectors \(P_{s+e_i}\) and \(P_{s-e_i}\), respectively. The first raises and returns; the second is zero only when its actual lower seed grade is negative. Inside a longer root word, \(s\) is that word's actual intermediate grade, not a newly inserted external \(n\).

Thus a regular orientation correction is a finite integral combination of the same singular-return source type as (5), with its raising branch explicitly present. This identifies where it belongs in the common transfer. It does not show that its coefficients cancel after the two complete global extractions in (12) or (13).

## Original source conductor

On the specified canonical neutral order \(U_R=(S^{\otimes m})^{C_m}\), let \(\delta_a\) clear the original coevaluation of \(U_a\). Full coordinate stability makes the divided actions in (7) integral; all scalar expansions in (1), (2), and (8) have integral coefficients. Hence

\[
\pi^{\delta_a}\mathcal B^\epsilon_{a,i}\in U_R
\qquad\text{for every }i.
\tag{31}
\]

The complete state (13) is therefore cleared by the original scalar controlling both tensor coevaluations, namely any exponent at least

\[
\max_{a+b=N\ \mathrm{or}\ 2N}(\delta_a+\delta_b).
\tag{32}
\]

No extra inverse Gram matrix or coordinate factorial is introduced. A smaller conductor known only for selected matrices or their traces is not automatically a state conductor for (8) or (13). Conversely, any actual improvement in the whole state sum is retained before estimating (32); the formula does not insist on clearing terms separately.

The new concrete output is the complete neutral tensor-state family (8), with the two original placements (12)–(14), its exact vacuum accounting (18)–(23), and its literal exterior/circle source split (25). It gives a finite source on which canonical seed-order comparison and actual tensor-circle reduction can operate. A relation identifying the particular complete magnetic source, or canceling the retained exterior OPE tail at the original normalization, is still required. The universal Lin–Pei assertion remains unresolved.
