# Higher rank-eight coset coefficient

This independently checks the all-degree \(E_8\) formula and dual contraction in the [higher-rank candidate](root-higher-rank-neighbor-coefficient-2026-10-06.md), and derives its precise remaining modular coefficient. The full entry and fixed problem govern the work; the Markdown style skill is applied. The completed rank-seventy-two proof is not reopened. No lattice inventory or shell sampling is used.

**The all-degree formulas, contraction, and ensuing cusp-parity theorem pass.** For the actual \(r=8\) branch, the ordinary-lattice residue is equivalent to the evenness of a single integral coefficient \(b_{4m-1}\) defined below. The final section independently reviews the new actual-cusp argument proving that evenness for every \(m\ge1\), and hence closes the stated rank-eight branch for all odd \(m\).

## All-degree exceptional coset

Use the weight-two forms from the frozen [coset modularity proof](../work/niemeier-coset-parity.md):

\[
B(\tau)=\vartheta_2(2\tau)^4/16=q+4q^3+6q^5+\cdots,
\qquad
C(\tau)=\vartheta_3(2\tau)^4-8B(\tau)=1+24q^2+\cdots.
\]

The \(E_8\) coset theta functions have weight four for \(\Gamma_0(4)\). Its basis is \(C^2,CB,B^2\). Norm parity and the constant coefficient therefore make every anisotropic coset a scalar multiple of \(CB\), and every nonzero singular coset a scalar multiple of \(B^2\). The opposite-cusp Poisson constant is \(2^{-8}\); the opposite-cusp constants of \(CB\) and \(B^2\) are \(2^{-9}\) and \(2^{-12}\). Consequently, for every class \(a\in U=E_8/2E_8\), the following are exact identities of complete theta series:

\[
\boxed{
\theta_a(\tau)=
\begin{cases}
E_4(4\tau),&a=0,\\
2C(\tau)B(\tau),&q(a)=1,\\
16B(\tau)^2,&a\ne0,\ q(a)=0.
\end{cases}}
\tag{1}
\]

This derivation does not require a separate transitivity theorem. Since there are 120 anisotropic classes and \(\Theta_{E_8}=E_4\), comparison of the odd-degree part gives

\[
A(\tau):=\sum_{\ell>0\text{ odd}}\sigma_3(\ell)q^\ell
=C(\tau)B(\tau).
\tag{2}
\]

For completeness, the proposed explicit singular formula is also correct. At an even degree \(2^t u\), with \(u\) odd and \(t\ge1\), subtraction of the zero-coset coefficient from the total coefficient and division among the 135 nonzero singular classes gives

\[
\frac{240}{135}
\left(\sigma_3(2^t u)-\mathbf1_{t\ge2}\sigma_3(2^{t-2}u)\right)
=16\cdot8^{t-1}\sigma_3(u).
\tag{3}
\]

There is no constant or odd-degree term in a nonzero singular coset. In particular every coefficient of that series is divisible by sixteen.

## Actual dual contraction

Retain \(P=E_8\perp E_8\), its exchange involution, and the actual orthogonal finite decomposition

\[
J/2J=H\perp E_1\perp E_2,
\qquad
\bar\iota(E_1)=E_2.
\]

Here \(\operatorname{rank}J=24m\), \(m\) is positive and odd, and each \(E_i\) is a plus eight-space. Let

\[
F(\tau)=\sum_{\substack{a\in E_1\\q(a)=1}}
\vartheta_{J,a}(\tau),
\qquad
\vartheta_{J,a}(\tau)=\sum_{y\in a+2J}q^{y^2/2}.
\tag{4}
\]

Inclusion of \(E_1\) is understood in the actual finite decomposition. The exact dual formula from the [finite coupling](2026-10-06-even-fourth-finite-coupling.md) is

