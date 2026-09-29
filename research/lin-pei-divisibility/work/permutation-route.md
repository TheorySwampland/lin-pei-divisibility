# Formal symmetric-product operation

Status: exact formal derivation, passed [independent arithmetic review](arithmetic-review.md). This route tests a proposed necessary condition, not the existence of orbifold VOAs.

## Question

Could integrality, positivity, and modularity of every symmetric-product character force Lin–Pei divisibility of an arbitrary seed character? At the level of the unrefined genus-one formula, the answer is no.

The starting identity is the untwisted specialization of Lin's [Hecke and DMVV formula](https://arxiv.org/abs/2207.14076v3), in the supplied [source](../input/arxiv/2207.14076v3/source/monster.tex), labels `Hecke` and `DMVV`. We use it here purely as an operation on modular functions, without inferring a VOA from its output.

## Formal construction

Let \(f(q)=\sum_{\ell\geq-k}c(\ell)q^\ell\in\mathbb Z((q))\) be a weight-zero modular function invariant under the full group \(\mathrm{SL}_2(\mathbb Z)\), holomorphic on the upper half-plane, with \(k\geq1\), \(c(-k)=1\), and \(c(\ell)\geq0\). Define

\[
\mathcal S_f(p,q)=\prod_{a\geq1,\,b\in\mathbb Z}
(1-p^a q^b)^{-c(ab)}=\sum_{N\geq0}p^N S_N(f)(q).
\]

Here \(c(t)=0\) for \(t<-k\). The expansion is first in \(p\). Any nonzero factor has \(ab\geq-k\), so \(b\geq-k/a\geq-ka\). To check finiteness, substitute \(p=u q^k\). Every factor then has the form \((1-u^a q^{b+ka})^{-c(ab)}\), with both exponents nonnegative. For fixed bidegree \((N,M)\), only \(a\leq N\) and \(0\leq b+ka\leq M\) occur, leaving finitely many factors and terms. Thus \(S_N(f)\in q^{-kN}\mathbb Z[[q]]\) is well-defined.

Since every factor has a nonnegative integral binomial expansion, every coefficient of \(S_N(f)\) is a nonnegative integer. Equality in the lower bound \(b\geq-ka\) is possible only for \(a=1,b=-k\), because \(k>0\). The unique factor at this bound is \((1-pq^{-k})^{-1}\). Therefore

\[
S_N(f)=q^{-kN}+O(q^{-kN+1}).
\]

Taking a formal logarithm gives

\[
\log\mathcal S_f
=\sum_{a,r\geq1}\sum_{b\in\mathbb Z}\frac{c(ab)}r p^{ar}q^{br}
=\sum_{N\geq1}p^N T_Nf,
\]

where \(b\) runs over all integers and

\[
T_N f(\tau)=\frac1N\sum_{ad=N}\sum_{s=0}^{d-1}
f\left(\frac{a\tau+s}{d}\right).
\]

Indeed, summation over \(s\) retains only Fourier indices divisible by \(d\), giving \(T_Nf=\sum_{ad=N}a^{-1}\sum_b c(db)q^{ab}\). This is exactly the coefficient of \(p^N\) in the logarithm, with \(a=r,d\) the former product index. Weight-zero Hecke operators preserve modularity and holomorphy away from the cusp. Every coefficient in the exponential is therefore a weakly holomorphic modular function. Together with the integral Fourier expansion and principal term, this proves \(S_N(f)\in\mathbb Z[j]\), monic of degree \(kN\).

## Consequence for the research route

For every \(k\geq1\), the seed \(f=j^k+1\) meets these hypotheses. Its constant coefficient is \(1\pmod{24}\), by the arithmetic lemma in [the modular route](modular-route.md). It violates the target whenever \(12\nmid k\). Nevertheless, all of its formal symmetric products have modular, nonnegative integral characters with a unique leading vacuum term. This persists under any finite iteration of the operation, because the preceding hypotheses are preserved.

Thus the existence of this entire unrefined formal character tower does not imply the conjecture. This does not say that arbitrary permutation orbifold consistency, operator products, refined twisted traces, or higher-genus sewing impose no further condition. No VOA realizing the violating seed or its tower is supplied.

For an explicit low-degree check, the formula gives

\[
S_2(f)=\frac12f(\tau)^2+
\frac12\left[f(2\tau)+f(\tau/2)+f((\tau+1)/2)\right].
\]

With \(f=J+1=j-743\), its constant coefficient is

\[
\frac{393768+1+3}{2}=196886\equiv2\pmod6.
\]

This is a second violating formal character at central-charge label 48, not a counterexample VOA. The calculation also shows explicitly that integrality of the half-sum does not supply the missing factor of three.

## Next useful question

A successful permutation argument must use structure beyond the displayed unrefined genus-one operation, such as constraints on actual twisted-sector intertwiners or a realization theorem with a genuinely stronger hypothesis. Rechecking integral coefficients of further formal symmetric products alone cannot close this gap.
