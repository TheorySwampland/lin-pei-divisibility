# Construction route

This note separates closure theorems for characters from the existence of the corresponding strongly rational holomorphic VOA. The required divisor at central charge \(24m\) is \(d(m)=12/\gcd(12,m)\). The observations below do not prove the conjecture for a VOA outside the stated construction families.

## Constant-term congruence

Write \(j=E_4^3/\Delta\), \(\Delta=q\prod_{s\geq1}(1-q^s)^{24}\), and \(\operatorname{CT}\) for the coefficient of \(q^0\). For every integer \(r>0\),

\[
\operatorname{CT}j^r\equiv0\pmod {24}.
\]

Here is an elementary proof that does not use a VOA–TMF correspondence. Since \(E_4\equiv1\pmod {24}\), this constant term is congruent modulo 24 to \([q^r]F_r(q)\), where \(F_r=\prod_{s\geq1}(1-q^s)^{-24r}=\sum_{t\geq0}a_tq^t\). Its logarithmic derivative gives

\[
t a_t=24r\sum_{s=1}^t\sigma_1(s)a_{t-s}.
\]

At \(t=r\), cancellation of the nonzero integer \(r\) proves \(24\mid a_r\). Consequently,

\[
\operatorname{CT}P(j)\equiv P(0)\pmod {24}
\qquad(P\in\mathbb Z[X]).
\tag{1}
\]

This agrees with the conclusion drawn from Borcherds's lattice theorem in [Lin–Pei, §3.1](https://arxiv.org/abs/2112.10724). The argument is included because the full strength of (1), including signed polynomials, is useful for the closure statements.

## Tensor product

Let \(V_i\) be strongly rational holomorphic VOAs of central charge \(8k_i\), with nonnegative integers \(k_i\). Write \(k_i=3s_i+r_i\), \(r_i\in\{0,1,2\}\), and set \(A=E_4/\eta^8\), so \(A^3=j\). Their characters have the form

\[
\chi_{V_i}=A^{r_i}P_i(j),\qquad P_i\in\mathbb Z[X].
\tag{2}
\]

