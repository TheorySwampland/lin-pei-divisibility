# Evaluation of the binary marked return

Fifteenth-batch construction, 2026-10-28. This note computes the original right elliptic evaluator on the bounded opposite-mark columns through normal degree six. It keeps the actual physical insertion, invariant-translation current, scalar Ward phase, and normal frame coefficients. A signed combination is evaluated only after its original two-input source assembly is specified; no transport path is inferred by multiplying formulas belonging to different comparisons.

The [entry](../ENTRY.md) was reread in full. Accepted inputs are [the higher physical cap](binary-higher-physical-cap.md), [the higher normal overlap](binary-higher-normal-overlap.md), and [the opposite-frame comparison](binary-opposite-frame-comparison.md). This is a new scalar evaluation, not a rerun of their geometry or state construction. New derivations await independent review.

## Original bounded insertion

Retain the original seed, invariant form with \(B(\omega,\omega)=12n\), bounded physical module \(L_e\), and right elliptic component

\[
E_b:\ y^2+bxy+y=x^3,\qquad
q=-x/y,\qquad\eta=\frac{dx}{2y+bx+1},\qquad
\Delta=b^3-27.
\tag{1}
\]

Write \(f=f_b\) for its actual vacuum Hodge value and \(\sigma_b\) for the actual one-point map. Primes below mean ordinary differentiation with respect to \(b\); the marked-position translation is denoted by \(T=L_{-1}\). These two derivatives are not identified.

The original physical insertion is

\[
q_b=\frac{\mathcal C_4(b)}2
=a_A A+a_B B_3+a_\omega\omega+a_0\mathbf1,
\qquad A=L_{-2}^2\mathbf1,\quad B_3=T\omega,
\tag{2}
\]

where its accepted actual coefficients are

\[
\begin{aligned}
a_A&=81/4,& a_B&=-135b/4,\\
a_\omega&=b^2\left(\frac{117-216n}{4}-\frac9{2\Delta}\right),&
a_0&=-243nb+(36n^2-3n)b^4+\frac{6nb^4}{\Delta}.
\end{aligned}
\tag{3}
\]

