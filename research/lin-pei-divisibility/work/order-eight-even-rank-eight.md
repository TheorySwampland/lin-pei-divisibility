# Even defect one with fixed rank eight

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this result, and the Markdown style skill is applied. This note closes the fixed-rank-eight case of the [ordinary even-defect-one residue](order-eight-even-fourth-residue.md) in every allowed rank. Its new input is a congruence at the opposite cusp that retains the actual fourvolution on the lattice of fourth-root momenta.

## Result

Let \(L,\nu,g\) satisfy the hypotheses of the [ordinary-lattice residue theorem](order-eight-even-fourth-residue.md), and assume \(r=\operatorname{rank}L^\nu=8\). Thus \(L\) is positive definite even unimodular of rank \(24n\), \(n\) is odd, \(g\) has actual order eight and type zero, the fixed and negative lattices have full bilinear content eight, the second glue excess is zero, the fourth-twisted defect is one, and \(L^\nu/\sqrt8\) is even. Then

\[
\boxed{12\mid\dim\left(V_L^{\operatorname{orb}(g)}\right)_n.}
\tag{1}
\]

Here \(m=n-2\) is a positive odd integer. The proof establishes its lattice-theoretic cusp lemma for every positive integer \(m\). It uses a decomposition of \(J/2J\), not a decomposition of the positive definite lattice \(J\).

## Actual finite coupling

Retain the lattices

\[
F=L^{\nu^2}=2P_F,\qquad Q=L^{\nu^4},\qquad
A=L\cap\ker(\nu^2+1),\qquad J=A+2A^*.
\]

The residue theorem proves that \(J\) is even unimodular of rank \(24m\). Its isometry \(\iota=\nu|_J\) satisfies \(\iota^2=-1\). Write \(P=P_F\) in this note, and let \(\sigma\) be its induced involution. The [rank-sixteen classification and exchange proof](../msg/2026-10-06-rank16-swap-review.md) applies independently of \(m\), giving

\[
P=E_8\perp E_8,\qquad \sigma(x_1,x_2)=(x_2,x_1)
\]

after a lattice isometry. In particular, this is an actual decomposition of \(P\). The [finite-coupling theorem](../msg/2026-10-06-even-fourth-finite-coupling.md) supplies an equivariant quadratic isometry

\[
f:P/2P\longrightarrow E=E_1\perp E_2\subset J/2J,
\qquad J/2J=E_1\perp E_2\perp H,
\tag{2}
\]

where each \(E_i\) has plus type and dimension eight, and \(\bar\iota\) exchanges them. For any even lattice, its reduction modulo two has quadratic form \(q(\bar y)=y^2/2\bmod2\). The actual dual is

\[
Q^*=\left\{(x/2,y/2):x\in P,\ y\in J,\ \bar y=f(\bar x)\right\}.
\tag{3}
\]

The [dual-theta identity](../msg/2026-10-06-arithmetic-even-dual-theta-gate.md), including the proved completed-companion transfer, reduces (1) to

\[
\mathcal D:=\operatorname{CT}\left[
\eta(\tau)^{-24m}\bigl(\Theta_{Q^*}(\tau)-\Theta_J(\tau)\bigr)
\right]\equiv0\pmod{16}.
\tag{4}
\]

The factor three needed in the ordinary-lattice residue is already supplied by ordinary lattice divisibility.

## Full coset theta series

Put \(q=e^{2\pi i\tau}\), and use the weight-two forms from the [coset modularity calculation](niemeier-coset-parity.md):

\[
B(\tau)=\frac{\vartheta_2(2\tau)^4}{16}
=q+4q^3+\cdots,
\qquad C(\tau)=\vartheta_3(2\tau)^4-8B(\tau)
=1+24q^2+\cdots.
\]

For \(a\in E_8/2E_8\), let \(\theta_a\) be the theta series of \(a+2E_8\). These have weight four on \(\Gamma_0(4)\), with basis \(C^2,CB,B^2\). Parity and the zero constant coefficient leave only \(CB\) for an anisotropic class and \(B^2\) for a nonzero singular class. Their opposite-cusp constants are respectively \(2^{-9}\) and \(2^{-12}\), whereas each rank-eight coset has Poisson constant \(2^{-8}\). Consequently the following are exact identities of full series:

\[
\theta_a(\tau)=
\begin{cases}
E_4(4\tau),&a=0,\\
2C(\tau)B(\tau),&q(a)=1,\\
16B(\tau)^2,&a\ne0,\ q(a)=0.
\end{cases}
\tag{5}
\]

Define

