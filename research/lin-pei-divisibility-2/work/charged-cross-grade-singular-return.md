# Charged cross-grade singular return

Author derivation, 2026-10-27, batch 41. The [entry](../ENTRY.md) was reread in full. Actual cyclicity through a charged module and the mode commutator give a new relation between different neutral grades. For the reflected kernel, the extra return is a same-charge singular OPE trace. For the unreflected kernel, the regular return passes through the charge-two module.

These identities reduce the **complete** shifted contraction \(G_{\mathrm{sh}}\), including its noncentral terms, to singular-return products. The product of its two regular remainders is identically zero because their actual weight supports are incompatible. The charge-two top loop at the threshold is retained. The finite coefficient changes spend no denominator; any common conductor for the original kernels also clears the new selected return matrices. No equality with the complete first contraction, and no required modulo-two or modulo-four cancellation, is proved.

## Actual trace and charge convention

Use the [contraction bridge](charged-cover-contraction-bridge.md) and [positive-level reciprocity](charged-positive-level-reciprocity.md):

\[
h=nm,\qquad N=2h,\qquad
\mathcal A_m=\bigoplus_{c\in\mathbb Z/m}P^c,
\qquad P^0=U,
\qquad H=P^1_h.
\tag{1}
\]

Every nonzero magnetic sector has no weights below \(h\). In particular, this applies to \(P^2\) and \(P^{-2}\), since the odd prime \(m>3\). Let \(\sigma\) be the actual involution from [the reflection lift](charged-reflection-lift.md), with \(\sigma|_U=r_0\) and \(\sigma P^c=P^{-c}\).

Choose invariant-form dual top bases \(u_k\in H\), \(v^j\in P^{-1}_h\). All these states are primary. For

\[
p=N-a+i-1,\qquad q=a-i-1,
\qquad p+q=N-2,
\tag{2}
\]

the original matrix kernels have the exact trace expressions

\[
\boxed{
\begin{aligned}
(\mathcal C_{a,i})_{jk}
&=(-1)^h\operatorname{Tr}_{U_a}(v^j)_p(u_k)_q,\\
(\mathcal R_{a,i})_{jk}
&=(-1)^h\operatorname{Tr}_{U_a}
\bigl(r_0(v^j)_p(u_k)_q\bigr).
\end{aligned}}
\tag{3}
\]

The original top coevaluation and physical reflection are exactly those in (3). A trace on a nonexistent or negative-weight space is zero. Below, \(i\geq0\), while \(a\) may be any integer when a boundary identity is useful.

## Reflected neutral-grade reciprocity

Define selected same-charge return matrices

\[
\boxed{
(\mathcal S_{i,\ell})_{jk}
=(-1)^h\operatorname{Tr}_{P^1_{h+i}}
\left(\sigma\,o\bigl((\sigma u_k)_\ell v^j\bigr)\right),
\qquad 0\leq\ell\leq h-1.}
\tag{4}
\]

The state inside the zero mode has charge \(-2\). Its zero mode maps \(P^1_{h+i}\) to \(P^{-1}_{h+i}\), and \(\sigma\) returns it to the original space. Thus (4) is an ordinary finite-dimensional trace of an actual composition. It is not an ordinary untwisted trace of a charge-changing operator by itself.

Put

\[
a^*=N+2i-a.
\tag{5}
\]

**Cross-grade theorem.** The original reflected matrices satisfy

\[
\boxed{
\mathcal R_{a,i}-\mathcal R_{a^*,i}
=\sum_{\ell=0}^{h-1}
\binom{a-i-1}{\ell}\mathcal S_{i,\ell}.}
\tag{6}
\]

All generalized binomial coefficients at integer upper arguments are integers.

**Proof.** Cycle the rightmost map in (3) through its actual intermediate space \(P^1_{h+i}\), and use the genuine reflection lift:

\[
\operatorname{Tr}_{U_a}
\bigl(r_0(v^j)_p(u_k)_q\bigr)
=\operatorname{Tr}_{P^1_{h+i}}
\bigl(\sigma(\sigma u_k)_q(v^j)_p\bigr).
\tag{7}
\]

Commute the two negative-charge fields. The commutator is

\[
[(\sigma u_k)_q,(v^j)_p]
=\sum_{\ell=0}^{h-1}\binom q\ell
o\bigl((\sigma u_k)_\ell v^j\bigr).
\tag{8}
\]

The upper bound is the actual charge gap: a product of charge \(-2\) has weight \(N-\ell-1\geq h\). The other ordering cycles through \(U_{a^*}\):

\[
\begin{aligned}
\operatorname{Tr}_{P^1_{h+i}}
\bigl(\sigma(v^j)_p(\sigma u_k)_q\bigr)
&=\operatorname{Tr}_{U_{a^*}}
\bigl(r_0(u_k)_q(v^j)_p\bigr)\\
&=\operatorname{Tr}_{U_{a^*}}
\bigl(r_0(v^j)_q(u_k)_p\bigr).
\end{aligned}
\tag{9}
\]

