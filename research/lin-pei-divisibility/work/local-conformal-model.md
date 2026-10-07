# Local conformal model

Status: proved for every VOA in the fixed problem class. The constituent arguments passed independent algebraic and valuation reviews and a lead review; the complete saved proof passed final independent review. The construction gives a model at every prescribed prime with finite free graded pieces, the original conformal vector, an integral normalized invariant pairing, and integral divided Möbius operators. Its residue field is finite. It does not give a perfect pairing or preserve simplicity, rationality, holomorphy, or \(C_2\)-cofiniteness after reduction.

This removes a product-model existence gap in the [integral-refinement route](geometric-integrality.md). It does not imply the fixed divisibility conjecture in [the problem](../input/problem.md).

The subsequent [coordinate-model theorem](local-coordinate-model.md) strengthens this same construction to a full integral formal-coordinate group-scheme coaction, while retaining all conclusions below. It separately proves that the ordinary strong-identity sewing hypothesis can fail in every such model of an actual target VOA.

## Statement

Let \(V=\bigoplus_{m\ge0}V_m\) be strongly rational and holomorphic over \(\mathbb C\), with central charge \(c=24n\), \(n\ge1\), and normalized invariant bilinear form \(B(\mathbf1,\mathbf1)=1\).

**Theorem.** There is a finitely generated field \(K/\mathbb Q\), embedded in \(\mathbb C\), and a conformal \(K\)-form \(V_K\) of \(V\) with the following property. For every prime \(p\), there are a discrete valuation ring \(A\subset K\) with fraction field \(K\) and finite residue field \(k\) of characteristic \(p\), and a graded conformal vertex \(A\)-subalgebra \(V_A\subset V_K\), such that:

* \((V_A)_0=A\mathbf1\), and the original conformal vector \(\omega\) belongs to \(V_A\).
* Every \((V_A)_m\) is finite free of rank \(\dim_{\mathbb C}V_m\), and \(V_A\otimes_AK=V_K\), \(V_A\otimes_A\mathbb C=V\).
* The normalized form satisfies \(B(V_A,V_A)\subset A\).
* All divided powers \(L_{-1}^r/r!\) and \(L_1^r/r!\), and the grading binomial operators, preserve \(V_A\).

Consequently \(\overline V=V_A\otimes_Ak\) is a graded conformal vertex algebra over a finite field, with the original graded dimensions and the reduced normalized invariant pairing and divided Möbius action. The integral Virasoro central parameter is \(c/2=12n\); this formulation does not divide by two in characteristic two.

The theorem does not say that \(K\) is a number field or that \(A\) is essentially of finite type over \(\mathbb Z\). It does not say that the reduced pairing is nondegenerate. The residue-field dimension statement concerns every grade simultaneously, not only a fixed truncation.

