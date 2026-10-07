# D16 Boolean degree independent audit

Author: Lacia, independent modular audit. Date: 2026-10-07. The [entry](../ENTRY.md) governs this review. The Markdown style skill is applied.

**Verdict: PASS for the Boolean valuation, degree, and moment argument.** This review reads the entire [candidate](duality-d16-boolean-cusp-moment-2026-10-07.md) and independently checks its simultaneous coefficient bound (8), uniform factor eight (15), honest Boolean lift (16), and passage from the established pointwise cusp congruences to the moment (20)–(22). The cusp identities, their normalization, and the final actual-orbifold reduction are the parent reviewer's separate responsibility. The frozen [integral coset and cusp lemma](../work/order-eight-even-component-degree.md) and [D16 gate](geometry-d16-pair-cusp-gate-2026-10-06.md) are accepted as stated.

## Integer coefficient

For any integer-valued function \(H\) on the sixteen-dimensional Boolean cube, write its unique multilinear representative as

\[
H(x)=\sum_{A\subseteq[16]}h_Ax_A,
\qquad
h_A=\sum_{B\subseteq A}(-1)^{|A|-|B|}H(1_B).
\]

Here \(1_B\) has support exactly \(B\); the variables outside \(A\) are zero. This formula proves both existence over the integers and the implication

\[
H(x)\in2^s\mathbb Z\text{ at every point}
\quad\Longrightarrow\quad h_A\in2^s\mathbb Z\text{ for every }A.
\]

Consequently every quotient by a uniform power of two used in the candidate has its asserted integer multilinear polynomial before reduction modulo two. No division in a ring of characteristic two is involved.

For the signed theta series, the pair \(y,-y\ne0\) contributes twice one character. The coefficient of a degree-\(j\) monomial in that contribution is divisible by \(2^{j+1}\). For each fixed coefficient index only finitely many lattice vectors contribute. Multiplication by the integral unit \(W^{-6m}\) and the integral substitution from \(q'\) to \(z\) are integer linear operations independent of the label, so they preserve the divisibility of each nonconstant multilinear coefficient. The contribution of \(y=0\) is independent of the label. Since \(W\equiv1\pmod8\), its positive coefficients remain even after the same substitution. Thus for \(t>0\), including the constant monomial,

\[
v_2([x_A]K_t)\ge |A|+1.
\]

This verifies candidate (8) directly from its simultaneous signed-theta construction, rather than from a separate condition on each label.

## Uniform factor

For every antipodal pair, \(2\chi(a)\equiv2\pmod4\). Therefore \(K_m(a)\pmod4\) is label independent. The upstream anisotropic relation \(16\mid K_m(a)\) gives uniform divisibility by four. By the finite-difference identity all multilinear coefficients are divisible by four. After division by four, the displayed degree valuation kills every monomial of degree at least two modulo two. Hence \(K_m/4\pmod2\) is affine linear and vanishes on every anisotropic vector.

The anisotropic vectors affinely span this plus-type space. In a hyperbolic basis \(e_i,f_i\), the anisotropic vector \(e_1+f_1\) remains anisotropic upon addition of \(e_i\) or \(f_i\) for \(i\ge2\). The analogous pairs based at \(e_2+f_2\) give differences \(e_1,f_1\). Thus every basis vector is a difference of two anisotropic vectors. An affine function vanishing on them has zero linear part and, since the set is nonempty, zero constant part. It follows that \(8\mid K_m\) pointwise and coefficientwise. Together with (8), this proves exactly

\[
v_2([x_A]K_m)\ge\max(3,|A|+1).
\]

The argument does not assume that the anisotropic vectors form a subspace or that the coset theta series are constant on a quadratic stratum.

## Product valuation

The function \(Q\colon E\to\{0,1\}\) representing the quadratic form is

\[
Q=\frac{1-\prod_{i=1}^{8}(1-2x_{2i-1}x_{2i})}{2}.
\]

Its constant coefficient is zero. A nonzero monomial formed from \(h\) hyperbolic pairs has degree \(2h\) and coefficient \((-2)^{h-1}\). Therefore every nonempty coefficient satisfies \(v_2([x_A]Q)\ge\lceil|A|/2\rceil-1\), including coefficients which are zero. In particular, the candidate correctly retains the higher-degree integer terms of this lift.

Consider the integer multilinear representative of

\[
F=K_{m+1}-32QK_m+1536QK_{m-1}.
\]

In a product term let the supports be \(A,B\), with \(a=|A|\ge1\) and \(b=|B|\ge0\). Boolean reduction sends \(x_Ax_B\) to \(x_{A\cup B}\), without changing its scalar coefficient. If the resulting degree is at least fifteen, then \(a+b\ge15\); this remains true with arbitrary overlap. The contribution from \(32QK_m\) has valuation at least

\[
4+\lceil a/2\rceil+\max(3,b+1).
\]

If \(b\le2\), then \(a\ge13\), so this is at least \(4+7+3=14\). If \(3\le b\le14\), it is at least \(5+b+\lceil(15-b)/2\rceil\ge14\). If \(b\ge15\), the bound is larger still. Thus every such contribution is divisible by \(2^{14}\).

For \(1536QK_{m-1}\), use \(v_2(1536)=9\) and \(m-1>0\), so (8) also applies to the constant coefficient of \(K_{m-1}\). Its contribution has valuation at least

\[
9+\lceil a/2\rceil+b
\ge9+\lceil(a+b)/2\rceil
\ge17.
\]

The coefficient of degree \(d\ge15\) in \(K_{m+1}\) has valuation at least \(d+1\ge16\). Each coefficient of the Boolean-reduced products is a finite sum over pairs of supports. Since every summand has the asserted divisibility, collecting overlaps or cancelling summands cannot lower it. Therefore every degree-fifteen or degree-sixteen coefficient of \(F\) is divisible by \(2^{14}\).

## Moment

The parent cusp review supplies the candidate's pointwise conclusions: \(F\in2^{13}\mathbb Z\) everywhere, \(F\in2^{14}\mathbb Z\) on anisotropic labels, and \(F/2^{13}=c_{2m-1}\) on singular labels. The finite-difference formula gives coefficientwise divisibility by \(2^{13}\). The previous valuation calculation then proves

\[
f=F/2^{13}\pmod2,
\qquad \deg f\le14.
\]

For any linear functional \(\ell\), Boolean reduction of \(\ell f\) cannot raise degree, so \(\deg(\ell f)\le15\). A multilinear monomial supported on at most fifteen variables takes the value one at \(2^{16-|A|}\) cube points, an even number. Summing \(\ell f\) over the full cube therefore gives zero in \(\mathbb F_2\).

The anisotropic summands vanish by the cusp congruence. The zero label vanishes because \(\ell(0)=0\), with no assumption on \(f(0)\). On nonzero singular labels the upstream triangular-basis relation identifies \(f(a)\) with \(\lambda(a)\). Hence

\[
\sum_{\substack{a\ne0\\q(a)=0}}\ell(a)\lambda(a)=0
\]

for every linear functional. The algebraic dual separates vectors, proving the stated vector moment. No numerical sample, truncation experiment, frozen-check rerun, canonical edit, or commit was used in this review.
