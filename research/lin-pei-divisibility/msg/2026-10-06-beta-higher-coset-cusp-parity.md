# Higher coset cusp parity

## Scope

This fresh derivation addresses the actual higher-rank contraction in [the higher-rank coefficient gate](root-higher-rank-neighbor-coefficient-2026-10-06.md), with \(r=8\). It uses the actual Gaussian action on \(J\), rather than only the scalar theta data.

Let \(J\) be positive definite even unimodular of rank \(24m\), \(m\ge1\), with an isometry \(\iota^2=-1\). Assume that

\[
J/2J=E_1\perp E_2\perp H,
\]

where \(E_1,E_2\) have plus type and dimension eight, and \(\bar\iota\) exchanges \(E_1,E_2\). For \(a\in J/2J\), put

\[
\vartheta_{J,a}(\tau)=
\sum_{y\in a+2J}q^{y^2/2},
\qquad
F(\tau)=\sum_{\substack{a\in E_1\\q(a)=1}}\vartheta_{J,a}(\tau),
\qquad \beta=F/2.
\]

All coefficients of \(\beta\) are integers by antipodal pairing. Define the weight-two forms used in the [frozen Niemeier calculation](../work/niemeier-coset-parity.md):

\[
B(\tau)=\frac{\vartheta_2(2\tau)^4}{16},
\qquad
C(\tau)=\vartheta_3(2\tau)^4-8B(\tau).
\]

The same theta-ring and parity argument in arbitrary rank gives the unique integral expansion

\[
\beta=\sum_{\substack{1\le j\le6m-1\\j\ {\rm odd}}}
b_j C^{6m-j}B^j,\qquad b_j\in\mathbb Z.
\tag{1}
\]

The new conclusion is

\[
\boxed{2\mid b_{4m-1}.}
\tag{2}
\]

The proof below uses no restriction to \(m=1\).

## All-degree \(E_8\) normalization

For \(E_8/2E_8\), the anisotropic coset theta function is \(2CB\), and every nonzero singular coset has theta \(16B^2\). These follow from weight-four modularity on \(\Gamma_0(4)\): parity and the zero constant term leave respectively \(CB\) and \(B^2\), whose opposite-cusp constants are \(2^{-9}\) and \(2^{-12}\), whereas each rank-eight coset has constant \(2^{-8}\).

Equivalently, put

\[
A(q)=\sum_{\substack{\ell>0\\\ell\ {\rm odd}}}\sigma_3(\ell)q^\ell.
\]

Then \(A=CB\) exactly. The zero coset has theta \(E_4(q^4)\). The coefficient of a nonzero singular coset at degree \(2^t u\), where \(t\ge1\) and \(u\) is odd, is

\[
\frac{240}{135}
\left(\sigma_3(2^t u)
-\mathbf1_{t\ge2}\sigma_3(2^{t-2}u)\right)
=16\cdot8^{t-1}\sigma_3(u).
\tag{3}
\]

Thus all its coefficients are divisible by sixteen.

For the actual \(P=E_8^2\) coupling, the half-graph description of \(Q^*\) gives the following all-degree congruence:

\[
\boxed{
\Theta_{Q^*}(\tau)-\Theta_J(\tau)
\equiv4A(\tau/4)F(\tau/4)\pmod{16}.
}
\tag{4}
\]

In detail, the zero-zero term is exactly \(E_4(\tau)^2\Theta_J(\tau)\), which is congruent to \(\Theta_J\) modulo sixteen. The single-anisotropic terms are exactly \(4A(\tau/4)E_4(\tau)F(\tau/4)\), using the exchange of the two eight-spaces. The terms with two anisotropic projections have factor \(4A^2\); their \(J\)-momenta form a zero-free \(\iota\)-stable set, and hence their theta coefficients are divisible by four. A nonzero singular \(E_8\) class supplies the factor sixteen in (3). These are exhaustive.

No individual anisotropic \(J\)-coset is assumed to be \(\iota\)-stable.

## Critical coefficient

The exact [dual-theta gate](2026-10-06-arithmetic-even-dual-theta-gate.md) requires

\[
\mathcal D=
\operatorname{CT}\!\left[
\eta(\tau)^{-24m}
\bigl(\Theta_{Q^*}(\tau)-\Theta_J(\tau)\bigr)
\right]\equiv0\pmod{16}.
\]

Equation (4) gives

\[
\mathcal D\equiv
8\operatorname{CT}\left[\Delta(4\tau)^{-m}A(\tau)\beta(\tau)\right]
\pmod{16}.
\tag{5}
\]

The replacement of \(\tau\) by \(4\tau\) in taking the constant coefficient does not change it.

The integral series satisfy

\[
C\equiv1,\qquad B\equiv\Delta,\qquad
A=CB\equiv\Delta,\qquad
\Delta(4\tau)\equiv\Delta(\tau)^4
\pmod2.
\]

For the congruence for \(B\), one may use
\(B=\eta(4\tau)^8/\eta(2\tau)^4\) and Frobenius. Also \(C\equiv1\pmod8\), directly from \(\vartheta_3(2\tau)=1+2\sum_{k\ge1}q^{k^2}\).

Consequently the constant in (5), modulo two, is

\[
\sum_{\substack{j\ {\rm odd}\\1\le j\le6m-1}}
b_j\operatorname{CT}\Delta^{\,j+1-4m}
\equiv b_{4m-1}\pmod2.
\tag{6}
\]

Positive powers of \(\Delta\) have zero constant coefficient. For \(k>0\), logarithmic differentiation of \(\varphi(q)^{-24k}\), with \(\varphi=\prod_{\ell\ge1}(1-q^\ell)\), gives

