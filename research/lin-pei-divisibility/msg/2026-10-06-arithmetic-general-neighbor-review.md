# General even neighbor reduction

This independently verifies the strengthened [neighbor-coefficient proposal](root-higher-rank-neighbor-coefficient-2026-10-06.md) and supplies its actual lattice construction for the entire even fixed-form, fourth-defect-one branch. It removes the total neighbor coefficient. It does not prove cancellation in the remaining complement.

## Universal coefficient

Let \(m\in\mathbb Z_{\ge1}\), let \(s\) be an integer with \(0\le s<3m\), and let \(T\) be any positive definite even unimodular lattice of rank \(24m+8s\). Then

\[
\boxed{
\operatorname{CT}\left[
\eta(\tau)^{-24m}\bigl(\Theta_T(\tau/2)-1\bigr)
\right]\in16\mathbb Z.
}
\tag{1}
\]

Replacing \(\tau\) by \(2\tau\) does not change the constant coefficient, so it suffices to consider \((\Theta_T-1)\Delta(2\tau)^{-m}\).

The integral triangular modular expansion is

\[
\Theta_T=
E_4^{3m+s}+
\sum_{i=1}^{d}a_i E_4^{3m+s-3i}\Delta^i,
\qquad
d=m+\lfloor s/3\rfloor\le2m-1.
\tag{2}
\]

Each \(a_i\) is even. Indeed nonzero lattice vectors occur in antipodal pairs, \(E_4\equiv1\pmod2\), and the leading coefficient of \(E_4^{3m+s-3i}\Delta^i\) at degree \(i\) is one. Induction on the degree proves the assertion without a denominator.

Modulo sixteen, \(E_4\) may be replaced by one and \(E_4^{3m+s}-1\) vanishes. For integers \(a\ge1\), the elementary binomial congruence

\[
(1-x)^{2^a}\equiv(1-x^2)^{2^{a-1}}\pmod{2^a}
\]

implies, for \(\phi(q)=\prod_{\ell\ge1}(1-q^\ell)\),

\[
\phi(q)^{24}\equiv\phi(q^2)^{12}\pmod8,
\qquad
\Delta(\tau)^2\equiv\Delta(2\tau)\pmod{16}.
\tag{3}
\]

If \(i\) is odd, \(\Delta^i=q^i\phi(q)^{24i}\) has only odd exponents modulo eight. Since \(\Delta(2\tau)^{-m}\) has only even exponents, their product has zero constant modulo eight. The even factor \(a_i\) supplies the additional factor two.

If \(i=2j\), then \(j<m\) by (2), and (3) identifies the relevant constant modulo sixteen with that of \(\Delta(2\tau)^{j-m}\). Put \(k=m-j>0\). This constant is

\[
b_k=[q^k]\phi(q)^{-24k}\in24\mathbb Z.
\]

To see the divisor directly, write \(\phi(q)^{-24k}=\sum_{\ell\ge0}b_\ell q^\ell\), with the parameter \(k\) fixed. Logarithmic differentiation at degree \(k\) gives

\[
k b_k=24k\sum_{\ell=1}^{k}\sigma_1(\ell)b_{k-\ell},
\]

so \(b_k=24\sum_{\ell=1}^{k}\sigma_1(\ell)b_{k-\ell}\). This is an exact integer equality. Multiplication by the even \(a_i\) is divisible by sixteen. All terms in (2) therefore satisfy (1).

The strict bound \(s<3m\) is used at one precise point: it excludes a term \(i=2m\), whose transformed constant would be one instead of a negative power of \(\Delta\).

## Actual involution rank

Retain the hypotheses and notation of the [ordinary even residue](../work/order-eight-even-fourth-residue.md). In particular

\[
\operatorname{rank}P=2r,\qquad
\operatorname{rank}J=24m,\qquad
8\mid r,\qquad
m>0\text{ odd},\qquad
r\le12m.
\]

The involution \(\sigma\) on the even unimodular lattice \(P=P_F\) has primitive eigensublattices \(P^+,P^-\), each of rank \(r\) and each equal to \(\sqrt2\) times a unimodular lattice. The full unimodular graph gives