The proof uses finite strong generation, CFT type, finite graded dimensions, a nondegenerate normalized invariant pairing, and \(c/2\in\mathbb Z\). Rationality and holomorphy are not otherwise used. In the fixed class, \(C_2\)-cofiniteness supplies finite strong generation by the standard spanning theorem; see [Gaberdiel–Neitzke, *Rationality, quasirationality and finite W-algebras*](https://arxiv.org/abs/hep-th/0009235).

## Finite quasiprimary generator

Write \(T=L_{-1}\), \(E=L_1\), and \(Q_m=\ker(E:V_m\to V_{m-1})\). Invariance gives

\[
B(Ev,\mathbf1)=B(v,T\mathbf1)=0\qquad(v\in V_1).
\]

Since \(EV_1\subset V_0=\mathbb C\mathbf1\), it follows that \(EV_1=0\).

For \(m\ge2\), define

\[
P_m=\sum_{j=0}^{m-1}a_jT^jE^j,
\qquad a_0=1,
\qquad a_j=-\frac{a_{j-1}}{j(2m-j-1)}.
\tag{1}
\]

Every denominator is nonzero in characteristic zero. The \(\mathfrak{sl}_2\) relations give, on \(V_m\),

\[
ET^jE^j=T^jE^{j+1}+j(2m-j-1)T^{j-1}E^j.
\]

Adjacent terms cancel in \(EP_m\), and \(E^mV_m=0\) follows from \(EV_1=0\). Therefore \(P_mV_m\subset Q_m\) and \(v-P_mv\in TV_{m-1}\). Including the immediate case \(m=1\),

\[
V_m=Q_m+TV_{m-1}\qquad(m\ge1).
\tag{2}
\]

Take a weight cutoff containing an initial finite strong generating set and \(\omega\), and choose bases of the quasiprimary spaces through that cutoff, with \(\omega\) included. Equation (2) expresses every original generator as a linear combination of derivatives of this finite set. Since

\[
T^rq=r!q_{-r-1}\mathbf1,
\qquad
(T^rq)_{-s}=s(s+1)\cdots(s+r-1)q_{-s-r}\quad(s\ge1),
\]

substitution in strong words shows that the new set still strongly generates. Denote it by \(S\). Every generator has positive integer weight and is quasiprimary. This choice is made before defining the coefficient field; no integrality is claimed for the projector (1).

## Spreading to one coefficient field

A strong word means

\[
s^1_{-r_1}\cdots s^a_{-r_a}\mathbf1,
\qquad s^i\in S,\quad r_i\ge1,
\tag{3}
\]

including the empty word. For each \(s,t\in S\) and \(j\ge0\), choose a finite strong-word expression for \(s_jt\). Only finitely many of these products are nonzero, by their weights. Let \(R\subset\mathbb C\) be generated over \(\mathbb Z\) by their finitely many coefficients, and let \(W_R\) be the \(R\)-span of all words (3).

### Mode closure

The word span is closed under every mode, using only integer binomial identities. Induct on the sum of the weights of two homogeneous input words, \(N=\operatorname{wt}(u)+\operatorname{wt}(v)\); vacuum cases are immediate.

First let \(u=s\in S\). Negative modes preserve the span by definition. For \(m\ge0\) and \(v=t_{-r}v'\),

\[
s_m(t_{-r}v')
=t_{-r}(s_mv')
+\sum_{i\ge0}\binom mi(s_it)_{m-r-i}v'.
\tag{4}
\]

The first inner pair has smaller source weight. After inserting the chosen expression for \(s_it\), each pair in the sum has total source weight \(N-r-i<N\). Hence every term lies in \(W_R\).

For a general word \(u=s_{-r}u'\), the iterate identity gives

\[
u_mv
=\sum_{i\ge0}(-1)^i\binom{-r}{i}
\left(s_{-r-i}(u'_{m+i}v)-(-1)^ru'_{m-r-i}(s_iv)\right).
\tag{5}
\]

The first inner pair has smaller source weight. The calculation of \(s_iv\) has smaller source weight except when \(u'=\mathbf1,r=1\), which is precisely the generator case already treated. The subsequent pair \(u',s_iv\) has total source weight \(N-r-i<N\). All coefficients in (4)–(5) are integers, and truncation makes the sums finite on the fixed inputs. This proves closure.

There are finitely many words in each weight because the generating set is finite and all its weights are positive. Thus each \((W_R)_m\) is a finite torsion-free \(R\)-module, \((W_R)_0=R\mathbf1\), and the conformal structure restricts.

### Field descent

Set \(K=\operatorname{Frac}(R)\) and \(W_K=K W_R\). The word span surjects onto \(V\) after complex scalar extension. Injectivity requires a further argument; a word span alone would not establish it.

For homogeneous \(u,v\in(W_K)_a\), the invariant-pairing identity gives

\[
B(u,v)=(-1)^a\sum_{j\ge0}\frac1{j!}
\varepsilon\left((L_1^ju)_{2a-j-1}v\right)\in K,
\tag{6}
\]

where \(\varepsilon:K\mathbf1\to K\) takes the vacuum coefficient. The sum is finite, \(L_1\) is a mode of \(\omega\in W_K\), and all factorials are invertible in \(K\). Different weights are orthogonal.

Choose in each \(V_a\) a complex basis \(e_1,\ldots,e_d\) consisting of strong words. Its Gram matrix is invertible because the normalized pairing is nondegenerate on that grade, and (6) places its entries in \(K\). For \(w\in(W_K)_a\), all \(B(e_i,w)\) lie in \(K\). Solving with the Gram matrix shows that the coordinates of \(w\) in this basis belong to \(K\). Thus

\[
\dim_K(W_K)_a=\dim_{\mathbb C}V_a,
\qquad W_K\otimes_K\mathbb C\cong V.
\tag{7}
\]

Take \(V_K=W_K\). The field \(K/\mathbb Q\) is finitely generated, but its generators need not be algebraic. This completes the spreading argument without a number-field or finite-presentation assumption.

## Local place with finite residue field

Fix a prime \(p\). A finitely generated field \(K/\mathbb Q\) embeds in a finite extension of \(\mathbb Q_p\).

Indeed, choose a transcendence basis \(t_1,\ldots,t_r\) and put \(F=\mathbb Q(t_1,\ldots,t_r)\). Choose algebraically independent elements \(\alpha_1,\ldots,\alpha_r\in\mathbb Q_p\). At each finite step, the field generated by the preceding choices and its algebraic closure are countable, while \(\mathbb Q_p\) is uncountable. Sending \(t_i\) to \(\alpha_i\) embeds \(F\) in \(\mathbb Q_p\).

The finite extension \(K/F\) is separable. Write \(K=F(\theta)\), and choose a root of the transported minimal polynomial in a finite extension \(L/\mathbb Q_p\). Evaluation gives an embedding \(\iota:K\hookrightarrow L\): the polynomial remains irreducible over the embedded copy of \(F\), even if it factors over \(\mathbb Q_p\).

Restrict the valuation of \(L\), normalized by \(v(p)=1\), along \(\iota\), and define

\[
A=\{x\in K:v(\iota(x))\ge0\}.
\tag{8}
\]

The value group on \(K^\times\) is a subgroup of \(e^{-1}\mathbb Z\) containing \(\mathbb Z\), so it is nonzero and discrete. Therefore \(A\) is a DVR with fraction field \(K\). Its residue field embeds in the finite residue field of \(L\), and is consequently finite of characteristic \(p\).

Formula (8) defines a subring of the original \(K\subset\mathbb C\). The auxiliary \(p\)-adic embedding supplies a valuation; it does not replace the complex embedding used in (7). Such a DVR need not be essentially of finite type over \(\mathbb Z\), so this step proves no number-field descent.

## Keep the conformal vector unscaled

For one sufficiently large integer \(N\ge0\), replace every \(s\in S\setminus\{\omega\}\) by

\[
\widetilde s=p^{N\operatorname{wt}(s)}s,
\qquad \widetilde\omega=\omega.
\tag{9}
\]

For a word \(w\) in the original set, let \(e(w)\) be the sum of the weights of generator occurrences other than \(\omega\). Its rescaled word satisfies

\[
\widetilde w=p^{Ne(w)}w,
\qquad e(w)\le\operatorname{wt}(w).
\tag{10}
\]

For \(s,t\ne\omega\) and \(j\ge0\), an output word of \(s_jt\) has weight \(\operatorname{wt}(s)+\operatorname{wt}(t)-j-1\). Its coefficient after rescaling gains a power of \(p\) with exponent at least \(N(j+1)\). The finitely many such coefficients therefore become integral for sufficiently large \(N\).

For the mixed products with \(\omega\) first,

\[
\omega_0\widetilde s=T\widetilde s,
\qquad \omega_1\widetilde s=\operatorname{wt}(s)\widetilde s,
\qquad \omega_2\widetilde s=0.
\tag{11}
\]

These cases require no denominator clearing. For \(j\ge3\), each word in \(\omega_js\) has weight \(\operatorname{wt}(s)+1-j\), so its coefficient gains at least \(N(j-1)\) powers of \(p\). Increasing the same \(N\) clears all those coefficients as well. Ramification causes no problem because \(v(p)>0\).

The reverse products use integral divided translation. For \(D^{(a)}=T^a/a!\) and \(r\ge1\),

\[
D^{(a)}(s_{-r}u)
=\sum_{b=0}^a\binom{r+b-1}{b}s_{-r-b}D^{(a-b)}u.
\tag{12}
\]

Induction on word length proves that all \(D^{(a)}\) preserve the rescaled word span. This step uses only negative generator modes and therefore does not presuppose mode closure. Skew symmetry gives

\[
\widetilde s_j\omega
=\sum_{a\ge0}(-1)^{j+a+1}D^{(a)}(\omega_{j+a}\widetilde s),
\tag{13}
\]

which is integral by (11)–(12) and the preceding mixed-product estimate.

Finally, the singular products \(\omega_j\omega\) are \(T\omega,2\omega,0,(c/2)\mathbf1\), and zero thereafter. Here \(c/2=12n\in A\). Thus every ordered singular product of rescaled generators has integral strong-word coefficients while the original \(\omega\) stays in the model.

## Product closure and finite free grade

Define \(V_A\) to be the \(A\)-span of the strong words in the rescaled generators. The same integer-binomial induction (4)–(5) proves closure under every vertex mode. Each grade has finitely many spanning words and is torsion-free as a submodule of \(V_K\). A finite torsion-free module over a DVR is free.

Rescaling by nonzero elements of \(K\) does not change the strong-word \(K\)-span. Hence

\[
V_A\otimes_AK=V_K,
\qquad
\operatorname{rank}_A(V_A)_m=\dim_{\mathbb C}V_m.
\tag{14}
\]

Associativity of scalar extension and (7) give \(V_A\otimes_A\mathbb C\cong V\). This uses localization inside the fixed field form; no flatness of an arbitrary finite-type coefficient-ring inclusion is assumed. Since \(\omega\), \(\mathbf1\), and all their mode identities belong to the model, the original conformal structure restricts.

## Integral normalized pairing and Möbius action

Every rescaled generator remains quasiprimary. For such a generator of weight \(h\), the bilinear adjoint is

\[
(s_m)^*=(-1)^h s_{2h-m-2}.
\tag{15}
\]

There is no factorial denominator. Pair two strong words and move the outer generator mode of the first word across the pairing using (15). Full mode closure keeps the new second vector in \(V_A\). Repeating the operation reduces the pairing to a vacuum coefficient. Since \((V_A)_0=A\mathbf1\) and \(B(\mathbf1,\mathbf1)=1\),

\[
B(V_A,V_A)\subset A.
\tag{16}
\]

The pairing is bilinear, so rescaling introduces no complex conjugation issue.

The positive divided Möbius operators are integral too. Quasiprimary generation gives

\[
[L_1,s_m]=(2h-m-2)s_{m+1},
\]

and therefore

\[
\frac{L_1^a}{a!}(s_mu)
=\sum_{b=0}^a\binom{2h-m-2}{b}
s_{m+b}\frac{L_1^{a-b}}{(a-b)!}u.
\tag{17}
\]

The binomial coefficient is integral for every integer upper index. Induction on strong-word length, now using full mode closure when \(m+b\) is nonnegative, proves stability under all \(L_1^a/a!\). Equation (12) supplies all divided powers of \(L_{-1}\), and grading binomial operators are integral on integer-weight spaces. Their identities and the invariant-form identity restrict and then reduce over \(k\).

No step controls the valuations of Gram determinants. The normalized form can become degenerate after reduction even though each graded module is free and retains its rank. This distinction is essential for the [canonical sewing requirement](geometric-integrality.md#exact-local-requirement-for-integral-sewing).

## What remains for the conjecture

At \(p=2,3\), the theorem supplies a dimension-preserving conformal model over a DVR with finite residue field, an integral pairing, and the divided Möbius structure. These are no longer additional existence assumptions for this local product-level approach.

The construction supplies none of the following: a perfect normalized pairing, preservation of simplicity or rationality, preservation of holomorphy or \(C_2\)-cofiniteness, or a projectivity/trace identity forcing the critical rank congruence. The model is not claimed to be canonical or uniform over one number ring. In particular, its existence does not turn a finite-characteristic theorem with those stronger hypotheses into a theorem about the generic complex VOA.

Finite free ranks alone can be arbitrary. The remaining task is a property using the actual VOA multiplication that forces \(3\mid n\dim V_n\) and \(4\mid n\dim V_n\), or an equivalent coefficient-sensitive index. The frozen [tensor and arithmetic limitations](geometric-integrality.md#integral-action-does-not-mean-divisible-rank) remain applicable.

## Review

The [spreading proof and source scope](../msg/2026-10-06-triangle-cc-integral-form-audit.md) were independently reviewed before the local strengthening. The latter was checked in [the algebra review](../msg/2026-10-06-triangle-local-conformal-model-review.md) and [the complete companion audit](../msg/2026-10-06-triangle-cc-local-conformal-audit.md), including the finite-residue-field embedding and divided positive Möbius operators. A separate [valuation and rank review](../msg/nodal-local-model-rank-review-2026-10-06.md) checks the field embedding, DVR structure, every-grade freeness, and recovery of the original complex VOA. The lead read the complete proposal and the algebra/valuation audits and accepted the separated claims. The [final whole-file review](../msg/2026-10-06-triangle-local-model-final-review.md) passed the saved proof, all statements and equations, and its local references. Only this review-status update followed that mathematical gate.
