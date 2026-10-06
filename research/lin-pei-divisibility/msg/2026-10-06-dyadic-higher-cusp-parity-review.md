# Higher coset cusp parity review

This is a fresh independent complete review of [Higher coset cusp parity](2026-10-06-beta-higher-coset-cusp-parity.md) and [Higher rank-eight coset coefficient](2026-10-06-higher-r8-coset-coefficient-review.md). Both saved files were read in full. The Poisson constant, all powers of two, the change of basis, and the rational-to-integral coefficient argument were recomputed from their definitions rather than accepted from the earlier PASS reports.

The mathematical result is **PASS**. The actual fourvolution proves the required middle coefficient even, and therefore closes the stated \(r=8\) branch for all positive odd \(m\). The general neighbor lemma remains a separate valid result; this new proof does not need its complement-shell calculation.

## Exact Poisson normalization

Let \(D=24m\), let \(w=D/2=12m\), and put \(q'=e^{2\pi i\tau/4}\). For a coset \(a+2J\), Poisson summation gives

\[
(\vartheta_{J,a}|_wS)(\tau)
=2^{-D}(-i)^w
\sum_{y\in J}(-1)^{b(a,\bar y)}q'^{y^2/2}.
\tag{1}
\]

The factor \(2^{-D}\) is the reciprocal covolume of \(2J\). Its dual is \(\tfrac12J\), giving both the character \((-1)^{b(a,\bar y)}\) and the argument \(\tau/4\). Here \((-i)^{12m}=1\), so the slash operation leaves no signature phase.

On a plus eight-space the quadratic Gauss sum is sixteen. Therefore its anisotropic Fourier sum is exactly

\[
\sum_{q(a)=1}(-1)^{b(a,v)}
=128\mathbf1_{v=0}-8(-1)^{q(v)}.
\tag{2}
\]

Inserting (2) into (1), and including \(\beta=F/2\), gives

\[
\begin{aligned}
\beta|_{12m}S
&=2^{-24m-1}\bigl(128\Theta_{\ker}(\tau/4)
-8\Theta_\chi(\tau/4)\bigr)\\
&=2^{2-24m}\bigl(16\Theta_{\ker}(\tau/4)
-\Theta_\chi(\tau/4)\bigr).
\end{aligned}
\tag{3}
\]

Thus the proposed normalization

\[
\mathcal S=2^{24m-2}(\beta|_{12m}S)
=16\Theta_{\ker}(\tau/4)-\Theta_\chi(\tau/4)
\tag{4}
\]

is exact. Its constant coefficient is fifteen.

If \(y\ne0\), its \(\iota\)-orbit has four elements because \(\iota^2=-1\). The two projection signs \(\chi_1(y)\) and \(\chi_2(y)\) occur twice each on this orbit. Consequently its contribution to \(\Theta_\chi\) at the common norm is \(2(\chi_1+\chi_2)\in4\mathbb Z\). No individual coset in \(E_1\), and no individual kernel fiber, is being assumed invariant. This proves

\[
\mathcal S\in15+4q'\mathbb Z[[q']].
\tag{5}
\]

## Integral change of basis

The original odd-parity expansion is

\[
\beta=\sum_{\substack{1\le j\le6m-1\\j\text{ odd}}}
b_j C^{6m-j}B^j.
\]

Each basis element has leading term \(q^j\) with coefficient one. The usual weight-\(12m\) coset modularity and the exact parity of \(B,C\) give existence and uniqueness of this expansion, and successive subtraction gives \(b_j\in\mathbb Z\).

Set \(K=C^2-64B^2\) and \(k=3m-1-a\). The alternative element expands as

\[
CB^{2a+1}K^k
=\sum_{t=0}^{k}\binom{k}{t}(-64)^t
C^{6m-(2a+2t+1)}B^{2a+2t+1}.
\tag{6}
\]

Hence the change of basis is integral and unit triangular, with off-diagonal entries divisible by sixty-four. Its inverse is integral too. Therefore

\[
\beta=\sum_{a=0}^{3m-1}c_aCB^{2a+1}K^{3m-1-a},
\qquad c_a\in\mathbb Z,
\qquad c_a\equiv b_{2a+1}\pmod2.
\tag{7}
\]

There is no division in this step.

## Exact transformed basis

Write \(B'=B(\tau/4)\), \(C'=C(\tau/4)\). Applying the Jacobi transformations at the argument \(\tau/2\) gives