To see this precisely, modularity makes \(\eta^{8k_i}\chi_{V_i}\) a holomorphic scalar modular form of weight \(4k_i\). In the ring \(\mathbb C[E_4,E_6]\), every weight-\(4k_i\) monomial has an even exponent of \(E_6\); replacing \(E_6^2\) by \(E_4^3-1728\Delta\) leaves a linear combination of \(E_4^{k_i-3t}\Delta^t\). Division by \(\eta^{8k_i}\) proves (2) over \(\mathbb C\). The series \(A^{r_i}j^t\) have integral coefficients and distinct monic leading terms, so successively subtracting leading terms proves that \(P_i\) has integral coefficients. The modularity input and the fact that the central charge is a multiple of 8 are standard for this precise VOA class; see [Dong–Mason](https://arxiv.org/abs/math/0203005).

Suppose \(\sum_i k_i=3n\). If at least one \(r_i\) is nonzero, then \(\sum_i r_i=3a\) for some \(a>0\), and

\[
\chi_{\bigotimes_iV_i}=j^a\prod_iP_i(j).
\]

Equation (1) proves the stronger result

\[
24\mid\dim\left(\bigotimes_iV_i\right)_n.
\tag{3}
\]

No Lin–Pei hypothesis is needed for the factors in (3). Thus a tensor product with total central charge divisible by 24 and at least one holomorphic factor whose central charge is not divisible by 24 cannot be a counterexample.

Any zero-central-charge factor has constant character one by modularity and can be discarded. If all remaining factor charges are \(24n_i\) with \(n_i>0\), (1) instead gives

\[
\operatorname{CT}\prod_i\chi_{V_i}\equiv\prod_i\operatorname{CT}\chi_{V_i}\pmod {24}.
\]

If each factor satisfies the conjecture, so does the product: for \(p=2,3\), the inequality

\[
\max(0,v_p(12)-v_p(m+n))
\leq\max(0,v_p(12)-v_p(m))+\max(0,v_p(12)-v_p(n))
\]

proves \(d(m+n)\mid d(m)d(n)\). These constructions therefore move the unresolved problem toward factors whose central charge is itself divisible by 24.

## Symmetric orbifold

The following is an arithmetic statement for every \(f\in\mathbb Z[j]\), without any assumption that \(f\) is a VOA character. Use the weight-zero Hecke operator

\[
T_r f(\tau)=\frac1r\sum_{ad=r}\sum_{b=0}^{d-1}f\!\left(\frac{a\tau+b}{d}\right),
\]

and define the DMVV series

\[
G_f(p,\tau)=\exp\!\left(\sum_{r\geq1}p^rT_rf(\tau)\right)
=1+\sum_{k\geq1}G_{f,k}(\tau)p^k.
\tag{4}
\]

If \(f(q)=\sum_{s\in\mathbb Z}c(s)q^s\), then its equivalent product expression is

\[
G_f=\prod_{r\geq1,\ s\in\mathbb Z}(1-p^rq^s)^{-c(rs)}.
\tag{5}
\]

For each fixed power of \(p\), (5) is an integral Laurent series in \(q\) with a finite principal part. Equation (4) makes its coefficient a weight-zero modular function, holomorphic on the upper half-plane. Therefore \(G_{f,k}\in\mathbb Z[j]\); the final integrality follows by monic triangular elimination of its principal part. The equivalence of (4) and (5), and the interpretation as a symmetric orbifold partition function, are reviewed in [Lin, §2 and §3](https://arxiv.org/abs/2207.14076).

**Theorem.** Set \(D=\gcd(24,\operatorname{CT}f)\), where \(\gcd(24,0)=24\). Then for every \(k\geq1\),

\[
\frac{D}{\gcd(D,k)}\mid\operatorname{CT}G_{f,k}.
\tag{6}
\]

**Proof.** Put \(A_r=rT_rf\). The sum over \(b\) removes fractional powers and shows directly that \(A_r\in\mathbb Z[j]\), with

\[
\operatorname{CT}A_r=\sigma_1(r)\operatorname{CT}f.
\]

Write \(G_{f,k}=P_k(j)\) and \(A_r=Q_r(j)\). Equation (1) gives \(Q_r(0)\equiv0\pmod D\). Apply the ring homomorphism \(\mathbb Z[j]\to\mathbb Z\), \(j\mapsto0\), coefficientwise to the logarithmic derivative of (4):

\[
\frac{d}{dp}\left(1+\sum_{k\geq1}P_k(0)p^k\right)
=\left(1+\sum_{k\geq1}P_k(0)p^k\right)\sum_{r\geq1}Q_r(0)p^{r-1}.
\]

Thus \(D\mid kP_k(0)\). Since \(D\mid24\), another use of (1) proves \(D\mid k\operatorname{CT}G_{f,k}\), which is (6). This proof uses evaluation of a polynomial at zero, not the false assertion that an unrestricted Laurent-series constant-term map is multiplicative. ∎

**Corollary.** If a strongly rational holomorphic seed of central charge \(24m\) satisfies Lin–Pei and a strongly rational holomorphic orbifold of its \(k\)-fold tensor product has the DMVV character (4), then the orbifold satisfies Lin–Pei at central charge \(24mk\). Indeed, take \(d(m)\) in place of \(D\) in the proof and use

\[
\frac{d(m)}{\gcd(d(m),k)}=d(mk).
\]

For a lattice seed of central charge \(24m\), the stronger constant-term divisibility \(24\mid\operatorname{CT}f\) yields \(24/\gcd(24,k)\) in (6), independent of \(m\). The theorem covers arithmetic DMVV operations applied repeatedly to any already established seed in \(\mathbb Z[j]\). It does not construct the associated VOA, prove anomaly cancellation, or replace the fixed-point VOA by a holomorphic extension without justification.

## Cyclic permutation orbifold

Let \(f\in\mathbb Z[j]\), and let a cyclic group of order \(N\) act regularly on \(N\) tensor factors with the ordinary permutation-orbifold sum without discrete torsion. For a commuting pair in this cyclic group, let \(d\) be the number of orbits of its generated subgroup. All \(d\) orbit factors have the same covering modulus, so the constant term of that pair's contribution is \(\operatorname{CT}(f^d)\). There are \(J_2(N/d)\) pairs for this value of \(d\), where \(J_2(s)=s^2\prod_{p\mid s}(1-p^{-2})\). Hence the constant term of the resulting character is

\[
B_N=\frac1N\sum_{d\mid N}J_2(N/d)\operatorname{CT}(f^d).
\tag{7}
\]

If the character is integral, then

\[
\frac{D}{\gcd(D,N)}\mid B_N,
\qquad D=\gcd(24,\operatorname{CT}f).
\tag{8}
\]

Indeed, (1) implies \(\operatorname{CT}(f^d)\equiv(\operatorname{CT}f)^d\equiv0\pmod D\). Thus \(D\mid NB_N\), which is equivalent to (8) for integral \(B_N\). This again gives Lin–Pei preservation for an actual holomorphic cyclic permutation orbifold satisfying the stated character formula. The formula requires the orbifold extension with its twisted sectors; the fixed-point subalgebra alone is generally not holomorphic.

## Excluded shortcut

* Arbitrary conformal-vector changes on a fixed simple vertex algebra cannot create a new example while preserving the target CFT-type and self-contragredient hypotheses. Moriwaki's transitivity theorem makes the resulting VOAs isomorphic. A direct unimodular-lattice shift also fails CFT type unless the shift is zero. The exact theorem match and elementary computation are recorded in [conformal-shift.md](conformal-shift.md).
* A formal invariant polynomial in Ising characters, even with nonnegative integral coefficients and vacuum multiplicity one, need not be the decomposition of a framed VOA. The stronger code and module extension conditions must be checked. See [framed-route.md](framed-route.md) for an explicit obstruction to an overly weak invariant-theory argument.
* There is no proof here that an arbitrary finite-group orbifold preserves the divisibility, nor that every strongly rational holomorphic VOA belongs to the closure of the known families under these operations.

## Finite verification

[construction_check.py](construction_check.py) computes the symmetric coefficients by the exact recurrence \(kG_{f,k}=\sum_{r=1}^k(rT_rf)G_{f,k-r}\), using Laurent coefficients directly rather than polynomial evaluation at zero. It separately computes the cyclic constant term from (7). Running `uv run research/lin-pei-divisibility/work/construction_check.py` checks (6) and (8) for the 21 seeds \(j^m+b\), \(1\leq m\leq3\), \(b\in\{0,1,4,6,12,24,-744\}\), through \(k=8\). All checks passed on 2026-09-29. The Monster symmetric constant terms begin \(1,0,196884,42987520\), agreeing with the inverse-derivative formula in Lin's paper. These finite checks support the implementation; the all-order assertions rest on the proofs above.

The independent `audit_closure` agent checked the all-order proofs and the Laurent-series truncation bounds on 2026-09-29. It found no mathematical error and recommended making the rank-\(24m\) restriction for lattice seeds and the absence of discrete torsion explicit; those qualifications are included above.