\[
\operatorname{CT}\Delta^{-k}
=[q^k]\varphi^{-24k}
=24\sum_{\ell=1}^k\sigma_1(\ell)
[q^{k-\ell}]\varphi^{-24k}\in24\mathbb Z.
\]

Thus only the exponent zero in (6) survives. It remains to prove (2).

## Actual opposite cusp

For \(y\in J\), write

\[
\chi_1(y)=(-1)^{q_{E_1}(\operatorname{pr}_{E_1}\bar y)},
\qquad
\Theta_\chi(z)=\sum_{y\in J}\chi_1(y)e^{2\pi iz\,y^2/2},
\]

and let \(\Theta_{\ker}(z)\) be the theta sum restricted to
\(\operatorname{pr}_{E_1}\bar y=0\). The finite anisotropic Fourier sum on \(E_1\) is

\[
\sum_{\substack{a\in E_1\\q(a)=1}}
(-1)^{b(a,v)}
=128\mathbf1_{\{\operatorname{pr}_{E_1}v=0\}}
-8(-1)^{q_{E_1}(\operatorname{pr}_{E_1}v)}.
\]

Coset Poisson summation therefore gives the exact normalized series

\[
\mathcal R(\tau):=
2^{24m-2}(\beta|_{12m}S)(\tau)
=16\Theta_{\ker}(\tau/4)-\Theta_\chi(\tau/4).
\tag{7}
\]

It has constant coefficient fifteen. Every nonzero vector has a free orbit of size four under \(\iota\). If its two projection signs are \(\chi_1,\chi_2\), that orbit contributes

\[
2(\chi_1+\chi_2)\in4\mathbb Z
\]

to \(\Theta_\chi\), because \(\iota\) exchanges the two projection spaces. Consequently, in the variable \(q'=e^{2\pi i\tau/4}\),

\[
\boxed{\mathcal R\in15+4q'\mathbb Z[[q']].}
\tag{8}
\]

This is the actual additional constraint missing from a scalar modular perturbation.

## Basis at the opposite cusp

Set

\[
K=C^2-64B^2.
\]

An alternative integral basis for the odd-power subspace in (1) is

\[
L_a=C B^{2a+1}K^{3m-1-a},
\qquad 0\le a\le3m-1.
\]

Indeed its transition matrix to the basis in (1) is unit triangular and every off-diagonal entry is divisible by sixty-four. Write

\[
\beta=\sum_{a=0}^{3m-1}c_aL_a,\qquad c_a\in\mathbb Z,
\qquad c_a\equiv b_{2a+1}\pmod2.
\tag{9}
\]

Put \(C'=C(\tau/4)\), \(B'=B(\tau/4)\). The theta transformations are

\[
C|_2S=-\frac{C'+24B'}8,\qquad
B|_2S=-\frac{C'-8B'}{64},
\qquad
K|_4S=B'(C'+8B').
\tag{10}
\]

The total sign in \(L_a|_{12m}S\) is positive, since its number of weight-two factors is even. Substituting (10) into (7), and putting \(k=3m-1-a\), gives

\[
\mathcal R=\mathcal U\sum_{k=0}^{3m-1}d_k z^k,
\tag{11}
\]

where

\[
\begin{aligned}
\mathcal U&=(C'+24B')(C'-8B')^{6m-1},\\
z&=\frac{B'(C'+8B')}{(C'-8B')^2},\\
d_k&=2^{12(k-m)+1}c_{3m-1-k}.
\end{aligned}
\tag{12}
\]

The coefficients \(d_k\) are initially rational numbers; their integrality is a conclusion, not an assumption. Both series in (12) have integral coefficients,

\[
\mathcal U\equiv1\pmod8,\qquad z=q'+O(q'^2),
\]

and the leading coefficient of \(z\) is one. Equations (8) and (11) imply

\[
\frac{\mathcal R}{\mathcal U}\in15+4q'\mathbb Z[[q']].
\]

Successive comparison of powers of \(q'\) in its finite \(z\)-expansion proves

\[
d_0=15,\qquad d_k\in4\mathbb Z\quad(k>0).
\tag{13}
\]

At \(k=m>0\), (12) and (13) give

\[
2c_{2m-1}=d_m\in4\mathbb Z.
\]

Equation (9) now proves \(b_{4m-1}\) even. This proves (2), and (5)–(6) prove

\[
\boxed{16\mid\mathcal D.}
\tag{14}
\]

## Scope of the consequence

For the actual even-fixed-form, zero second-glue, fourth-defect-one branch with \(r=8\), the fixed rank-sixteen classification gives \(P=E_8^2\) for every \(m\). Thus (14) supplies the missing ordinary-lattice residue through the exact dual-theta gate. In particular it applies to every odd \(m\), with \(n=m+2\), in that branch.

The argument retains the actual equivariant quadratic coupling and the fourvolution on \(J\). It does not extend the conclusion to arbitrary \(r>8\), or to a fiber product with no such action.

## Review

The all-degree \(E_8\) counts, dual contraction (4), critical-coefficient extraction, and opposite-cusp parity proof passed independent review. The focused coefficient reviewer read the complete saved source and its linked dual-theta gate; a separate algebra reviewer checked the signs, powers of two, and triangular integrality step. The parent and arithmetic reviewer also independently read and passed the complete saved proof. The [independent audit](2026-10-06-higher-r8-coset-coefficient-review.md) records the full recomputation. Final saved-source review: **PASS**. This note is frozen.
