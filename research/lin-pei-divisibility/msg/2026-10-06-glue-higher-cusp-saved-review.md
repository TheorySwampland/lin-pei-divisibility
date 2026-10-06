# Saved higher-cusp review

The glue_review agent freshly read the complete saved [higher coset cusp proof](2026-10-06-beta-higher-coset-cusp-parity.md) and [higher rank-eight coefficient review](2026-10-06-higher-r8-coset-coefficient-review.md). This records an independent third-route saved-file audit, following the earlier independent algebra check. The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern the work; the Markdown style skill is applied.

**Final saved-file mathematical review: PASS.** No correction to either source is required.

## Exact scope

The coefficient theorem applies to every positive integer \(m\), for a positive definite even unimodular lattice \(J\) of rank \(24m\) carrying an actual fourvolution \(\iota^2=-1\), with two orthogonal nondegenerate plus eight-spaces \(E_1,E_2\subset J/2J\) exchanged by \(\bar\iota\). Their orthogonal complement is automatically stable. A global orthogonal splitting of \(J\) is not required.

For the VOA consequence, the sources retain the actual coupling of the ordinary even-fixed-form, zero-second-glue, fourth-defect-one branch with \(r=8\). The independently reviewed rank-sixteen theorem gives \(P=E_8^2\) with exchange for every allowed \(m\). In that branch \(m\) is positive and odd and \(n=m+2\). No argument below is being applied to arbitrary \(r>8\), an abstract nonrealized extension, or a finite splitting without the actual fourvolution.

## Dual contraction and critical coefficient

The full \(E_8\) coset theta formulas are correctly normalized:

\[
\theta_0=E_4(4\tau),\qquad
\theta_a=2CB\quad(q(a)=1),\qquad
\theta_a=16B^2\quad(a\ne0,\ q(a)=0).
\]

Weight-four coset modularity and the opposite-cusp constants prove these formulas directly. The explicit singular coefficient \(16\cdot8^{t-1}\sigma_3(u)\) at degree \(2^t u\), with \(t\ge1\) and \(u\) odd, agrees with them. Also \(A=CB\) exactly.

In the half-graph theta formula, the zero-zero term is \(E_4(\tau)^2\Theta_J(\tau)\). The two single-anisotropic families have equal theta sums and contribute \(4A(\tau/4)E_4(\tau)F(\tau/4)\). The double-anisotropic family has a uniform factor \(4A^2\) times a zero-free fourvolution-stable momentum set, so its coefficients are divisible by sixteen. Every term involving a nonzero singular \(E_8\) class already has that divisor. These observations prove the source's coefficientwise congruence

\[
\Theta_{Q^*}(\tau)-\Theta_J(\tau)
\equiv4A(\tau/4)F(\tau/4)\pmod{16}.
\tag{1}
\]

All series are integral in a common fractional-power ring. Put \(\beta=F/2\), whose coefficients are integral by antipodal pairing. Substituting \(\tau\mapsto4\tau\) preserves the constant coefficient, so the exact residue has

\[
\mathcal D\equiv
8\operatorname{CT}\bigl[\Delta(4\tau)^{-m}A(\tau)\beta(\tau)\bigr]
\pmod{16}.
\tag{2}
\]

The integral odd-parity modular expansion is

\[
\beta=\sum_{\substack{1\le j\le6m-1\\j\text{ odd}}}
b_jC^{6m-j}B^j.
\]

The reductions \(C\equiv1\), \(A=CB\equiv B\equiv\Delta\), and \(\Delta(4\tau)\equiv\Delta^4\pmod2\) are valid. For example \(B=\eta(4\tau)^8/\eta(2\tau)^4\), together with Frobenius, gives the stated reduction of \(B\). Thus (2) becomes

\[
\mathcal D/8\equiv
\sum_jb_j\operatorname{CT}\Delta^{j+1-4m}
\equiv b_{4m-1}\pmod2.
\tag{3}
\]

The last step is justified: positive powers of \(\Delta\) have zero constant, while for \(k>0\) exact logarithmic differentiation gives

