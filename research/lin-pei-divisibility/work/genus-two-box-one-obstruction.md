# Universal arithmetic in the first genus-two coefficient box

Status: every universally integral linear combination of normalized genus-two Fourier coefficients with diagonal indices at most one, using weights in \(\mathbb Z[N,c]\), depends only on the elliptic data \(N=\dim V_1\) and the central charge \(c\). The same conclusion holds for universal integrality at any single fixed prime \(p\), allowing weights in \(\mathbb Z_{(p)}[N,c]\). An actual family of cyclic extensions forces the coefficient of the current contraction to vanish identically. This classifies the possible integral combinations in this box; it does not address larger boxes or a theorem restricted to one central charge. Independent whole-note review passed.

## Coefficient reduction

Let \(V\) range over strongly rational holomorphic VOAs of charge \(c=24n>0\). Use the Heisenberg-normalized genus-two form \(F_V\) of the [actual nonintegrality theorem](genus-two-nonintegrality.md), and put
\[
N=\dim V_1,\qquad D=N-c,\qquad
C=\sum_a\operatorname{Tr}_{V_1}\bigl((u_a)_0(u^a)_0\bigr),
\]
where the bases are dual for \(\kappa(a,b)\mathbf1=a_1b\). Consider all positive-semidefinite half-integral indices
\[
T=\begin{pmatrix}a&b/2\\b/2&d\end{pmatrix},
\qquad a,d\in\{0,1\},\quad b\in\mathbb Z.
\tag{1}
\]
After identifying equal Fourier coefficients under \(\mathrm{GL}_2(\mathbb Z)\), this box has four coefficients:
\[
a_0=1,\qquad a_1=D,\qquad
a_A=C-6D,\qquad a_B=D^2+10D-2C.
\tag{2}
\]
Here \(a_1\) is the rank-one coefficient, \(a_A\) has index \(\left(\begin{smallmatrix}1&1/2\\1/2&1\end{smallmatrix}\right)\), and \(a_B\) has index \(I_2\). Indeed, the current-mode and period-map calculation in that note gives
\[
[q_1q_2]F_V=D^2+D(u^2-2u)+Cu,
\qquad u=r+r^{-1}-2.
\]
Its coefficients at \(r^{\pm2},r^{\pm1},r^0\) are respectively \(D,C-6D,D^2+10D-2C\). The rank-one boundary gives the remaining occurrences of \(D\). In particular,
\[
a_B+2a_A+2a_1=D^2,
\tag{3}
\]
which is the coefficient of \(q_1q_2\) in the elliptic diagonal restriction.

Choose fixed polynomials \(\alpha_0,\alpha_1,\alpha_A,\alpha_B\in\mathbb Z[N,c]\). Any polynomial-weighted linear combination of the box (1) reduces to
\[
\begin{aligned}
\mathcal L(V)&=\alpha_0a_0+\alpha_1a_1+\alpha_Aa_A+\alpha_Ba_B\\
&=Q(N,c)+P(N,c)C,\\
P&=\alpha_A-2\alpha_B,\\
Q&=\alpha_0+\alpha_BD^2+(\alpha_1-6\alpha_A+10\alpha_B)D.
\end{aligned}
\tag{4}
\]

**Theorem.** The value \(\mathcal L(V)\) is an integer for every VOA in the stated class if and only if \(P\) is the zero polynomial. Thus every such universal integral combination reduces to an integer polynomial in the elliptic data. For constant weights, the condition is precisely \(\alpha_A=2\alpha_B\), and the resulting expressions are integer combinations of \(1,D,D^2\).

## Actual family