\[
\Theta_{Q^*}(\tau)
=\sum_{a_1,a_2\in U}
\theta_{a_1}(\tau/4)\theta_{a_2}(\tau/4)
\vartheta_{J,f(a_1,a_2)}(\tau/4).
\tag{5}
\]

Separate its terms using (1):

* Any term with a nonzero singular \(E_8\) class has a factor sixteen.
* The zero-zero term is \(E_4(\tau)^2\Theta_J(\tau)\). Subtraction of \(\Theta_J\) leaves a multiple of sixteen because \(E_4\equiv1\pmod{16}\).
* The two single-anisotropic families have equal theta sums under the actual \(\iota\). Together they give \(4A(\tau/4)E_4(\tau)F(\tau/4)\).
* The double-anisotropic family has prefactor \(4A(\tau/4)^2\). Its union of \(J\)-momentum fibers is stable under \(\iota\), and contains no zero vector. Since \(\iota^2=-1\), each orbit has four elements. The remaining theta sum is therefore coefficientwise divisible by four.

Removing \(E_4\) from the third term modulo sixteen proves exactly the proposed contraction:

\[
\boxed{
\Theta_{Q^*}(\tau)-\Theta_J(\tau)
\equiv4A(\tau/4)F(\tau/4)\pmod{16}.
}
\tag{6}
\]

This is a coefficientwise congruence in the common fractional-power ring. The actual action is needed for the equality of the two single-anisotropic sums and for the double-anisotropic orbit factor. A finite splitting without that action is not being substituted.

## Integral modular coefficient

Antipodal pairing in each exponent-two coset gives

\[
F/2\in\mathbb Z[[q]].
\]

Every class in (4) is anisotropic, so this series is supported on positive odd degrees. Coset modularity makes it a weight-\(12m\) form for \(\Gamma_0(4)\). The integral triangular basis gives a unique expansion

\[
\boxed{
\frac{F}{2}
=\sum_{\substack{1\le j\le6m-1\\j\text{ odd}}}
b_j C^{6m-j}B^j,
\qquad b_j\in\mathbb Z.
}
\tag{7}
\]

Indeed \(C^{6m-j}B^j\) begins with \(q^j\), with leading coefficient one, so successive leading-coefficient subtraction preserves integrality. Parity excludes all even \(j\).

Define the actual dual residue

\[
\mathcal R=
\operatorname{CT}\left[
\eta(\tau)^{-24m}
\bigl(\Theta_{Q^*}(\tau)-\Theta_J(\tau)\bigr)
\right].
\]

Equation (6) and the integrality of \(F/2\) show \(8\mid\mathcal R\), and substitution \(\tau\mapsto4\tau\) gives

\[
\frac{\mathcal R}{8}
\equiv
\operatorname{CT}\left[
\Delta(4\tau)^{-m} A(\tau)\frac{F(\tau)}2
\right]\pmod2.
\tag{8}
\]

All power series on the right have integer exponents. Constant coefficients are unchanged by the substitution.

The needed reductions are

\[
C\equiv1,\qquad A=CB\equiv B\equiv\Delta,
\qquad \Delta(4\tau)\equiv\Delta(\tau)^4\pmod2.
\tag{9}
\]

For the only less immediate equality, \(A\bmod2\) is the sum of \(q^{d^2}\) over positive odd \(d\), since \(\sigma_3(\ell)\) is odd exactly when the odd integer \(\ell\) is a square. The Jacobi product identity gives the same expansion for

\[
\Delta=q\varphi(q)^{24}\equiv q\varphi(q^8)^3\pmod2.
\]

Alternatively, \(B\) has coefficients \(\sigma_1(\ell)\) on odd degrees and their parities are the same. Frobenius gives the last congruence in (9).

Substituting (7) and (9) into (8) yields

\[
\frac{\mathcal R}{8}
\equiv
\sum_{j\text{ odd}}b_j\operatorname{CT}\Delta^{j+1-4m}
\pmod2.
\]