For the last equality take the bilinear adjoint of the entire degree-zero base operator, then use trace cyclicity. The two primary signs cancel. The mode indices \(q,p\) in this order are precisely those of (2) for \((a^*,i)\). Multiplying by \((-1)^h\) proves (6). \(\square\)

This is distinct from the earlier reflection of the charged level \(i\mapsto2a-N-i\), which keeps \(a\) fixed. Equation (6) keeps \(i\) fixed and changes the neutral grade. For \(i=0\), it gives the original central reflected return as

\[
\mathcal R_{N,0}
=I_H+\sum_{\ell=0}^{h-1}\binom{N-1}{\ell}\mathcal S_{0,\ell}.
\tag{10}
\]

This is a direct mode form of the actual same-charge return in [reflected crossing](charged-reflected-crossing.md). Formula (6) additionally retains every positive charged level.

## Unreflected charge-two return

The unreflected trace cycles through the same first intermediate space, but the reversed ordering now enters \(P^2\), rather than returning to the neutral sector. Define

\[
\begin{aligned}
(\mathcal A_{i,\ell})_{jk}
&=(-1)^h\operatorname{Tr}_{P^1_{h+i}}
o\bigl((u_k)_\ell v^j\bigr),
\qquad 0\leq\ell\leq N-1,\\
(\mathcal T_{a,i})_{jk}
&=(-1)^h\operatorname{Tr}_{P^2_{a^*}}
\bigl((u_k)_q(v^j)_p\bigr).
\end{aligned}
\tag{11}
\]

The second composition is an endomorphism: its first step goes from charge two to charge one, and its second step returns to charge two. Actual cyclicity and the opposite-charge commutator give

\[
\boxed{
\mathcal C_{a,i}
=\mathcal T_{a,i}
+\sum_{\ell=0}^{N-1}\binom{a-i-1}{\ell}\mathcal A_{i,\ell}.}
\tag{12}
\]

Indeed, cycle \((u_k)_q\) in (3) to obtain the trace of \((u_k)_q(v^j)_p\) on \(P^1_{h+i}\). The commutator gives the last sum. Cycling the reverse ordering gives the trace on \(P^2_{a^*}\) displayed in (11). No associativity scalar or independent pairing normalization is inserted.

The charge-two gap supplies the exact support statement

\[
\boxed{\mathcal T_{a,i}=0\quad\text{if }a>h+2i.}
\tag{13}
\]

In particular, for level zero set

\[
\mathcal A_\ell=\mathcal A_{0,\ell},\qquad
\mathcal B_t=\mathcal S_{0,t},\qquad
\mathcal T_a=\mathcal T_{a,0},
\tag{14}
\]

and define the two integer-valued matrix polynomials

\[
\mathsf P(a)=\sum_{\ell=0}^{N-1}\binom{a-1}{\ell}\mathcal A_\ell,
\qquad
\mathsf Q(b)=\sum_{t=0}^{h-1}\binom{b-1}{t}\mathcal B_t.
\tag{15}
\]

Writing \(\mathcal C_a=\mathcal C_{a,0}\) and \(\mathcal R_b=\mathcal R_{b,0}\), equations (6) and (12) become

\[
\boxed{
\mathcal C_a=\mathsf P(a)+\mathcal T_a,
\qquad
\mathcal R_b=\mathsf Q(b)+\mathcal R_{N-b},
\qquad
\mathcal T_a=0\ (a>h).}
\tag{16}
\]

The threshold is not discarded. It is the literal charge-two top loop

\[
\boxed{
(\mathcal T_h)_{jk}
=(-1)^h\operatorname{Tr}_{P^2_h}
\bigl((u_k)_{h-1}(v^j)_{h-1}\bigr).}
\tag{17}
\]

Both modes in (17) preserve conformal weight while moving between the charge-one and charge-two tops. They are actual nonopposite charged products. No vacuum-only replacement is justified.

## Complete shifted-contraction reduction

The bridge identifies the full second contraction as

\[
\frac{G_{\mathrm{sh}}}{m}
=\sum_{a+b=2N}\operatorname{Tr}_H(\mathcal C_a\mathcal R_b).
\tag{18}
\]

Insert both exact decompositions from (16). The product of the two regular remainders is zero term by term:

\[
\boxed{
\mathcal T_a\mathcal R_{N-b}
=\mathcal T_a\mathcal R_{a-N}=0
\qquad(a+b=2N).}
\tag{19}
\]

If \(\mathcal T_a\ne0\), then \(a\leq h<N\), so the other factor has negative neutral grade. Conversely the second factor can be nonzero only when \(a\geq N\), where the first vanishes by (13).

Thus the complete original trace is

\[
\boxed{
\begin{aligned}
\frac{G_{\mathrm{sh}}}{m}
={}&\sum_{a+b=2N}
\operatorname{Tr}_H\bigl(\mathsf P(a)\mathsf Q(b)\bigr)\\
&+\sum_{a=0}^{h}
\operatorname{Tr}_H\bigl(\mathcal T_a\mathsf Q(2N-a)\bigr)\\
&+\sum_{c=0}^{N}
\operatorname{Tr}_H\bigl(\mathsf P(N+c)\mathcal R_c\bigr).
\end{aligned}}
\tag{20}
\]