\[
B|_2S=-\frac{\vartheta_4(\tau/2)^4}{64}
=-\frac{C'-8B'}{64},
\]

\[
C|_2S
=-\frac{2\vartheta_3(\tau/2)^4-\vartheta_4(\tau/2)^4}{8}
=-\frac{C'+24B'}8.
\tag{8}
\]

Both minus signs are required: they are the weight-two factor \((-i)^2=-1\). Squaring them in \(K\) yields

\[
K|_4S
=\frac{(C'+24B')^2-(C'-8B')^2}{64}
=B'(C'+8B').
\tag{9}
\]

The sign on each element of (7) is positive, because the negative weight-two factors occur \(1+(2a+1)=2a+2\) times. Before normalization, the exact power of two is \(2^{-3-6(2a+1)}=2^{-12a-9}\). Multiplication by \(2^{24m-2}\), followed by \(a=3m-1-k\), changes its exponent to

\[
24m-2-3-6(2a+1)
=24m-12a-11
=12(k-m)+1.
\tag{10}
\]

Also \(2a+1=6m-1-2k\). Thus (4) becomes exactly

\[
\mathcal S=\mathcal U\sum_{k=0}^{3m-1}d_kz^k,
\]

\[
\mathcal U=(C'+24B')(C'-8B')^{6m-1},
\qquad
z=\frac{B'(C'+8B')}{(C'-8B')^2},
\qquad
d_k=2^{12(k-m)+1}c_{3m-1-k}.
\tag{11}
\]

This verifies the precise exponent that controls the middle coefficient.

## Rational coefficient becoming integral

At this point the \(d_k\) are dyadic rational numbers. No integrality assumption about them is permissible or needed.

The identities \(C'\equiv1\pmod8\), \(B'\in q'+q'^2\mathbb Z[[q']]\) imply

\[
\mathcal U\in1+8q'\mathbb Z[[q']],
\qquad
\mathcal U^{-1}\in1+8q'\mathbb Z[[q']],
\qquad
z\in q'+q'^2\mathbb Z[[q']].
\]

The denominator defining \(z\) has constant coefficient one, so its inverse is integral. Combining (5) and (11) gives

\[
\sum_{k=0}^{3m-1}d_kz^k
\in15+4q'\mathbb Z[[q']].
\tag{12}
\]

