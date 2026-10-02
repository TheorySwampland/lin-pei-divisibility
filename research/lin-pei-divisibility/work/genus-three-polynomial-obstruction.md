# Polynomial arithmetic in the first genus-three coefficient box

Status: the [linear first-box obstruction](genus-three-box-one-obstruction.md) extends to arbitrary polynomial statistics. Universal integrality at even one prime forces all dependence on the two current contractions to disappear. Two independent whole-note reviews passed.

## Polynomial theorem

Use the actual strongly rational holomorphic VOAs of charge \(c=24n>0\), their unique normalized genus-three Siegel forms, and the invariants
\[
N=\dim V_1,\qquad D=N-c,\qquad
K_1=\operatorname{Tr}A,\qquad S=\tfrac12\operatorname{Tr}(A^2)
\]
from the first-box note. Fix a prime \(p\), put \(R=\mathbb Z_{(p)}\), and let
\[
P\in R[N,c,K_1,S].
\]
Then
\[
\boxed{
P(N_V,c_V,K_{1,V},S_V)\in R\text{ for every such actual }V
\quad\Longleftrightarrow\quad
P\in R[N,c].
}
\tag{1}
\]
The same equivalence holds with \(R=\mathbb Z\) and ordinary integer integrality.

Every polynomial statistic in the seven first-box coefficients, with coefficients in \(R[N,c]\), reduces to a polynomial of the stated form. Conversely, those coefficients recover
\[
K_1=a_A+6D,\qquad S=a_3+6K_1-24D.
\tag{2}
\]
Thus (1) describes the full algebra of universally integral polynomial statistics in that box, including nonlinear combinations. If the statistic's coefficients are constants in \(R\), its universally integral values are exactly \(R[D]\).

## Two permutation lengths

Choose an integer \(r\ge2\) prime to \(p\). Use the actual cyclic-orbifold factors \(B_{\ell,m}\) from the [genus-two family](genus-two-box-one-obstruction.md#actual-family), and form
\[
V_{\ell,t,m,k}
=B_{\ell,m}\otimes B_{t,rm}\otimes(V^\natural)^{\otimes k},
\qquad \ell,t\ge1,\quad m\ge2,\quad k\ge0.
\]
Tensor additivity gives
\[
\begin{aligned}
N&=36(\ell+t),& c&=24\bigl(m(\ell+rt)+k\bigr),\\
K_1&=x/m,& x&=36(\ell+t/r),\\
S&=y/m^2,& y&=18(\ell+t/r^2).
\end{aligned}
\tag{3}
\]
All these VOAs and their genus-three forms exist by the previously proved constructions and [descent lemma](genus-three-siegel-descent.md). The parameters \(\ell,t,k\) vary independently.

Suppose \(P\) has positive degree for the weight assignment
\[
\operatorname{wt}K_1=1,\qquad \operatorname{wt}S=2,
\qquad \operatorname{wt}N=\operatorname{wt}c=0.
\]
Let \(d>0\) be its largest weight and \(F_d\ne0\) its part of weight \(d\). Fix \(\ell,t,k\), set \(m=p^a\), and let \(a\to\infty\), so \(m\to0\) in \(\mathbb Q_p\). Universal integrality implies
\[
m^dP(N,c,x/m,y/m^2)\longrightarrow0.
\]
Since \(c\to24k\), every term of weight less than \(d\) tends to zero, whereas the terms of weight \(d\) tend to \(F_d(N,24k,x,y)\). Hence
\[
F_d\bigl(36(\ell+t),24k,36(\ell+t/r),18(\ell+t/r^2)\bigr)=0
\tag{4}
\]
for all \(\ell,t\ge1,k\ge0\).

The linear change \((\ell,t)\mapsto(N,x)\) has nonzero determinant \(36^2(1/r-1)\), and
\[
y=\alpha x+\beta N,
\qquad \alpha=\frac{r+1}{2r}\ne0,
\qquad \beta=-\frac1{2r}.
\tag{5}
\]
The independent integer grid is Zariski dense over \(\mathbb Q_p\); the nonzero scaling \(k\mapsto24k\) and this invertible linear change preserve that property. Equation (4) therefore implies the polynomial identity
\[
F_d(N,c,x,\alpha x+\beta N)=0.
\tag{6}
\]
This density argument uses invertibility over \(\mathbb Q_p\), not invertibility modulo \(p\).

Write
\[
F_d(N,c,x,y)
=\sum_{j=0}^{\lfloor d/2\rfloor}
A_j(N,c)x^{d-2j}y^j.
\tag{7}
\]
After substitution (5), the term indexed by \(j\) has highest \(x\)-degree \(d-j\), with leading coefficient \(\alpha^jA_j(N,c)\). These degrees are distinct. Comparing the largest degree in (6) first forces \(A_0=0\); then the next forces \(A_1=0\), and so on. Only \(\alpha\ne0\) in \(\mathbb Q_p\) is needed, so this step also applies at two and three. All \(A_j\) vanish, contradicting \(F_d\ne0\).

Consequently \(P\) has weight zero and belongs to \(R[N,c]\). Its values are then automatically in \(R\), proving (1). For integer coefficients, apply the local necessity at any one prime; the converse is immediate. Finally, each of the seven coefficient formulas lies in \(R[D,K_1,S]\), so constant-coefficient statistics satisfying (1) reduce precisely to \(R[D]\), proving the last assertion after (2).

## Scope

This strengthens the earlier linear theorem without using larger Fourier indices. It also covers nonlinear polynomial statistics built only from the genus-two boundary box. It concerns fixed polynomials required to be integral across all positive charges. It does not address rational or other nonpolynomial statistics, a theorem at one fixed charge, or larger boxes. The separate fixed-charge multiplier bound remains restricted to its two individual coefficients. No new arithmetic input for the critical Lin–Pei coefficient follows from this obstruction.

## Review

Two independent reviewers passed the entire saved note, including the actual tensor family, the highest-weight limit, density with \(N,c\)-dependent coefficients, injectivity in (6)–(7), both small primes, the polynomial algebra generated by the box, the constant-coefficient algebra \(R[D]\), and the genus-two specialization. Their separate focused checks also passed. One wording clarification makes explicit that it is \(m\), not the exponent \(a\), that tends to zero in \(\mathbb Q_p\).