Every term contains an explicit singular OPE matrix \(\mathcal A_\ell\) or \(\mathcal B_t\). The other factor can retain a lower neutral return or an actual charge-two loop. This includes every noncentral summand in (18), its vacuum factors, and the full stress-square contribution. Nothing in (19) annihilates the individual singular or charge-two returns.

The first line of (20) has an explicit finite integer coefficient formula. For \(0\leq\ell<N\), \(0\leq t<h\), set

\[
\boxed{
W_{\ell,t}
=\binom{2N-1}{\ell+t+1}
+(-1)^\ell\binom{2N-1}{t}
+(-1)^t\binom{2N-1}{\ell}.}
\tag{21}
\]

Then

\[
\boxed{
\sum_{a+b=2N}\operatorname{Tr}_H(\mathsf P(a)\mathsf Q(b))
=\sum_{\ell=0}^{N-1}\sum_{t=0}^{h-1}
W_{\ell,t}\operatorname{Tr}_H(\mathcal A_\ell\mathcal B_t).}
\tag{22}
\]

For the proof, the interior values \(1\leq a\leq2N-1\) give Vandermonde's convolution
\(\binom{2N-1}{\ell+t+1}\).
The two endpoints use \(\binom{-1}{r}=(-1)^r\), giving the remaining terms in (21). No division or symmetric matrix product is used.

The [exact coefficient certificate](charged-cross-grade-singular-return.py) checks 408 endpoint-aware Vandermonde sums and eight complete convolutions with free noncommuting two-by-two matrix inputs. All pass. The check concerns the new finite coefficient identity and its support ranges, not a scan of VOA families or a verification of previously accepted results.

## Selected conductor without perfectness

These new state traces need no separate perfect-form hypothesis. Suppose a supplied DVR and top lattice admit a common exponent \(\delta\) such that the original matrices \(\pi^\delta\mathcal C_{a,i}\) and \(\pi^\delta\mathcal R_{a,i}\) are integral for the finite indices used below. The [fixed-model top conductor theorem](charged-positive-level-reciprocity.md#one-top-conductor-for-every-grade) supplies such a \(\delta\) for all grades at once. A suitable selected three-sector operator package also suffices.

For fixed \(i\), evaluate (6) at

\[
a=i+1+q,\qquad q=0,\ldots,h-1.
\]

The matrix \(\binom q\ell\) is unitriangular. Therefore each \(\mathcal S_{i,\ell}\) is an **integer** combination of the original differences

\[
\mathcal R_{i+1+q,i}
-\mathcal R_{i+N-1-q,i}.
\tag{23}
\]

Thus the same conductor clears these selected same-charge traces, even if no integral lattice closure has been supplied for the individual states \((\sigma u_k)_\ell v^j\).

For the level-zero neutral matrices \(\mathcal A_\ell\), use (12) at \(a=h+1,\ldots,h+N\), where the charge-two return vanishes. These are the values of the polynomial \(\mathsf P(a)\) at \(a-1=h,\ldots,h+N-1\). Finite differences and the integer translation formula for the binomial basis recover every \(\mathcal A_\ell\) integrally. Finally, (16) recovers \(\mathcal T_a\) by subtraction. Hence

\[
\boxed{
\pi^\delta\mathcal A_\ell,\quad
\pi^\delta\mathcal B_t,\quad
\pi^\delta\mathcal T_a
\in\operatorname{End}_R(H_R).}
\tag{24}
\]

For the complete level-zero reduction, all required original kernels have neutral grade at most \(3h\), within the original shifted-contraction horizon \(4h\). Consequently every product on the right of (20)–(22) is integral after multiplying by \(\pi^{2\delta}\). The new formulas do not spend an additional charge-two Gram or coordinate conductor.

This is a statement about actual selected traces and their measured conductor. It does not infer integrality of each same-charge product. It remains valid when individual matrices are nonintegral and only their common denominator is known. If the common conductor depends on \(m\), no uniform auxiliary-prime estimate is supplied by (24).

## Remaining full comparison

The first contraction already has the complete singular/regular formula in [positive-level reciprocity](charged-positive-level-reciprocity.md#complete-first-contraction-identity). Equations (20)–(22) now give such a formula for the complete second contraction as well. The two regular-times-regular cancellations are actual support statements in different channels: the first uses the charged intermediate-level gap, and the second uses the charge-two gap together with negative neutral grade.

Their surviving terms are not yet identified. In particular, the first contraction retains its low charged-level returns, while (20) retains \(\mathcal T_a\), including the nonopposite top loop (17), and \(\mathcal R_c\) at lower neutral grades. A further mixed-channel identity must compare those actual returns, with the common conductor and the secondary term in \(E_0/m=\tau_{\mathrm{rel}}^2+\Xi+2\Omega\) retained. Integer coefficient changes, the two support cancellations, and trace cyclicity alone do not give that arithmetic comparison.

The strongest new input is the genuine neutral-grade relation (6) and the full shifted-return identity (20), with the conductor control (24). The universal Lin–Pei assertion remains unresolved.