Use the actual charge-24 seed \(U\) from the [nonintegrality construction](genus-two-nonintegrality.md):
\[
U_1=A_{1,4}^{12},\qquad \dim U_1=36,\qquad C_U=36.
\]
For integers \(\ell\ge1\) and \(m\ge2\), let \(g\) cyclically permute the \(m\) copies of \(U^{\otimes\ell}\), and set
\[
B_{\ell,m}=\bigl((U^{\otimes\ell})^{\otimes m}\bigr)^{\operatorname{orb}(\langle g\rangle)}.
\tag{5}
\]
This is an actual strongly rational holomorphic extension. To check the extension hypotheses explicitly, the [permutation-twisted energy formula](https://arxiv.org/html/math/9803118#S3) gives, for \(1\le i<m\) and \(d=\gcd(i,m)\),
\[
\rho_i=\ell\left(m-\frac{d^2}{m}\right)
\ge\frac{3\ell m}{4}>1,
\qquad
m^2\rho_1=\ell m(m^2-1)\equiv0\pmod m.
\tag{6}
\]
The vacuum is fixed, so nontrivial untwisted eigenspaces also have positive weight. The [type-zero cyclic extension theorem](https://arxiv.org/html/1507.08142#S5) applies, as in the seed construction. No selected twisted sector contributes at weight one. The fixed currents are the diagonal copy of \((U^{\otimes\ell})_1\), with their levels multiplied by \(m\). Consequently
\[
c(B_{\ell,m})=24\ell m,\qquad
(B_{\ell,m})_1=A_{1,4m}^{12\ell},\qquad
C_{B_{\ell,m}}=\frac{36\ell}{m}.
\tag{7}
\]
For any \(k\ge0\), tensor with \(k\) Moonshine factors, interpreting the zeroth tensor power as the vacuum VOA:
\[
V_{\ell,m,k}=B_{\ell,m}\otimes(V^\natural)^{\otimes k}.
\]
Since \((V^\natural)_1=0\), these actual VOAs have
\[
N=36\ell,\qquad c=24(\ell m+k),\qquad C=\frac{36\ell}{m}.
\tag{8}
\]

## Polynomial obstruction

Suppose \(\mathcal L(V)\) is universally integral. Since \(Q(N,c)\) is already an integer on every actual VOA, evaluating (4) on (8) gives
\[
m\mid36\ell\,P\bigl(36\ell,24(\ell m+k)\bigr).
\]
Polynomial evaluation modulo \(m\) then gives
\[
m\mid36\ell\,P(36\ell,24k)
\qquad\text{for every }m\ge2.
\tag{9}
\]
Fix \(\ell\ge1\) and \(k\ge0\). The integer on the right of (9) is independent of \(m\), so divisibility by every \(m\) forces \(P(36\ell,24k)=0\). Varying \(k\) shows that \(P(36\ell,Y)\) is the zero polynomial. Varying \(\ell\) then shows that every coefficient of \(P(X,Y)\), viewed as a polynomial in \(Y\), vanishes identically in \(X\). Thus \(P=0\). Conversely, \(P=0\) makes (4) an integer polynomial in the integer data \(N,c\), proving the theorem.

**Prime-local corollary.** Fix any prime \(p\), and allow the weights in (4) to belong to \(\mathbb Z_{(p)}[N,c]\). Then \(\mathcal L(V)\in\mathbb Z_{(p)}\) for every actual VOA in the stated class if and only if \(P=0\).

Indeed, take \(m=p^a\) for every \(a\ge1\). Since \(Q\) is already \(p\)-integral, equation (8) forces
\[
36\ell\,P\bigl(36\ell,24(\ell p^a+k)\bigr)\in p^a\mathbb Z_{(p)}.
\]
Polynomial evaluation in \(\mathbb Z_{(p)}\) shows that this expression differs from \(36\ell P(36\ell,24k)\) by an element of \(p^a\mathbb Z_{(p)}\). Holding \(\ell,k\) fixed and varying \(a\) therefore places \(36\ell P(36\ell,24k)\) in \(\bigcap_{a\ge1}p^a\mathbb Z_{(p)}=\{0\}\). The same infinite-grid argument proves \(P=0\). The converse follows from (4). In particular, the obstruction already applies to either of the two primes relevant to Lin–Pei separately.

There is also a necessary denominator cost at fixed charge. Let \(f(n)\in\mathbb Z\) be a multiplier such that \(f(n)a_A(F_V)\) is integral for every actual VOA of charge \(24n\). For each \(2\le m\le n\), the example \(B_{1,m}\otimes(V^\natural)^{\otimes(n-m)}\) has \(C=36/m\). Hence
\[
\frac{L_n}{\gcd(L_n,36)}\mid f(n),
\qquad L_n=\operatorname{lcm}(1,\ldots,n).
\tag{10}
\]
This follows prime by prime by taking the least common multiple of \(m/\gcd(m,36)\). For \(n\ge16\), (10) forces \(4\mid f(n)\); for \(n\ge27\), it forces \(12\mid f(n)\). Thus clearing this individual coefficient universally can introduce all the primes and powers needed by the Lin–Pei target.

## Scope

The theorem and its local corollary concern fixed linear combinations supported in (1), with weights polynomial in \(N,c\) over the stated coefficient ring, required to be integral across all positive charges \(24n\). The actual family (8) is sufficient to force the conclusion. No full Fourier-integrality premise is used. The result does not exclude useful combinations involving larger Fourier indices, positive-rank genus-three data, weights outside the stated polynomial rings, or additional hypotheses at a fixed central charge. It supplies an obstruction to a proposed arithmetic input, not a proof or counterexample to Lin–Pei.