\[
\pi_\pm P=(P^\pm)^*.
\]

Consequently

\[
(1\pm\sigma)P=2(P^\pm)^*=P^\pm.
\tag{4}
\]

Since \(P^\pm\) is primitive in \(P\), one has \(P^\pm\cap2P=2P^\pm\). Reducing (4) modulo two shows

\[
\boxed{\operatorname{rank}(1+\bar\sigma\mid P/2P)=r.}
\tag{5}
\]

This is a statement about the actual integral involution, not an assumption that its reduction is a direct sum of exchanges.

## Actual maximal singular space

The [actual finite coupling](2026-10-06-even-fourth-finite-coupling.md) gives

\[
J/2J=H\perp E,\qquad
f:P/2P\xrightarrow{\sim}E,
\qquad f\bar\sigma=\bar\iota f.
\]

The map \(1+\iota\) on \(J\) has determinant \(2^{12m}\); its Smith factors are one or two because \((1+\iota)(1-\iota)=2\). Hence \(N=1+\bar\iota\) has rank \(12m\) on \(J/2J\). Its rank on \(E\) is \(r\) by (5), so

\[
\operatorname{rank}(N|_H)=12m-r=\frac12\dim H.
\]

Moreover \(N^2=0\), and \(q(Nv)=b(v,\bar\iota v)=0\), using \(B(y,\iota y)=0\). Thus

\[
\Lambda=NH\subset H
\]

is an actual maximal totally singular subspace, fixed pointwise by \(\bar\iota\).

Define

\[
T=\frac1{\sqrt2}\left\{(x,y)\in P\perp J:
\bar y=f(\bar x)+h,\ h\in\Lambda\right\}.
\tag{6}
\]

The code \(\operatorname{graph}(f)\perp\Lambda\) is totally singular and has dimension
\(2r+(12m-r)=12m+r\), half the dimension of \((P\perp J)/2(P\perp J)\). Therefore (6) is an actual positive definite even unimodular lattice of rank \(24m+2r\). The original action \(\sigma\perp\iota\) preserves it. Its \(h=0\) sublattice is exactly

\[
R=\sqrt2Q^*.
\tag{7}
\]

Put \(s=r/4\). This is an even integer, while \(3m\) is odd. The inequality \(r\le12m\) therefore gives \(s<3m\), so (1) applies to this actual \(T\) in every allowed parameter.

## Remaining complement

Let \(\Theta_{T\setminus R}=\Theta_T-\Theta_R\). Since
\(\Theta_R(\tau/2)=\Theta_{Q^*}(\tau)\), equation (1) gives

\[
\begin{aligned}
&\operatorname{CT}\left[
\eta^{-24m}(\Theta_{Q^*}-\Theta_J)
\right]\\
&\qquad\equiv-
\operatorname{CT}\left[
\eta^{-24m}
\bigl(\Theta_{T\setminus R}(\tau/2)+\Theta_J-1\bigr)
\right]\pmod{16}.
\end{aligned}
\tag{8}
\]

Together with the [dual-theta identity](2026-10-06-arithmetic-even-dual-theta-gate.md), this is an actual neighbor reduction of the entire even branch. The remaining statement is sixteen-divisibility of the constant on the right. All its lattices, cosets, and actions have been constructed from the original coupling; this does not establish that divisor.

For \(m=1,r=8\), the [rank-seventy-two theorem](../work/order-eight-even-rank72.md) proves exactly the required complement identity using the Niemeier coset formulas. Those low-rank formulas have not been asserted for a general rank-\(24m\) lattice \(J\).

The [independent dyadic derivation](2026-10-06-dyadic-higher-rank-neighbor-review.md) and its separate coefficient reviewer pass the strengthened coefficient lemma and actual construction. Lacia freshly read that entire saved derivation and the present complete note, including all parameter restrictions and the complement sign. The dyadic reviewer then independently read this complete saved note and passed every assertion (1)–(8), including the actual integral construction and the final complement sign. Mathematical and saved-file status: **PASS**.