Positive powers of \(\Delta\) have zero constant coefficient. Every negative power has constant coefficient divisible by twenty-four: writing \(\Delta^{-k}=q^{-k}\varphi^{-24k}\), logarithmic differentiation at degree \(k\) gives

\[
[q^k]\varphi^{-24k}
=24\sum_{\ell=1}^k\sigma_1(\ell)
[q^{k-\ell}]\varphi^{-24k}.
\]

Only the zero power remains. Thus

\[
\boxed{
\frac{\mathcal R}{8}\equiv b_{4m-1}\pmod2,
\qquad
16\mid\mathcal R\ \Longleftrightarrow\ 2\mid b_{4m-1}.
}
\tag{10}
\]

The index \(4m-1\) lies in the allowed range of (7). Up to this point the calculation is a coefficient criterion. The actual-cusp argument below supplies its evenness.

## Actual shell version

The same bit can be written directly in actual coset counts, without extracting every coefficient in (7). Put

\[
d_k=\frac12\sum_{\substack{a\in E_1\\q(a)=1}}j_a(k),
\qquad
D(z)=\sum_{\ell\ge0}d_{8\ell+3}z^\ell.
\]

Reducing (8) with \(\Delta=q\varphi(q^8)^3\) and \(\varphi(q^{32})=\varphi(q^8)^4\) modulo two gives

\[
\boxed{
b_{4m-1}
\equiv
[z^{(m-1)/2}]\varphi(z)^{3-12m}D(z)
\pmod2.
}
\tag{11}
\]

Thus only norm indices congruent to three modulo eight can affect the bit. For the first higher parameter \(m=3\), where \(J\) has rank 72 and the original seed has \(n=5\), the exact remaining condition is

\[
\boxed{
d_{11}+d_3\equiv0\pmod2.
}
\tag{12}
\]

These are the half-counts of actual norm-twenty-two and norm-six vectors whose classes lie in the anisotropic part of the specified \(E_1\). Antipodal pairing proves their integrality but alone does not prove the parity in (12). The fourvolution exchanges this finite set of classes with the disjoint set in \(E_2\); it does not supply an extra factor inside \(F\). The modular change of cusp below is what supplies the parity.

## Actual opposite cusp

The beta_modular agent subsequently derived the [complete cusp-parity proof](2026-10-06-beta-higher-coset-cusp-parity.md). Lacia independently recomputed every factor and freshly read that complete saved proof. The following audit records the new step in full.

Put \(\beta=F/2\) and \(q'=e^{2\pi i\tau/4}\). Let \(\Theta_{\ker}(\tau/4)\) sum over the vectors whose \(E_1\)-projection modulo two is zero, and let \(\Theta_\chi(\tau/4)\) weight every vector by

\[
\chi_1(y)=(-1)^{q_{E_1}(\operatorname{pr}_{E_1}\bar y)}.
\]

The finite Fourier sum over the anisotropic part of \(E_1\) is exactly \(128\mathbf1_{v=0}-8(-1)^{q(v)}\). Poisson summation, including the factor one half in \(\beta\), therefore gives

\[
\mathcal S:=2^{24m-2}(\beta|_{12m}S)
=16\Theta_{\ker}(\tau/4)-\Theta_\chi(\tau/4).
\tag{13}
\]

There is no missing signature phase: \((-i)^{12m}=1\). The constant coefficient of \(\mathcal S\) is fifteen. On a nonzero \(\iota\)-orbit, its two projection signs \(\chi_1,\chi_2\) occur twice each, so the signed sum is \(2(\chi_1+\chi_2)\in4\mathbb Z\). Consequently

\[
\mathcal S\in15+4q'\mathbb Z[[q']].
\tag{14}
\]

This uses the actual isometry of \(J\). It is stronger than the previously isolated scalar theta constraints.

Define \(K=C^2-64B^2\). The alternative odd-parity basis