It lies in the original \(L_e\subset S^\#\), with \(4q_b\in S\); primality of \(q_b\) is not assumed. All evaluations below are on this state, not on a replacement lattice or an unmarked node-weight coefficient.

## Exact family scalar

The full original Ward connection is

\[
\nabla_b=\partial_b+N(b)+h(b),\qquad
h(b)=\frac{12nb^2}{\Delta},\qquad
\nabla_b\mathbf1=-\frac9\Delta\omega+h\mathbf1.
\tag{4}
\]

The actual source definition
\(q_b=\Delta^2\nabla_b^2\mathbf1/4+b^2\nabla_b\mathbf1/2\)
therefore gives

\[
\boxed{
Q(b):=\sigma_b(q_b)
=\frac{\Delta^2}{4}f''+\frac{b^2}{2}f',
\qquad
\sigma_b(\nabla_bq_b)=Q'.
}
\tag{5}
\]

In particular,

\[
Q'=\frac{\Delta^2}{4}f'''
+\frac{b^2(3\Delta+1)}2f''+bf'.
\tag{6}
\]

The scalar Ward phase in (4) is already included in these identities. It is not legitimate to replace \(\nabla_bq_b\) by the coefficient derivative \(\partial_bq_b\).

The same full vacuum Ward equation gives the exact stress value

\[
\boxed{
W:=\sigma_b(\omega)
=-\frac\Delta9f'+\frac{4n}{3}b^2f,
\qquad
\sigma_b(T\omega)=2bW+24nf.
}
\tag{7}
\]

The final scalar term is the original marked-coordinate contact. It remains in every subsequent substitution.

## Complete translation evaluation

Let \(w=-1/y\), so \(w(1-bq-w)=q^3\). The actual invariant translation field has

\[
Dq=1-bq-2w
=1-bq-2q^3-2bq^4-2b^2q^5-2(b^3+1)q^6+\cdots.
\tag{8}
\]

Its integral global-current action, including the regular projective central lift, gives on every input of weight at most four

\[
\sigma_b(Tv)=\sigma_b(\mathcal Av),\qquad
\mathcal A=bL_0+2L_2+2bL_3+2b^2L_4.
\tag{9}
\]

The regular central lift has no marked residue; the central terms arising when the modes act on the input remain. In particular, the finite original mode actions needed on (2) are

\[
\begin{array}{c|ccc}
&A&B_3&\omega\\ \hline
L_0&4A&3B_3&2\omega\\
L_1&3B_3&4\omega&0\\
L_2&(8+24n)\omega&0&12n\mathbf1\\
L_3&0&48n\mathbf1&0\\
L_4&72n\mathbf1&0&0.
\end{array}
\tag{10}
\]

The vacuum is killed by these nonnegative modes. The \(12n,48n,72n\) entries are the original central contacts, without a changed pairing normalization.

Put \(x=b^3\), so \(\Delta=x-27\), and define

\[
\begin{aligned}
t_1&=27-\Delta\bigl((12n+1)x+108n+35\bigr),\\
t_0&=12nb^2\left(2x+215-\frac{36}{\Delta}\right).
\end{aligned}
\tag{11}
\]

Substituting (2)–(3), (7), and (10) into the full current relation (9) gives the single exact scalar expression

\[
\boxed{
\mathcal T(b):=\sigma_b(Tq_b)
=b\Delta^2 f''+t_1 f'+t_0 f.
}
\tag{12}
\]

In particular, this translation value is integral on the original primal vacuum form. Its coefficients involve only the discriminant unit and ordinary integer scalars. That cancellation used all terms of the physical \(q_b\); it is not a claim that \(Tq_b\) is primal.

## Complete sixth marked column

The second translation must retain the next coefficient of the same global field. Commuting (9) through \(T\) gives the exact finite identity

\[
\boxed{
\sigma_b(T^{[2]}v)
=\frac12\sigma_b\left(
\mathcal A^2+b\mathcal A+6L_1+8bL_2+10b^2L_3
+12(b^3+1)L_4\right)v
}
\tag{13}
\]

for inputs of weight at most four. The final term uses the \(q^6\) coefficient in (8); omitting it would lose a vacuum contact. This is the original state Hasse translation, not an assertion of an ordinary divided connection on every coefficient module.

The accepted Ward lift on those inputs is

\[
N(b)=\frac1\Delta\left(
-9L_{-2}+15bT-5b^2L_0+9L_1+3bL_2+3b^2L_3
+(3b^3+9)L_4\right).
\tag{14}
\]

To keep the coefficient derivative visible, write
\(S_j=\sigma_b(L_jq_b)\) and \(C=\sigma_b(\partial_bq_b)\), where the latter differentiates the coefficients in (3) only. Horizontality with the full phase (4) gives

\[
\begin{aligned}
\sigma_b(L_{-2}q_b)
={}&-\frac\Delta9Q'+\frac\Delta9C+\frac{4n}{3}b^2Q
+\frac{5b}{3}\mathcal T-\frac{5b^2}{9}S_0\\
&+S_1+\frac b3S_2+\frac{b^2}{3}S_3
+\left(\frac{b^3}{3}+1\right)S_4.
\end{aligned}
\tag{15}
\]

Thus neither the coefficient derivative nor the scalar Ward endpoint has been dropped. Combining (13) and (15), and using only (3), (7), and (10), yields the following exact operator on the actual vacuum form. Define

\[
\begin{aligned}
v_1={}&-\frac b{36}\left(
(1944n+297)x^2+(1289-22704n)x-804816n-253692
\right),\\
v_0={}&\frac{3n}{\Delta}\left(
(48n+47)x^3+(3824-432n)x^2
-(19440n+130290)x-104976n-207765
\right).
\end{aligned}
\tag{16}
\]

Then

\[
\boxed{
\begin{aligned}
\mathcal V(b)&:=\sigma_b\bigl((L_{-2}+T^{[2]})q_b\bigr)\\
&=-\frac{\Delta^3}{36}f'''
+\frac{b^2\Delta\bigl((6n+62)\Delta-1\bigr)}{18}f''
+v_1f'+v_0f.
\end{aligned}}
\tag{17}
\]

Equations (12) and (17) are exact in the original right coordinate over the generic field, before dyadic reduction. They were derived from finite original mode actions; no primary projection, Gram replacement, or valuation-only argument occurs.

The separate parameter column is still (6). At the state level it retains all three bounded family terms:

\[
\boxed{
\nabla_bq_b
=3\Delta^2\widehat H_3
+b^2(3\Delta+1)H_2+bH_1,
\quad H_1=\nabla_b\mathbf1,\quad H_2=\nabla_b^2\mathbf1/2.
}
\tag{18}
\]

In particular \(\sigma_b(\widehat H_3)=f'''/12\). Replacing (18) by its single modulo-two half-Hasse term before scalar evaluation would omit the other actual endpoints.

## A single evaluator for the assembled row

For any specified original source row

\[
\mathscr R=d_q q_b+d_T Tq_b
+d_V(L_{-2}+T^{[2]})q_b+d_\nabla\nabla_bq_b,
\tag{19}
\]

retain its actual coefficient functions \(d_q,d_T,d_V,d_\nabla\), with their normal powers and character labels. There is one exact differential expression for its scalar value:

\[
\boxed{\sigma_b(\mathscr R)=p_3f'''+p_2f''+p_1f'+p_0f,}
\tag{20}
\]

where

\[
\begin{aligned}
p_3={}&\frac{\Delta^2}{4}
\left(d_\nabla-\frac\Delta9d_V\right),\\
p_2={}&\frac{\Delta^2}{4}d_q+b\Delta^2d_T
+\frac{b^2\Delta((6n+62)\Delta-1)}{18}d_V
+\frac{b^2(3\Delta+1)}2d_\nabla,\\
p_1={}&\frac{b^2}{2}d_q+t_1d_T+v_1d_V+bd_\nabla,\\
p_0={}&t_0d_T+v_0d_V.
\end{aligned}
\tag{21}
\]

All coefficients in (21) act to the left of the displayed derivatives. If the original source contains \(\nabla_b(gq_b)\), its actual product rule first gives \(g\nabla_bq_b+g'q_b\); the \(g'\) contribution must enter \(d_q\). Equation (20) does not silently commute a coefficient through the Ward connection.

This is one operator for the complete specified column, rather than a list of separate divisibility observations. It can be applied directly to the actual \(\mu_1\) endpoint once the signed two-input cone assembly supplies the four coefficients in (19).

## The supplied ordered-path endpoint

The source-assembly branch has now fixed one ordered single-generator path: left lifted mark first, Ward parameter second, actual right elliptic translation third, and the scalar factor \(K_4\) last. This ordered path is not asserted to be a group representation. Its complete outgoing elliptic translation operators are \(D=\mathsf J_{\eta^{-1}}\) and \(H=(D^2+bD)/2\). The supplied full state cross term is \(+3rs^2D(Tq_b)\), and the frame cross term is \(-12rbs^2(T-D)q_b\).

After applying the actual right elliptic evaluator to these complete outgoing-current rows, \(\sigma_b(Dq_b)=\sigma_b(Hq_b)=\sigma_b(D(Tq_b))=0\). Their full-family opposite and auxiliary endpoints remain separate source obligations. The right scalar endpoint of this named path is therefore

\[
Q+\theta r^2s\bigl(\mathcal T+4bQ\bigr)
+rs^2\left(
-\sigma_b((L_{-2}+3T^{[2]})q_b)-\Delta Q'
-12b\mathcal T+(2+4n)b^2Q\right).
\tag{21a}
\]

The coefficient three on \(T^{[2]}\) is the supplied lifted marked action. It is not replaced by the coefficient in the isolated residual frame formula.

The exact evaluation of (21a) is a single differential expression. Define

\[
\begin{aligned}
r_{11}&=-(12n+1)x^2+(216n-6)x+2916n+972,\\
r_{10}&=12nb^2\left(2x+215-\frac{36}{\Delta}\right),\\
r_{21}&=\frac b{36}\left(
(10152n+1251)x^2+(4475-154824n)x-3219264n-1048788
\right),\\
r_{20}&=-\frac{3n}{\Delta}\left(
(144n+221)x^3+(17372-1296n)x^2
-(58320n+613896)x-314928n-513945
\right).
\end{aligned}
\tag{21b}
\]

Put

\[
\begin{aligned}
\mathscr P_1&=2b\Delta^2\partial_b^2+r_{11}\partial_b+r_{10},\\
\mathscr P_2&=-\frac{2\Delta^3}{9}\partial_b^3
+\frac{b^2\Delta((6n-193)\Delta-4)}9\partial_b^2
+r_{21}\partial_b+r_{20},\\
\mathscr P_Q&=\frac{\Delta^2}{4}\partial_b^2+\frac{b^2}{2}\partial_b.
\end{aligned}
\tag{21c}
\]

Then the normalized ordered-path bracket, with every stated translation and Ward scalar contact included, is exactly

\[
\boxed{
\left(\mathscr P_Q+\theta r^2s\mathscr P_1+rs^2\mathscr P_2\right)f_b.
}
\tag{21d}
\]

In particular, the original right correction relative to the untransported \(s^4q_b\), with its boundary scalar factor retained, is

\[
\boxed{
s^4\left(
(K_{4,0}-1)\mathscr P_Q
+K_{4,0}\theta r^2s\mathscr P_1
+K_{4,0}rs^2\mathscr P_2
\right)f_b.
}
\tag{21e}
\]

The displayed scalar operator is the exact algebraic evaluation of the supplied finite state representative. Its identification with the geometric transport has the accepted modulo-eight, normal-two, point-five, base-four precision. The associated even primal error remains an integral endpoint; it is not promoted to an exact zero. Neither (21d) nor (21e) includes the separately retained nonconstant left mark, left vacuum variation, or \(W_1,N_3\) source corrections.

## Known scalar frame factor and placement

The supplied scalar frame factor on source \(a=0,r=1\) is

\[
\frac{K_4}{K_{4,0}}
\equiv1+4\theta b\,s+(2+4n)b^2s^2\pmod8,
\qquad \theta^2=-3,
\tag{22}
\]

at the accepted precision modulo eight, normal order two, and base degree four. The boundary factor \(K_{4,0}\) remains the original one; its congruence to one modulo eight is not substituted for an exact equality.

For a source path already specified as \(s^4(q_b+sR_5+s^2R_6)\), multiplication by this particular factor changes its retained bracket to

\[
q_b+s(R_5+4\theta bq_b)
+s^2\left(R_6+4\theta bR_5+(2+4n)b^2q_b\right).
\tag{23}
\]

Thus the normal-five cross term is part of the actual normal-six row. Equation (23) is only applied when that scalar factor is attached to that path by the source assembly; the marked-left adjunction and the already-contracted transport are not equated without their correction.

The independently specified highest-normal endpoint has the exact factor

\[
K_6=-3^{2n+1},\qquad
\sigma_b(K_6\widehat H_3)=K_6\frac{f'''}{12}.
\tag{24}
\]

Its known primal difference is retained as well:

\[
\sigma_b\bigl((K_6-1)\widehat H_3\bigr)
=\kappa_6\frac{f'''}3,
\qquad \kappa_6=\frac{-3^{2n+1}-1}{4}.
\tag{25}
\]

This is the regular target image of the actual \(4\widehat H_3\) correction. It is not set to zero, or merged with a degree-zero unmarked sixth coefficient. Contracting the moved left vacuum is a separate parent-source operation.

## Current source boundary

The complete right scalar operator is (21d), and its marked-return correction is (21e), for the one supplied ordered path. The coefficient labels in (20)–(21) remain available for additional source rows without silently changing that path. No composition or quaternion representation law beyond the supplied assembly is asserted.

The nonconstant left mark, left-vacuum variation, \(W_1,N_3\), full-family opposite/auxiliary current endpoints, and the regular target-degree-one half-Hasse endpoint remain separately placed source obligations. They have not been counted twice or absorbed into the right scalar formula. The full physical form, coefficient conductor, original \([S\to L_e]\) maps, and higher Tor are unchanged. The accepted even primal positive-germ error is not promoted to an exact zero, and the finite modulo-eight frame data are not extended beyond their recorded range. No marked-return vanishing or scalar sewing evaluator is inferred from this named ordered-path evaluation.
