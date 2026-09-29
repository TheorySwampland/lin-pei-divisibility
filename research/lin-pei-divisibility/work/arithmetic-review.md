# Independent arithmetic review

Reviewed 2026-09-29 from the full [entry](../ENTRY.md) and [fixed problem](../input/problem.md). The arguments below were derived independently of the modular-route draft, then checked against the permutation-route draft and the existing exact computation. The review passes the four claims within the scopes stated here; none supplies a proof for every VOA or an actual counterexample.

## Constant coefficient

Put \(\phi(q)=\prod_{m\geq1}(1-q^m)\), so \(j=q^{-1}E_4^3\phi^{-24}\). For each positive integer \(r\), write

\[
F_r(q)=\phi(q)^{-24r}=\sum_{s\geq0}f_{r,s}q^s\in\mathbb Z[[q]].
\]

Since \(E_4\equiv1\pmod{24}\),

\[
[q^0]j^r\equiv f_{r,r}\pmod{24}.
\]

Logarithmic differentiation in \(\mathbb Z[[q]]\) gives

\[
qF_r'=24rF_r\sum_{m\geq1}\sigma_1(m)q^m.
\]

Taking the coefficient of \(q^r\) and cancelling the same nonzero integer \(r\) on both sides gives the exact identity

\[
f_{r,r}=24\sum_{m=1}^{r}\sigma_1(m)f_{r,r-m}.
\]

Thus \(24\mid[q^0]j^r\). Cancelling \(r\) in this equality of integers is valid; it is not division in \(\mathbb Z/24\mathbb Z\). This distinction is essential when \(r\) is not coprime to 24. Consequently, if \(P\in\mathbb Z[X]\), then

\[
[q^0]P(j)\equiv P(0)\pmod{24}.
\]

The first two values, 744 and 947304, have greatest common divisor 24, so the uniform factor 24 for all positive powers cannot be increased.

## Character multiplier and tensor product

Suppose a holomorphic VOA character has central charge \(8k\), with \(k\geq0\), integer coefficients, the vacuum leading term, and the standard scalar modular transformation law. Set

\[
A=E_4/\eta^8,\qquad r\in\{0,1,2\},\qquad r\equiv k\pmod3.
\]

Then \(A^3=j\), \(A(-1/\tau)=A(\tau)\), and \(A(\tau+1)=e^{-2\pi i/3}A(\tau)\). The character has the corresponding multiplier with exponent \(k\). In particular its scalar \(S\)-multiplier is 1: evaluating its transformation law at \(\tau=i\), its convergent character value is a strictly positive real number.

It remains to check holomorphy of \(Z/A^r\), since merely cancelling the multiplier does not establish it. The only possible pole in the upper half-plane is at an image of \(\rho=e^{2\pi i/3}\), where \(A\) has a simple zero. The transformation \(ST\) fixes \(\rho\) and has derivative \(e^{-2\pi i/3}\). If \(Z\) has local vanishing order \(m\), its scalar multiplier gives \(m\equiv k\pmod3\). Hence \(m\geq r\), and the quotient is holomorphic. It is therefore a polynomial in \(j\), of degree \((k-r)/3\).

Moreover, \(q^{r/3}A^r\in1+q\mathbb Z[[q]]\), whose formal inverse is again integral. Thus \(Z/A^r\) has integral Fourier coefficients. Successively subtracting its leading coefficient times the appropriate monic power of \(j\) proves that its polynomial has integer coefficients. We obtain

\[
Z=A^rP(j),\qquad P\in\mathbb Z[X].
\]

For a finite tensor product with total central charge \(24n\), write each factor this way. The sum of the residues \(r_i\) is a multiple of 3. If at least one factor has central charge not divisible by 24, this sum is positive, so

\[
\prod_i Z_i=j^{(\sum_i r_i)/3}\prod_iP_i(j)
\]

is an integer polynomial with zero constant coefficient as a polynomial in \(j\). Its Fourier constant coefficient is divisible by 24. No sign assumption on the coefficients of the polynomials \(P_i\) is used.

This conclusion assumes each tensor factor has the holomorphic character transformation law; arbitrary rational nonholomorphic tensor factors need not satisfy it. It also does not assert that an arbitrary VOA admits such a tensor decomposition.

## All-grade Virasoro multiplicity

For every positive integer \(n\), the formal candidate \(Z=j^n+1\), labelled by central charge \(c=24n\), has integer coefficients, a unique vacuum leading term, and nonnegative coefficients. Its Fourier constant coefficient is 1 modulo 24, so it violates the target exactly when \(12\nmid n\).

The descendant subtraction has the exact form

\[
H_n(q):=\phi(q)q^nZ(q)-(1-q)
=E_4(q)^{3n}\phi(q)^{-(24n-1)}+q^n\phi(q)-1+q.
\]

The constant coefficient vanishes. Put \(d=24n-1\geq23\). For every \(m\geq1\), coefficientwise positivity and the factor \((1-q)^{-d}\) give

\[
[q^m]\left(E_4^{3n}\phi^{-d}\right)
\geq\binom{d+m-1}{m}\geq d.
\]

Euler's pentagonal identity

\[
\phi(q)=\sum_{t\in\mathbb Z}(-1)^tq^{t(3t-1)/2}
\]

