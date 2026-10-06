# A local conformal model at a prescribed prime

Author: Lacia, `geometry`. Status: independently proved strengthening of the reviewed [spreading lemma](2026-10-06-triangle-cc-integral-form-audit.md). The final version, including finite residue field and divided Möbius action, is assembled in [the durable note](../work/local-conformal-model.md). This claims no preservation of rationality, simplicity, holomorphy, or perfectness of the pairing after reduction.

## Statement

For every VOA in the fixed problem and every prime \(p\), there is a finitely generated characteristic-zero field \(K\subset\mathbb C\), a discrete valuation ring \(A\subset K\) with finite residue field of characteristic \(p\), and a conformal vertex \(A\)-subalgebra \(W_A\subset V\) such that

\[
W_A\otimes_A\mathbb C\cong V,
\qquad (W_A)_m\text{ is finite free of rank }\dim_{\mathbb C}V_m.
\]

The normalized invariant pairing takes values in \(A\), and all divided Möbius operators preserve the model. The pairing need not be perfect. The coefficient field may be transcendental over \(\mathbb Q\), and \(A\) is not claimed to be the localization of a number ring. This removes a product-model existence gap at the two specified primes and supplies a dimension-preserving finite-field reduction, without proving the desired arithmetic theorem.

## Choice of generator

Choose finitely many homogeneous positive-weight **quasiprimary** strong generators \(S\), and include \(\omega\). Here quasiprimary means \(L_1s=0\), not that every positive Virasoro mode annihilates \(s\).

Here is an explicit Möbius argument for the needed generator replacement. Invariance and \(T\mathbf1=0\) give \(B(L_1v,\mathbf1)=B(v,T\mathbf1)=0\) for \(v\in V_1\); hence \(L_1V_1=0\). For \(m\ge2\), put \(a_0=1\) and

\[
a_j=-\frac{a_{j-1}}{j(2m-j-1)},\qquad 1\le j\le m-1,
\qquad P_m=\sum_{j=0}^{m-1}a_jT^jL_1^j.
\]

The \(\mathfrak{sl}_2\) relation gives

\[
L_1T^jL_1^jv=T^jL_1^{j+1}v+j(2m-j-1)T^{j-1}L_1^jv.
\]

The recurrence cancels adjacent terms, and \(L_1^mv=0\) by \(L_1V_1=0\). Thus \(P_mv\in\ker L_1\), while \(v-P_mv\in TV_{m-1}\). The case \(m=1\) is immediate. Consequently

\[
V_m=\ker(L_1:V_m\to V_{m-1})+L_{-1}V_{m-1}
\quad(m\ge1).
\]

Starting with a finite generating weight cutoff, quasiprimary bases through that cutoff, together with their derivatives, span the original generator spaces. Derivatives are strong words, so finitely many quasiprimary vectors still strongly generate. The conformal vector is quasiprimary.

Apply the preceding spreading lemma to this set \(S\). It gives a finitely generated field \(K\subset\mathbb C\), a \(K\)-form, and finite expressions for all singular generator products as strong words with coefficients in \(K\).

## Choice of valuation

A finitely generated field extension \(K/\mathbb Q\) admits a discrete valuation extending the \(p\)-adic valuation on \(\mathbb Q\). To see this, choose a transcendence basis, give \(\mathbb Q(t_1,\ldots,t_r)\) its Gauss \(p\)-adic valuation, and extend this valuation to the finite algebraic extension \(K\). Its value group remains discrete with finite ramification index. Let \(A\) be the resulting valuation ring. Then \(A\) is a DVR and \(v(p)>0\).

The independent audit gives a stronger choice with finite residue field. Choose algebraically independent images of the finite transcendence basis in \(\mathbb Q_p\), possible because the excluded algebraic closure at each step is countable and \(\mathbb Q_p\) is uncountable. Then extend the embedding to \(K\) by a root of a primitive-element polynomial in a finite extension \(L/\mathbb Q_p\). The pulled-back valuation has a nonzero discrete value group and residue field contained in the finite residue field of \(L\). Its valuation ring is the \(A\subset K\subset\mathbb C\) used in the strengthened statement. It need not be essentially of finite type over \(\mathbb Z\). The complete argument is in [the companion audit](2026-10-06-triangle-cc-local-conformal-audit.md) and was independently checked in [the valuation review](nodal-local-model-rank-review-2026-10-06.md).

Only finitely many singular-product coefficients will be used, so some positive power of \(p\) makes all of them integral. The difficulty is to do this without rescaling \(\omega\); the next weight estimate addresses exactly that point.

## Weight rescaling

Leave \(\omega\) unchanged and replace every other \(s\in S\) by

\[
\widetilde s=p^{N\operatorname{wt}(s)}s
\]

for one sufficiently large integer \(N\ge0\). Put \(\widetilde\omega=\omega\).