\[
\mathcal A(\tau)=C(\tau)B(\tau),\qquad
\vartheta_{J,a}(\tau)=\sum_{y\in a+2J}q^{y^2/2},\qquad
\mathcal F(\tau)=\sum_{\substack{a\in E_1\\q(a)=1}}
\vartheta_{J,a}(\tau).
\]

The exact half-graph formula (3) and (5) give

\[
\boxed{\Theta_{Q^*}(\tau)-\Theta_J(\tau)
\equiv4\mathcal A(\tau/4)\mathcal F(\tau/4)\pmod{16}.}
\tag{6}
\]

Indeed, the zero-zero term is \(E_4(\tau)^2\Theta_J(\tau)\), congruent to \(\Theta_J\) modulo sixteen. The two single-anisotropic families have equal theta sums under \(\iota\), and together give \(4\mathcal A(\tau/4)E_4(\tau)\mathcal F(\tau/4)\). One may remove \(E_4\) modulo sixteen. The double-anisotropic family has prefactor \(4\mathcal A(\tau/4)^2\); its nonzero \(J\)-momenta form an \(\iota\)-stable set, so their theta coefficients are divisible by four. Every term containing a nonzero singular \(E_8\) class is already divisible by sixteen. These cases exhaust (3).

All these congruences hold in the common integral fractional-power series ring. No individual anisotropic \(J\)-coset is assumed to be \(\iota\)-stable.

## Critical coefficient

Put \(\beta=\mathcal F/2\). Antipodal pairing gives integral coefficients, and the anisotropic condition gives support on positive odd powers of \(q\). Coset modularity gives weight \(12m\) on \(\Gamma_0(4)\). The weight-\(12m\) basis \(C^{6m-j}B^j\), \(0\le j\le6m\), is integral and triangular in its leading powers of \(q\). Thus

\[
\beta=\sum_{\substack{1\le j\le6m-1\\j\text{ odd}}}
b_j C^{6m-j}B^j,\qquad b_j\in\mathbb Z.
\tag{7}
\]

Equation (6), followed by the constant-coefficient-preserving substitution \(\tau\mapsto4\tau\), gives

\[
\mathcal D\equiv
8\operatorname{CT}\bigl[\Delta(4\tau)^{-m}\mathcal A(\tau)\beta(\tau)\bigr]
\pmod{16}.
\tag{8}
\]

The integral series satisfy

\[
C\equiv1\pmod8,\qquad B\equiv\mathcal A\equiv\Delta\pmod2,
\qquad \Delta(4\tau)\equiv\Delta(\tau)^4\pmod2.
\]

Here \(C\equiv1\pmod8\) follows directly from the theta expression, and \(B=\eta(4\tau)^8/\eta(2\tau)^4\) together with Frobenius proves the congruence for \(B\). Therefore

\[
\mathcal D/8\equiv
\sum_{j\text{ odd}}b_j\operatorname{CT}\Delta^{j+1-4m}
\equiv b_{4m-1}\pmod2.
\tag{9}
\]

For the last equality, positive powers of \(\Delta\) have zero constant. If \(t>0\) and \(\varphi(q)=\prod_{\ell\ge1}(1-q^\ell)\), exact logarithmic differentiation at degree \(t\) gives

\[
\operatorname{CT}\Delta^{-t}
=[q^t]\varphi^{-24t}
=24\sum_{\ell=1}^t\sigma_1(\ell)
[q^{t-\ell}]\varphi^{-24t}\in24\mathbb Z.
\tag{10}
\]

Only exponent zero survives in (9). The index \(4m-1\) lies in the range of (7) for every \(m\ge1\).

## Actual opposite cusp

For \(y\in J\), define

\[
\chi_j(y)=(-1)^{q_{E_j}(\operatorname{pr}_{E_j}\bar y)}\quad(j=1,2),\qquad
\Theta_\chi(z)=\sum_{y\in J}\chi_1(y)e^{2\pi iz\,y^2/2}.
\]

Let \(\Theta_{\ker}(z)\) be the theta sum over those \(y\) with \(\operatorname{pr}_{E_1}\bar y=0\). The finite anisotropic Fourier sum on the plus eight-space is

\[
\sum_{\substack{a\in E_1\\q(a)=1}}(-1)^{b(a,v)}
=128\mathbf1_{\{\operatorname{pr}_{E_1}v=0\}}
-8(-1)^{q_{E_1}(\operatorname{pr}_{E_1}v)}.
\]

Coset Poisson summation has factor \(2^{-24m}\) and signature phase \((-i)^{12m}=1\). Including the one half in \(\beta\) gives the exact normalization