The constant coefficient first gives \(d_0=15\). For \(1\le n\le3m-1\), the coefficient of \(q'^n\) in the left side is

\[
d_n+\sum_{k=1}^{n-1}d_k[q'^n]z^k.
\]

The constant term \(d_0z^0\) has no contribution in positive degree. Induction therefore proves \(d_n\in4\mathbb Z\), because the target coefficient in (12) is a multiple of four and every earlier summand is already a multiple of four. This comparison is valid over \(\mathbb Q\), and proves integrality as part of the conclusion.

For every \(m\ge1\), the index \(k=m\) lies in the displayed range. Equation (11) then gives

\[
d_m=2c_{2m-1}\in4\mathbb Z.
\]

Together with (7), this proves

\[
\boxed{b_{4m-1}\in2\mathbb Z.}
\tag{13}
\]

## Complete contraction and critical coefficient

The remainder of both saved proofs also passes. The rank-eight coset identities are exact:

\[
\theta_0=E_4(4\tau),\qquad
\theta_a=2CB\ (q(a)=1),\qquad
\theta_a=16B^2\ (a\ne0,\ q(a)=0).
\]

They follow from the weight-four basis \(C^2,CB,B^2\), parity, and the opposite-cusp constants \(2^{-8},2^{-9},2^{-12}\). Their odd part gives \(A=CB\). The proposed explicit singular coefficient also checks: for \(t\ge1\),

\[
\sigma_3(2^t)-\mathbf1_{t\ge2}\sigma_3(2^{t-2})
=9\cdot8^{t-1},
\]

and \(240/135=16/9\).

In the actual dual fiber product, the zero-zero term is exactly \(E_4(\tau)^2\Theta_J(\tau)\). The two single-anisotropic families combine to \(4A(\tau/4)E_4(\tau)F(\tau/4)\). The double-anisotropic family has coefficient \(4A^2\), multiplied by a zero-free \(\iota\)-stable union whose coefficients are divisible by four. Every remaining class has a nonzero singular \(E_8\) factor and hence a factor sixteen. Thus

\[
\Theta_{Q^*}-\Theta_J
\equiv4A(\tau/4)F(\tau/4)\pmod{16}
\tag{14}
\]

holds coefficientwise in the common fractional-power ring.

For the actual critical difference \(\mathcal D\), substitution \(\tau\mapsto4\tau\) and \(F=2\beta\) give

\[
\mathcal D\equiv
8\operatorname{CT}\bigl[\Delta(4\tau)^{-m}A\beta\bigr]
\pmod{16}.
\]

Modulo two, \(C\equiv1\), \(A=CB\equiv B\equiv\Delta\), and \(\Delta(4\tau)\equiv\Delta^4\). One direct check of the less immediate congruence uses

\[
B=q\frac{\varphi(q^4)^8}{\varphi(q^2)^4}
\equiv q\frac{\varphi(q^{32})}{\varphi(q^8)}
\equiv q\varphi(q^8)^3
\equiv\Delta\pmod2.
\]

Consequently

\[
\mathcal D/8\equiv
\sum_{j\text{ odd}}b_j\operatorname{CT}\Delta^{j+1-4m}
\equiv b_{4m-1}\pmod2.
\tag{15}
\]

Positive powers have zero constant, and every negative power has constant divisible by twenty-four by the exact logarithmic derivative calculation. The exponent zero is precisely \(j=4m-1\). Equation (13) therefore proves \(16\mid\mathcal D\).

The saved shell reformulation was also checked: when \(m\) is odd, replacing the half-count series by \(\sum_{\ell\ge0}d_{8\ell+3}z^\ell\) selects degree \((m-1)/2\) against \(\varphi(z)^{3-12m}\). For \(m=3\), its first coefficient gives exactly \(d_{11}+d_3\pmod2\), as stated. These shell-count symbols are local to that reformulation, distinct from the transformed coefficients in (11).

## Scope and review

The cusp argument itself is valid for every positive integer \(m\) whenever the actual fourvolution exchanges the two orthogonal plus eight-spaces. For the original \(r=8\) branch, the integral rank-sixteen classification supplies precisely those spaces for every permitted \(m\). The exact dual-theta criterion and companion transfer then give the claimed closure for every positive odd \(m\), with \(n=m+2\). No assertion for arbitrary \(r>8\) follows from this proof.

The higher_cusp_normalization_check agent independently recomputed the entire Poisson and transformed-basis argument from the definitions and also obtained PASS, including the absence of a signature phase and the proof of rational-to-integral triangular divisibility. The present reviewer separately checked both saved files in full, including the all-degree contraction and the shell reformulation. Complete independent mathematical review: **PASS**.

## Final formal-file review

The complete saved formal note [Even defect one with fixed rank eight](../work/order-eight-even-rank-eight.md) was freshly read from beginning to end, including the complete Result, the actual finite coupling, all seventeen numbered displays, and the conclusion's return to the original orbifold statement. Final assembled-file mathematical review: **PASS**.

The Result correctly retains positive definiteness, odd \(n\), actual order eight and type zero, full fixed and negative content eight, zero second-glue excess, fourth defect one, and the even scaled fixed lattice. At \(r=8\), the inherited rank restriction makes \(m=n-2\) positive and odd. The rank-sixteen theorem applies to \(P_F\) independently of \(m\), because its rank remains sixteen and its fixed lattice remains \(\sqrt2E_8\). Thus the exchanged plus eight-spaces and the precise dual formula (3) are supplied by the actual original coupling.

The renamings \(\mathcal A,\mathcal F,K_0\) consistently separate the modular series from the pre-existing lattices. Displays (5)–(10) retain the correct coset normalization, fractional scaling and critical coefficient. Displays (11)–(17) preserve the exact Poisson factor, the actual fourvolution congruence, both negative weight-two transforms, the exponent \(12(k-m)+1\), and the proof of integrality of initially rational coefficients. Their conclusion supplies \(16\mid\mathcal D\); the cited dual-theta identity, companion transfer and ordinary-lattice residue criterion then give precisely the twelve-divisibility in (1). No mathematical correction or change of scope is required.

The final clarification defining \(\chi_j\) for both \(j=1,2\), while retaining \(\Theta_\chi\) weighted by \(\chi_1\), was read back and also passes. This review is complete and frozen.