\[
\operatorname{CT}\Delta^{-k}
=24\sum_{\ell=1}^k\sigma_1(\ell)
[q^{k-\ell}]\varphi(q)^{-24k}\in24\mathbb Z.
\]

The division by \(k\) occurs in an exact integer identity before any congruence. The index \(4m-1\) belongs to the allowed odd range for every \(m\ge1\).

The auxiliary shell expression in the coefficient review also checks: for odd \(m\), selection of degrees \(8\ell+3\) gives its equation (11), and at \(m=3\) the coefficient of \(z\) in \(\varphi(z)^{-33}\) is odd, yielding \(d_{11}+d_3\).

## Opposite-cusp normalization

Coset Poisson summation contributes \(2^{-24m}\); the definition \(\beta=F/2\) contributes another factor one half. The plus-eight anisotropic Fourier sum is

\[
128\mathbf1_{v=0}-8(-1)^{q(v)}.
\]

Therefore the normalization in the saved proof is exactly

\[
\mathcal S:=2^{24m-2}(\beta|_{12m}S)
=16\Theta_{\ker}(\tau/4)-\Theta_\chi(\tau/4).
\tag{4}
\]

There is no additional signature phase, since \((-i)^{12m}=1\). Its constant is fifteen. Every nonzero fourvolution orbit has four vectors, with the two projection signs occurring twice each. Its signed contribution is \(2(\chi_1+\chi_2)\in4\mathbb Z\), proving

\[
\mathcal S\in15+4q'\mathbb Z[[q']],\qquad q'=e^{2\pi i\tau/4}.
\tag{5}
\]

No single anisotropic \(J\)-coset is claimed to be fourvolution-stable. The proof uses the signed sum over the entire lattice in (4).

## Integral coefficient at the new cusp

With \(K=C^2-64B^2\), the alternative basis

\[
CB^{2a+1}K^{3m-1-a},\qquad0\le a\le3m-1,
\]

has a unit triangular integral transition matrix, with off-diagonal entries divisible by sixty-four. Hence its coefficients \(c_a\) satisfy \(c_a\equiv b_{2a+1}\pmod2\).

The saved transformations

\[
C|_2S=-\frac{C'+24B'}8,\qquad
B|_2S=-\frac{C'-8B'}{64},\qquad
K|_4S=B'(C'+8B')
\]

are correct, with \(C'=C(\tau/4)\) and \(B'=B(\tau/4)\). Each transformed basis element has positive total sign and scalar factor \(2^{-12a-9}\). After multiplying by the normalization in (4) and setting \(k=3m-1-a\), this gives

\[
\mathcal S=\mathcal U\sum_{k=0}^{3m-1}d_kz^k,
\qquad
d_k=2^{12(k-m)+1}c_{3m-1-k},
\]

\[
\mathcal U=(C'+24B')(C'-8B')^{6m-1},
\qquad
z=\frac{B'(C'+8B')}{(C'-8B')^2}.
\tag{6}
\]

The exponent \(6m-1\), denominator square, and all powers of two agree with direct substitution. Since \(C'\equiv1\pmod8\), one has \(\mathcal U\equiv1\pmod8\), and its inverse is integral. The series \(z=q'+O(q'^2)\) is integral with leading coefficient one, so it has an integral compositional inverse. Combining (5) and (6), then substituting this inverse, proves

\[
d_0=15,\qquad d_k\in4\mathbb Z\quad(k>0).
\]

This proves integrality of the initially rational \(d_k\); it does not assume it. At the permitted positive index \(k=m\),

\[
d_m=2c_{2m-1}\in4\mathbb Z,
\]

so \(b_{4m-1}\) is even. Equation (3) proves \(16\mid\mathcal D\).

## Consequence

The saved arguments establish the claimed critical residue for every positive \(m\) under the stated lattice-and-action hypotheses. In the actual \(r=8\) even-defect-one branch, the previously proved dual-theta identity, ordinary factor-three divisibility, and companion transfer give the asserted VOA divisor for every allowed odd \(m\), with \(n=m+2\).

This review does not reopen the frozen scalar deformation analysis, infer a conclusion for arbitrary \(r>8\), or assume a global decomposition of \(J\). Both complete saved files pass this independent read. No source file was edited and no inventory was run.