\[
\mathcal R(\tau):=2^{24m-2}(\beta|_{12m}S)(\tau)
=16\Theta_{\ker}(\tau/4)-\Theta_\chi(\tau/4).
\tag{11}
\]

Its constant coefficient is fifteen. Every nonzero vector of \(J\) has a free four-element orbit under \(\iota\). Since \(\iota\) exchanges \(E_1,E_2\), the signs on such an orbit consist of \(\chi_1\) and \(\chi_2\), each twice, so its contribution to \(\Theta_\chi\) is \(2(\chi_1+\chi_2)\in4\mathbb Z\). Hence, for \(q'=e^{2\pi i\tau/4}\),

\[
\boxed{\mathcal R\in15+4q'\mathbb Z[[q']].}
\tag{12}
\]

This uses the actual signed theta series of \(J\), which is additional information beyond the scalar modular data in the original residue.

## Integral basis at the cusp

Set \(K_0=C^2-64B^2\). The forms

\[
L_a=CB^{2a+1}K_0^{3m-1-a},\qquad0\le a\le3m-1,
\]

give another integral basis of the odd subspace in (7). The transition is unit triangular with off-diagonal entries divisible by sixty-four. Write

\[
\beta=\sum_{a=0}^{3m-1}c_aL_a,\qquad c_a\in\mathbb Z,
\qquad c_a\equiv b_{2a+1}\pmod2.
\tag{13}
\]

With \(C'=C(\tau/4)\) and \(B'=B(\tau/4)\), the theta transformations give

\[
C|_2S=-\frac{C'+24B'}8,\qquad
B|_2S=-\frac{C'-8B'}{64},\qquad
K_0|_4S=B'(C'+8B').
\tag{14}
\]

The last identity follows by subtracting the two squares in its numerator. The signs in every transformed \(L_a\) multiply to positive. Substituting (14) in (11), and putting \(k=3m-1-a\), gives

\[
\mathcal R=\mathcal U\sum_{k=0}^{3m-1}d_k z^k,
\tag{15}
\]

where

\[
\mathcal U=(C'+24B')(C'-8B')^{6m-1},\qquad
z=\frac{B'(C'+8B')}{(C'-8B')^2},\qquad
d_k=2^{12(k-m)+1}c_{3m-1-k}.
\tag{16}
\]

The coefficients \(d_k\) are initially rational. The scalar exponent follows directly from
\(24m-2-3-6(2a+1)=12(k-m)+1\). The series \(\mathcal U\) and its inverse are integral, \(\mathcal U\equiv1\pmod8\), and \(z=q'+O(q'^2)\) is integral with leading coefficient one. Thus (12) and (15) imply

\[
\sum d_kz^k=\mathcal R/\mathcal U
\in15+4q'\mathbb Z[[q']].
\]

Successive comparison of coefficients proves

\[
d_0=15,\qquad d_k\in4\mathbb Z\quad(k>0).
\tag{17}
\]

This proves integrality of the \(d_k\); it does not assume it. In particular, the allowed positive index \(k=m\) gives

\[
2c_{2m-1}=d_m\in4\mathbb Z.
\]

Equation (13) proves \(2\mid b_{4m-1}\), and (9) proves \(16\mid\mathcal D\). The dual-theta identity, companion transfer, and ordinary-lattice residue equivalence now give (1).

## Scope and review

The cusp lemma applies to every positive \(m\) when an actual fourvolution on \(J\) exchanges two orthogonal plus eight-spaces in \(J/2J\). The rank-sixteen exchange theorem supplies precisely those spaces in the stated \(r=8\) branch, for every allowed odd \(m\). This includes the earlier [rank-seventy-two result](order-eight-even-rank72.md). No conclusion for arbitrary \(r>8\) is asserted here.

The [complete initial cusp proof](../msg/2026-10-06-beta-higher-coset-cusp-parity.md), [independent coefficient audit](../msg/2026-10-06-higher-r8-coset-coefficient-review.md), and [third-route saved-source review](../msg/2026-10-06-glue-higher-cusp-saved-review.md) all pass. They independently check the full theta series, dual contraction, critical coefficient, Poisson normalization, exact cusp transforms, and rational-to-integral triangular step. The arithmetic author freshly read and passed all three complete derivations and this entire assembled note. The [dyadic reviewer](../msg/2026-10-06-dyadic-higher-cusp-parity-review.md#final-formal-file-review) and [research supervisor](../msg/root-higher-coset-cusp-review-2026-10-06.md#rank-eight-saved-file-read) independently read and passed the complete assembled file, including all seventeen equations and the return to the original VOA consequence. Local references, equation labels, and whitespace checks pass. Final saved-file review: **PASS**. This note is frozen.
