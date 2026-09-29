# Modular route

Status: the arithmetic reductions and formal obstructions below are proved. They do not prove the conjecture or construct a VOA counterexample. This note was developed independently from the other routes and reviewed by a second agent; no novelty claim is intended.

## Character reduction

Write
\[
\phi(q)=\prod_{m\geq1}(1-q^m),\qquad
E_4(q)=1+240\sum_{m\geq1}\sigma_3(m)q^m,\qquad
j(q)=\frac{E_4(q)^3}{q\phi(q)^{24}}.
\]
For a VOA in the question, genus-one modularity makes its character a monic polynomial \(P(j)\) of degree \(n\). Integrality of its Fourier coefficients makes \(P\in\mathbb Z[j]\): subtract the leading monomial successively, starting with the most negative Fourier power. Its constant Fourier coefficient is \(\dim V_n\).

The relevant modularity input is that the holomorphic VOA has a one-dimensional character representation, and \(c=24n\) makes its \(T\)-action trivial. The relation \(S^2=(ST)^3\) then makes its \(S\)-action trivial as well. A modular function holomorphic in the upper half-plane and with its only pole at the cusp is a polynomial in \(j\). These facts alone impose no divisibility on the constant coefficient of that polynomial.

The same polynomial formulation and its equivalence to the constant Fourier coefficient are stated in [Lin–Pei, Section 3.1](https://arxiv.org/abs/2112.10724v2), available in the [local source](../input/arxiv/2112.10724v2/source/tmf.tex). Their proof of the congruence uses Borcherds's lattice theorem. The following elementary proof does not need that theorem.

## Constant-term lemma

For every integer \(r>0\),
\[
\operatorname{CT}_q j(q)^r\equiv0\pmod{24}.
\]

Indeed, \(E_4^{3r}\equiv1\pmod{24}\), so, with
\[
F_r(q)=\phi(q)^{-24r}=\sum_{s\geq0}a_r(s)q^s\in\mathbb Z[[q]],
\]
we have
\[
\operatorname{CT}_q j^r\equiv a_r(r)\pmod{24}.
\]
Logarithmic differentiation in formal power series gives
\[
q\frac{dF_r}{dq}=24rF_r\sum_{s\geq1}\sigma_1(s)q^s.
\]
Taking the coefficient of \(q^r\) and cancelling the nonzero integer \(r\) over \(\mathbb Z\) gives the exact identity
\[
a_r(r)=24\sum_{s=1}^r\sigma_1(s)a_r(r-s).
\]
This proves the lemma. Cancelling \(r\) before reducing modulo 24 is essential; no invertibility of \(r\) modulo 24 is asserted.

An independent differential check is available from
\[
q\frac{dj}{dq}=-j\frac{E_6}{E_4}.
\]
The constant term of \(q(d/dq)j^r\) is zero, hence \(\operatorname{CT}(j^rE_6/E_4)=0\). Since \(E_6/E_4\in1+24q\mathbb Z[[q]]\), the same congruence follows.

Consequently every \(P\in\mathbb Z[X]\) satisfies
\[
\operatorname{CT}_q P(j(q))\equiv P(0)\pmod{24}.
\]
Thus constant-term extraction modulo 24 is a ring homomorphism on \(\mathbb Z[j]\), namely evaluation at \(j=0\). The modulus 24 is optimal for this universal assertion: \(\operatorname{CT}(j)=744\), \(\operatorname{CT}(j^2)=947304\), and their gcd is 24.

## Exact remaining condition

Since
\[
d(n)=\frac{24}{\gcd(24,2n)}=\frac{12}{\gcd(12,n)}\mid24,
\]
the conjecture is exactly the following restriction on characters that are actually realized:
\[
d(n)\mid P(0),\qquad\text{equivalently}\qquad 12\mid nP(0).
\]
Writing \(P\) in powers of \(J=j-744\) gives the same restriction, because 744 is divisible by 24. The arithmetic lemma transfers the unknown congruence; it does not prove it.

## Tensor product

Suppose two actual characters \(P(j)\) and \(Q(j)\), of central charges \(24m\) and \(24n\), satisfy the conjecture. Put \(a=P(0)\), \(b=Q(0)\). Then
\[
(m+n)ab=(ma)b+a(nb)
\]
is divisible by 12. The character of their tensor product is \(P(j)Q(j)\), so the conjecture holds for that product. This proves closure of the satisfying class under tensor products without analyzing convolution of Fourier coefficients.

Equivalently, \(d(m+n)\mid d(m)d(n)\). In the graded ring of integer character polynomials, with the central-charge parameter retained as the grade, the proposed image lies in the kernel of the map obtained by applying the grading derivation, evaluating at \(j=0\), and reducing modulo 12. The Leibniz rule explains the product compatibility but supplies no reason for an arbitrary realized character to lie in that kernel.

## All-order formal obstruction

For every \(n\geq1\), set
\[
Z_n(q)=j(q)^n+1.
\]
It is a modular function with integral, nonnegative Fourier coefficients, leading coefficient one, and the correct pole order \(n\). Its constant term is 1 modulo 24. Thus it violates the conjectural divisor whenever \(12\nmid n\), as a **formal candidate only**.

It also passes nonnegative integral Virasoro-primary multiplicity constraints at every weight. This stronger statement is not a finite numerical check. At \(c=24n>1\), the vacuum and positive-weight Virasoro characters have the respective shapes
\[
q^{-n}\frac{1-q}{\phi(q)},\qquad
\frac{q^{h-n}}{\phi(q)}\quad(h>0).
\]
The formal primary multiplicity series for \(Z_n\) is therefore
\[
\begin{aligned}
B_n(q)
&=\phi(q)q^nZ_n(q)-(1-q)\\
&=E_4(q)^{3n}\phi(q)^{-(24n-1)}+q^n\phi(q)-1+q.
\end{aligned}
\]
The constant coefficient of \(B_n\) is zero. At every positive weight \(h\), the first term has coefficient at least \(24n-1\): its \(E_4^{3n}\) factor has nonnegative coefficients and constant one, and the factor \((1-q^h)^{-(24n-1)}\) alone supplies \(24n-1\) possibilities in the other factor. Euler's pentagonal theorem gives \([q^k]\phi\in\{-1,0,1\}\). The remaining \(+q\) only helps. Hence
\[
[q^h]B_n\geq24n-2>0\qquad(h>0).
\]
All the formal multiplicities are nonnegative integers. Thus modularity, ordinary integrality, positive coefficients, the vacuum descendant condition, and a full positive Virasoro-character decomposition together still do not imply the conjecture.

For completeness, the positive-weight Verma characters here are irreducible ones, not an approximation omitting null vectors. In the Kac determinant parametrization
\[
c=13-6(t+t^{-1}),\qquad
h_{r,s}=\frac{(rt-s)^2-(t-1)^2}{4t},
\]
when \(1<c<25\), \(t\) lies on the unit circle and is nonreal. Reality of \(h_{r,s}\) forces \(r=s\), then \(h_{r,r}\leq0\). When \(c\geq25\), take \(t=-x<0\); the numerator becomes \((rx+s)^2-(x+1)^2\geq0\), so again \(h_{r,s}\leq0\). Thus no positive real \(h\) is a reducibility root. The sole zero-weight root is \((r,s)=(1,1)\), giving the vacuum relation \(L_{-1}\mathbf1=0\).

There is no multiplication, locality, rationality, or \(C_2\)-cofiniteness construction behind \(Z_n\). In particular, the formal Virasoro module supplied by this calculation is not thereby a VOA. These candidates identify precisely the limits of a genus-one coefficient argument.

## Variant with no weight-one state

The same obstruction survives the additional condition that the formal weight-one space vanish. For \(n\geq2\), set
\[
\widetilde Z_n(q)=J(q)^n+1,\qquad J=j-744.
\]
This has nonnegative integral Fourier coefficients, leading term \(q^{-n}\), no weight-one state, and constant term 1 modulo 24. It therefore violates the proposed divisor whenever \(12\nmid n\). Its formal Virasoro-primary multiplicities are nonnegative at every weight, as the following comparison with an actual VOA proves.

Let \(M=V^\natural\) be the Monster VOA, with character
\[
J=q^{-1}+196884q+21493760q^2+\cdots.
\]
The facts used about unitarity are established in [Dong–Lin, *Unitary vertex operator algebras*, arXiv:1308.2361v1](https://arxiv.org/pdf/1308.2361v1): Theorem 4.15 proves that \(M\) is unitary, Proposition 2.9 gives tensor-product unitarity, and Lemma 2.5(2) gives complete reducibility under the Virasoro algebra. These facts apply here to the known VOA \(M^{\otimes n}\); unitarity is not added to the hypotheses of the conjecture or assumed for a VOA realizing \(\widetilde Z_n\).

Since \(M_1=0\) and \(\dim M_2=196884\), there are
\[
A=196883
\]
copies of \(L(24,2)\) in the Virasoro decomposition of \(M\), in addition to the vacuum summand \(L(24,0)\). In the first two fixed tensor factors select the direct sum of these weight-two modules; in every remaining factor select the vacuum Virasoro summand. The resulting subspace of \(M^{\otimes n}\) is
\[
W=\bigl(L(24,2)^{\oplus A}\bigr)^{\otimes2}\otimes L(24,0)^{\otimes(n-2)}.
\]
It is invariant under the diagonal Virasoro algebra of central charge \(24n\). Its graded orthogonal complement is also invariant because \(L_k^*=L_{-k}\). Thus the diagonal Virasoro primary multiplicities of \(W\) give lower bounds on those of \(M^{\otimes n}\). This is an algebraic graded decomposition: each weight space is finite-dimensional, so no assertion about completion of an infinite-dimensional subspace is needed.

The smallest weight of \(W\) is four, so it contains no vacuum Virasoro summand. Its diagonal primary multiplicity series is exactly
\[
\begin{aligned}
\phi(q)\operatorname{Tr}_Wq^{L_0}
&=A^2q^4\frac{(1-q)^{n-2}}{\phi(q)^{n-1}}\\
&=\frac{A^2q^4}{1-q}\prod_{m\geq2}(1-q^m)^{-(n-1)}.
\end{aligned}
\]
Every coefficient at weight \(h\geq4\) is at least \(A^2\). Complete reducibility and the irreducible positive-weight characters established above justify identifying this numerator with primary multiplicities.

Write
\[
C_n(q)=\phi(q)q^nJ(q)^n-(1-q)
\]
for the primary multiplicity series of the actual tensor product. Direct expansion in the remaining weights gives
\[
[q^0]C_n=[q^1]C_n=0,\qquad
[q^2]C_n=196884n-1,\qquad
[q^3]C_n=(21493760-196884)n.
\]
The formal primary series for \(\widetilde Z_n\) is
\[
\widetilde B_n=C_n+q^n\phi(q).
\]
Euler's pentagonal theorem bounds the coefficient change by one in absolute value. Because \(n\geq2\), weights zero and one are unchanged, while every weight at least two retains a positive coefficient by the displayed bounds. This proves positivity at all weights, including those beyond any numerical truncation.

Only the baseline \(J^n\) comes from the actual tensor product \(M^{\otimes n}\). Adding one to its character changes formal primary multiplicities in infinitely many weights and supplies no vertex-operator multiplication. In particular, this construction establishes no VOA with character \(J^n+1\). It shows that imposing \(V_1=0\), together with all the preceding genus-one and Virasoro conditions, still leaves formal violations.

## Hecke operation

For a weight-zero function \(f=\sum_kc(k)q^k\), define the integral normalization
\[
H_mf(\tau)=\sum_{ad=m}\sum_{b=0}^{d-1}f\left(\frac{a\tau+b}{d}\right).
\]
Summing the roots of unity gives
\[
[q^\ell]H_mf
=\sum_{a\mid\gcd(m,\ell)}\frac{m}{a}\,c\left(\frac{m\ell}{a^2}\right),
\]
where every divisor of \(m\) is included if \(\ell=0\). Therefore integral nonnegative Fourier coefficients stay integral and nonnegative, and
\[
\operatorname{CT}(H_mf)=\sigma_1(m)\operatorname{CT}(f).
\]
In particular, \(H_mJ\) has principal part \(q^{-m}\), zero constant term, and nonnegative coefficients at positive powers; it is the normalized Faber polynomial. An arbitrary nonnegative integral principal part and independently chosen nonnegative constant can thus be completed to a modular function with nonnegative integral Fourier coefficients by taking a nonnegative sum of these Faber polynomials and that constant.

Hecke integrality creates no missing congruence. For example, \(\sigma_1(25)=31\), and \(d(25n)=d(n)\); applying \(H_{25}\) to \(j^n+1\) preserves failure of the desired divisor whenever \(12\nmid n\). Hecke transforms are not automatically VOA characters: \(H_3j\) has pole order three but its prospective weight-two space is zero, so it lacks the required stress tensor. No assertion of VOA realization follows from the arithmetic closure.

## Verification and gap

The dependency-free exact-integer script [modular_check.py](modular_check.py), run as

```sh
uv run research/lin-pei-divisibility/work/modular_check.py
```

checks the constant-term lemma and exact Euler recurrence for \(1\leq n\leq120\), checks the formal primary multiplicities of \(j^n+1\) through grade 120 for the same \(n\), checks those of \(J^n+1\) for \(2\leq n\leq120\) through grade 120, and checks the divisor product compatibility for \(m,n\leq120\). Its first constant terms are
\[
744,\quad947304,\quad1355202240.
\]
The all-order claims depend on the proofs above, not on extrapolation from these finite checks. A second agent independently checked the constant-term cancellation, tensor-product arithmetic, both positive-primary constructions, the Kac-determinant justification, and the Hecke normalization. The reviewer also verified the Monster unitarity citation and the graded orthogonal-complement argument used in the weight-one-zero variant.

The missing input is a constraint specific to actual strongly rational holomorphic VOAs forcing \(12\mid nP(0)\). Neither a formal modular function nor its positive Virasoro decomposition supplies it. Tensor products propagate a theorem once established for their factors; they do not reduce the entire VOA class to already known factors.