shows that each coefficient of \(\phi\) is 0, 1, or \(-1\). Therefore

\[
[q^m]H_n\geq24n-2>0\qquad(m\geq1).
\]

This is an all-grade proof, not an extrapolation from the finite computation.

To interpret these numbers as multiplicities of irreducible Virasoro modules, one must check the characters at \(c=24\) as well as at \(c\geq48\). The Kac determinant roots can be parametrized as

\[
c=13-6(t+t^{-1}),\qquad
h_{a,b}(t)=\frac{(a^2-1)t+(b^2-1)t^{-1}-2(ab-1)}4,
\quad a,b\geq1.
\]

This is equivalent to the degeneracy parametrization in [Bershtein–Feigin–Trufanov, Section 2.2, Theorem 2.8](https://arxiv.org/html/2404.14350v3#S2.SS2), after setting \(t=-b_0^2\) for their parameter \(b_0\). The following root exclusion is elementary.

* For \(1<c<25\), take \(t=e^{i\theta}\) with \(\sin\theta\ne0\). A real root requires \(a=b\); then \(h_{a,a}=(a^2-1)(1-c)/24\leq0\).
* For \(c=25\), take \(t=-1\); then \(h_{a,b}=1-(a+b)^2/4\leq0\).
* For \(c>25\), take \(t<0\); all three terms in the displayed numerator are nonpositive, so every root is nonpositive.

Thus every Verma module with \(c>1\) and positive real highest weight is irreducible, and its character is \(q^{h-c/24}/\phi\). The vacuum quotient has character \(q^{-c/24}(1-q)/\phi\) for \(c>1\). Its irreducibility is stated explicitly in [Gorelik–Kac, Corollary 0.3.3](https://www.wisdom.weizmann.ac.il/~gorelik/simp.pdf): reducibility occurs only at the indicated central charges below 1.

Consequently \(j^n+1\) is exactly the character of the graded Virasoro module

\[
L(24n,0)\oplus\bigoplus_{m\geq1}
L(24n,m)^{\oplus[q^m]H_n}.
\]

Its graded pieces are finite-dimensional because only \(m\) up to the grade contribute. This supplies an actual representation of the Virasoro Lie algebra and a formal decomposition with positive integral multiplicities. It supplies neither compatible vertex operators nor a strongly rational holomorphic VOA. In particular, the word “primary” here describes this representation-level decomposition.

## Formal permutation operation

The argument in [permutation-route.md](permutation-route.md) is correct for a weight-zero function invariant under the full group \(\mathrm{SL}_2(\mathbb Z)\), holomorphic on the upper half-plane and meromorphic only at the cusp. Invariance under an unspecified subgroup would not by itself justify its conclusion \(S_N(f)\in\mathbb Z[j]\).

A convenient rigorous finiteness check is to substitute \(p=u q^k\) in the product. Every nonzero factor then has the form

\[
(1-u^aq^{b+ka})^{-c(ab)},\qquad b+ka\geq0.
\]

For a fixed bidegree \((N,M)\) in \((u,q)\), only \(a\leq N\) and \(0\leq b+ka\leq M\) can contribute. There are finitely many such factors, and the exponent from each factor is at most \(N\). This establishes the product in \(\mathbb Z[[u,q]]\), equivalently the claimed coefficients in \(q^{-kN}\mathbb Z[[q]]\).

Equality \(b+ka=0\) and \(ab\geq-k\) imply \(k a^2\leq k\), hence \(a=1,b=-k\). The sole zero-\(q\)-degree factor after the substitution is \((1-u)^{-1}\). This proves that every coefficient \(S_N(f)\) has leading term exactly \(q^{-kN}\), with coefficient 1.

The binomial expansion proves integral nonnegative coefficients. Taking the logarithm gives the normalized weight-zero Hecke operation

\[
[p^N]\log\mathcal S_f
=\frac1N\sum_{ad=N}\sum_{s=0}^{d-1}f\left(\frac{a\tau+s}{d}\right).
\]

The Fourier-index filter and normalization agree with the displayed product. Standard full-group Hecke invariance then proves modularity; each coefficient of the exponential is a finite polynomial in these Hecke transforms. Holomorphy in the upper half-plane and the finite cusp pole imply a polynomial in \(j\). The integral leading-term subtraction used above establishes membership in \(\mathbb Z[j]\).

All stated hypotheses are preserved, so any finite iteration is valid. There is an infinite family of these consistent formal coefficients; no analytic convergence claim for the full two-variable product is needed. The explicit \(S_2(J+1)\) calculation is also correct: its Fourier constant coefficient is 196886, which is 2 modulo 6.

The precise obstruction established is that unrefined genus-one modularity, integral nonnegative state counts, and a unique leading vacuum term, even for this whole formal tower, do not force Lin–Pei divisibility. The review does not promote the tower to an orbifold VOA construction, or assert positivity of Virasoro-primary multiplicities for every member of the tower.

## Computation check

The existing command `uv run research/lin-pei-divisibility/work/modular_check.py` passed during this review. It checks the constant-coefficient identity through exponent 120 and positive primary multiplicities through grade 120 for each \(1\leq n\leq120\). Those finite checks agree with, but are logically weaker than, the proofs above.