For a strong word \(w=s^1_{-r_1}\cdots s^k_{-r_k}\mathbf1\), let

\[
e(w)=\sum_{i:s^i\ne\omega}\operatorname{wt}(s^i).
\]

Its expression in rescaled generators is \(\widetilde w=p^{Ne(w)}w\). Since every derivative contributes nonnegative weight and the omitted copies of \(\omega\) have positive weight,

\[
e(w)\le\operatorname{wt}(w).
\]

For \(s,t\ne\omega\) and \(j\ge0\), each word in the fixed expression for \(s_jt\) has weight \(\operatorname{wt}(s)+\operatorname{wt}(t)-j-1\). Its coefficient after rescaling gains a power of \(p\) with exponent at least \(N(j+1)\). Thus every such coefficient becomes integral for large \(N\).

For \(\omega_j s=L_{j-1}s\), the cases \(j=0,1\) are

\[
\omega_0\widetilde s=T\widetilde s,
\qquad \omega_1\widetilde s=\operatorname{wt}(s)\widetilde s,
\]

with integral coefficients, and \(j=2\) vanishes by quasiprimary choice. For \(j\ge3\), each output word has weight \(\operatorname{wt}(s)+1-j\), so its coefficient gains at least \(N(j-1)\) powers of \(p\). These coefficients are therefore integral too.

The singular products in the opposite order, \(s_j\omega\), follow from skew symmetry once the word span is stable under divided translation. This stability is integral: \(D^{(a)}s=s_{-a-1}\mathbf1\), the identity

\[
D^{(a)}(u_m v)=\sum_{b=0}^{a}(D^{(b)}u)_mD^{(a-b)}v
\]

uses integral coefficients. More explicitly, for \(r\ge1\),

\[
D^{(a)}(s_{-r}u)=\sum_{b=0}^a\binom{r+b-1}{b}s_{-r-b}D^{(a-b)}u.
\]

Induction on word length proves stability without using mode closure as a premise. Skew symmetry then has the integral form

\[
s_j\omega=\sum_{a\ge0}(-1)^{j+a+1}D^{(a)}(\omega_{j+a}s).
\]

Finally, \(\omega_j\omega\) has the familiar coefficients \(T\omega,2\omega,0,(c/2)\mathbf1\); here \(c/2=12n\in A\). Thus every singular product of rescaled generators has integral strong-word coefficients while the original conformal vector remains in the model.

## Closure and rank

Let \(W_A\) be the \(A\)-span of all strong words in the rescaled set. The integer-binomial commutator/iterate induction of the spreading lemma proves closure under every vertex mode. Each grade is finitely generated, because the generating set is finite and has positive weights. Each grade is torsion-free, as a submodule of the \(K\)-form, so it is free over the DVR \(A\).

Rescaling by nonzero elements of \(K\) does not change the strong-word \(K\)-span. Therefore the rank of \((W_A)_m\) equals \(\dim_K(W_K)_m=\dim_{\mathbb C}V_m\). The vacuum and original conformal vector belong to \(W_A\), and all conformal identities restrict.

## Integral pairing

Every rescaled generator is still quasiprimary. If \(s\) has weight \(h\), invariance gives the mode adjoint

\[
(s_m)^*=(-1)^h s_{2h-m-2}.
\]

It contains no factorial denominator. Pair two strong words by moving each generator mode across this invariant pairing. Closure under every mode keeps the resulting vector in \(W_A\); at the end only its vacuum coefficient occurs, and \((W_A)_0=A\mathbf1\). Since \(B(\mathbf1,\mathbf1)=1\), every such pairing lies in \(A\).

This assertion is integrality only. Rescaling generators can deliberately make their pairings highly divisible by \(p\), so unimodularity or nondegeneracy of the special-fiber pairing is not inferred.

There is also integral stability under positive divided Möbius operators. For a quasiprimary generator \(s\) of weight \(h\),

\[
\frac{L_1^a}{a!}(s_mu)
=\sum_{b=0}^a\binom{2h-m-2}{b}s_{m+b}\frac{L_1^{a-b}}{(a-b)!}u.
\]

The coefficients are integers. Induction on word length and the already proved full mode closure establish stability. The earlier divided-translation formula and integer grading supply the other divided Möbius operators. This strengthening passed the [independent algebra review](2026-10-06-triangle-local-conformal-model-review.md).

## Remaining boundary

The previous list of missing premises can be narrowed: a flat conformal product model with integral normalized pairing and divided Möbius operators exists over a mixed-characteristic DVR with finite residue field at either critical prime. What remains unproved is a perfect model, suitable preservation of the special-fiber representation theory, and an arithmetic mechanism. Finite free ranks alone can be arbitrary and do not prove \(12\mid n\dim V_n\).