\[
C B^{2a+1}K^{3m-1-a},\qquad 0\le a\le3m-1,
\]

has an integral unit triangular transition matrix to (7), with every off-diagonal entry divisible by sixty-four. Thus

\[
\beta=\sum_{a=0}^{3m-1}c_a C B^{2a+1}K^{3m-1-a},
\qquad c_a\in\mathbb Z,
\qquad c_a\equiv b_{2a+1}\pmod2.
\tag{15}
\]

Write \(B'=B(\tau/4)\), \(C'=C(\tau/4)\). Direct substitution in the theta transformations gives

\[
C|_2S=-\frac{C'+24B'}8,
\qquad
B|_2S=-\frac{C'-8B'}{64},
\qquad
K|_4S=B'(C'+8B').
\tag{16}
\]

For the last equality, the numerator is

\[
(C'+24B')^2-(C'-8B')^2=64B'(C'+8B').
\]

The total sign in every basis element is positive. Its factor before normalizing is \(2^{-12a-9}\); multiplying by \(2^{24m-2}\) and setting \(k=3m-1-a\) makes it \(2^{12(k-m)+1}\). Therefore

\[
\mathcal S=\mathcal U\sum_{k=0}^{3m-1}d_kz^k,
\tag{17}
\]

where

\[
\mathcal U=(C'+24B')(C'-8B')^{6m-1},
\quad
z=\frac{B'(C'+8B')}{(C'-8B')^2},
\quad
d_k=2^{12(k-m)+1}c_{3m-1-k}.
\tag{18}
\]

The coefficients \(d_k\) are initially rational. The series \(\mathcal U\) has constant coefficient one and is congruent to one modulo eight, because \(C'\equiv1\pmod8\). Its inverse is integral. Also \(z=q'+O(q'^2)\) has integral coefficients and leading coefficient one. Equations (14) and (17) now give

\[
\sum d_kz^k=\mathcal S/\mathcal U
\in15+4q'\mathbb Z[[q']].
\]

Successive comparison of the \(q'^k\) coefficients proves \(d_0=15\) and \(d_k\in4\mathbb Z\) for every \(k>0\). This comparison proves their integrality rather than assuming it. The required index \(k=m\) is in range for every \(m\ge1\), and (18) gives

\[
2c_{2m-1}=d_m\in4\mathbb Z.
\]

Equation (15) therefore proves

\[
\boxed{2\mid b_{4m-1},\qquad16\mid\mathcal R.}
\tag{19}
\]

There is no restriction to \(m=1\) in this argument. Its lattice-theoretic hypothesis is precisely the actual fourvolution exchanging the two orthogonal plus eight-spaces.

## Scope and review

The separately reviewed [general neighbor construction](2026-10-06-arithmetic-general-neighbor-review.md) establishes an actual higher-rank overlattice under the original hypotheses. The new cusp argument does not require a higher-rank complement-shell calculation on that neighbor.

For \(r=8\), the rank-sixteen exchange classification applies for every \(m\), so all the hypotheses above follow from the actual even fixed-form, zero second-glue, fourth-defect-one branch. Equation (19), the established dual-theta identity, and the established companion transfer settle that branch for every odd \(m\), with \(n=m+2\). No conclusion for arbitrary \(r>8\) is made.

The all-degree \(E_8\) theta formula, coefficientwise contraction, and reduction to \(b_{4m-1}\) were independently derived by Lacia and beta_modular. Lacia independently recomputed and passed the complete new cusp argument and then read back its saved source. The gaussian_beta_relation_review agent independently passed its coefficient interpretation, exact powers of two, and rational-to-integral triangular step; its separate focused algebra reviewer also passed. The [third-route saved-file review](2026-10-06-glue-higher-cusp-saved-review.md) then freshly read and passed both complete saved derivations, including the residue mapping and shell version. The arithmetic supervisor independently read and passed this complete audit. Final saved-source mathematical review: **PASS**. This note is frozen.
