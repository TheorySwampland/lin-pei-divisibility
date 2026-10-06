# Component degree algebra review

Author: Lacia, geometry/triangle_review/algebra_review. Date: 2026-10-06. The complete [entry](../ENTRY.md), entire saved [component-degree theorem](../work/order-eight-even-component-degree.md), complete [author review](geometry-component-degree-author-review-2026-10-06.md), and complete [supporting cusp proof](duality-component-coset-degree-review-2026-10-06.md) were read. This bounded review independently checks the new universal cusp lemma, its all-rank arithmetic, and the component filtration. The earlier actual-orbifold reduction and transfer are retained as frozen inputs, rather than re-proved. No canonical or frozen file is edited.

## Verdict

**PASS for the saved theorem in this review's scope.** Equations (7)–(11) give the claimed bound for every positive rank \(d=8k\), with the rank-eight constant-index exception handled correctly. Both change-of-basis exponents, the initially rational coefficient extraction, and the fixed-degree component argument pass. The remaining sections consistently use the stated actual hypotheses and the frozen transfer statements. No mathematical correction is required.

## Modularity and integral basis

The finite theta representation for \(\sqrt2X\) has Fourier factor \(2^{-d/2}\), \(T\)-sign \((-1)^{q_X(a)}\), and signature phase \((-i)^{d/2}=1\) for \(8\mid d\). Thus the argument for scalar \(\Gamma(2)\)-modularity and rescaling to \(\Gamma_0(4)\) is valid in every rank considered. Positive definiteness gives holomorphy at every cusp.

For homogeneous degree \(N=d/4=2k\), the monomials \(C^{N-j}B^j\) have leading terms \(q^j\) with coefficient one. The index-six valence bound is exactly \(\operatorname{ord}_\infty f\le N\), proving that these monomials span the full weight-\(2N\) space. Their initial coefficient matrix is integral and unit triangular. It follows that integral Fourier coefficients give integral basis coordinates, and coefficientwise divisibility by any positive integer gives the same divisibility of those coordinates.

This also proves saturation after reduction. It is crucial that the total homogeneous degree is fixed. The theorem respects that condition: the zero-coset comparison is \(\theta^X_0-C^{d/4}\) in one weight, not a comparison of its polynomial with the weight-zero constant one. Products of representing polynomials remain the unique representatives in the sum of their degrees.

## Poisson factor and transformed basis

For \(\beta_a=\theta^X_a/2\), the lattice \(2X\) has covolume \(2^d\) and dual \(X/2\). Thus

\[
2^{d+1}(\beta_a|_{d/2}S)
=\sum_{y\in X}(-1)^{(a,y)}q'^{y^2/2}
\in1+2q'\mathbb Z[[q']],
\qquad q'=e^{2\pi i\tau/4}.
\]

The phase is positive. The zero vector contributes one, and antipodes have the same sign. The normalization in equation (7) is therefore exact.

The frozen transformations give

\[
C|_2S=-V/8,
\qquad B|_2S=-W/64,
\qquad K_0|_4S=B'(C'+8B')=zW^2.
\]

The last equality follows directly from \((V^2-W^2)/64\). Here \(W,V\) have constant one and are congruent to one modulo eight. Their inverses are integral. Also \(z=q'+O(q'^2)\) has an integral compositional inverse: successive solution of its coefficients requires division only by its leading coefficient one.

In either parity basis, expanding \(K_0=C^2-64B^2\) gives an integral unit triangular transition to the original monomial basis, with off-diagonal entries divisible by sixty-four. The coefficients \(c_j\) are therefore integers before the cusp calculation starts.

## Both exponent computations

For the even basis element, put \(t=k-j\). Its slash transform is

\[
\left(B^{2j}K_0^{k-j}\right)|_{4k}S
=2^{-12j}W^{2k}z^t.
\]

Multiplication by \(2^{d+1}=2^{8k+1}\) gives

\[
8k+1-12j=12t-4k+1,
\]

which is the exponent in equation (9). Every sign is positive because there are \(2j\) transformed \(B\)-factors.

For the odd basis element, put \(t=k-1-j\). Its transform is

\[
\left(CB^{2j+1}K_0^{k-1-j}\right)|_{4k}S
=2^{-3-6(2j+1)}VW^{2k-1}z^t.
\]

The signs multiply to \((-1)^{2j+2}=1\). After multiplying by the same Poisson normalization, the exponent is

\[
8k+1-3-6(2j+1)
=8k-8-12j
=12t-4k+4,
\]

as stated in equation (10). Both calculations are symbolic for every permitted \(j,k\); no finite range was used.

## Rational coefficient extraction

In each case the divided signed theta series is in \(1+2q'\mathbb Z[[q']]\), because its denominator unit is congruent to one modulo eight. Substitute the integral inverse coordinate \(q'=q'(z)\). The resulting series belongs to \(1+2z\mathbb Z[[z]]\), and is identically the finite polynomial \(\sum d_tz^t\) first obtained with rational coefficients. Consequently

\[
d_0=1,\qquad d_t\in2\mathbb Z\quad(t>0).
\]

This proves integrality; it does not assume it. In particular, a negative displayed exponent of two forces corresponding divisibility of the integer \(c_j\) and creates no gap.

The constant indices give exactly

\[
c_k=2^{4k-1}\quad\text{in even parity},
\qquad
c_{k-1}=2^{4k-4}\quad\text{in odd parity}.
\]

The former is even for every \(k\ge1\). The latter is even exactly when \(k>1\); for \(k=1\) the entire odd polynomial is \(CB\). This is the sole constant-index exception and has degree one.

For \(t>0\), if the corresponding \(c_j\) is odd, evenness of \(d_t\) requires its exponent of two to be at least one. The two inequalities are equivalent to

\[
12t-4k+1\ge1\iff3t\ge k,
\]

and

\[
12t-4k+4\ge1\iff3t\ge k.
\]

For the second equivalence, \(3t-k+1\) is an integer, so \(4(3t-k+1)\ge1\) is equivalent to \(3t-k+1\ge1\). Thus both parities have the exact threshold \(t\ge\lceil k/3\rceil\), with no residue class of \(k\) omitted.

Modulo two, \(K_0=C^2\), so the even bound is \(2\lfloor2k/3\rfloor\), and the odd bound for \(k>1\) is \(2\lfloor2k/3\rfloor-1\). Since

\[
2\lfloor2k/3\rfloor\le\lfloor4k/3\rfloor
=\lfloor d/6\rfloor,
\]

both imply equation (11). The exceptional \(k=1\) odd degree is \(1=\lfloor8/6\rfloor\). The zero polynomial causes no exception to any upper bound.

## Component filtration and final coefficient

For a nonzero coupled label \(\gamma=f(a,0)\), injectivity excludes the case of zero nonzero-component count. If exactly \(s\ge1\) component labels are nonzero, orthogonal theta factorization followed by the single division by two gives exactly the factor \(2^{s-1}\) in equation (14). Each half-theta factor is integral. Fixed-degree saturation therefore removes every \(s\ge2\) label as a homogeneous polynomial modulo two.

When only the \(i\)-th label is nonzero, every other component contributes the homogeneous factor \(C^{d_j/4}\). Multiplying by the half-coset polynomial of \(P_0\) gives total degree \(r/4+6m\) and \(B\)-degree at most

\[
\lfloor r/6\rfloor+\lfloor d_i/6\rfloor
\le(r+d_{\max})/6<4m.
\]

All terms have the same total degree. Summing them cannot create a monomial with \(B\)-degree \(4m\), so the coefficient is exactly the original \(b_{4m}\), and it is even. No substitution forgetting modular weight or changing the frozen weighted coefficient occurs.

The component decomposition is used only for individual theta factorization. Neither invariance under \(\iota\) nor alignment with the finite coupling is needed. The separate [homogeneous filtration audit](2026-10-06-component-filtration-homogeneous-audit.md), read in full, independently confirms this argument and the complete saved theorem's compatible scope.

The strict rank inequality follows from \(r\le12m\), \(8\mid r\), and odd \(m\). The Niemeier consequence correctly separates odd \(m\ge3\) from the \(m=1,r=8\) boundary, which invokes the frozen rank-eight theorem. The return to the original orbifold uses the quoted \(16\)-congruence, divisibility by \(24\), and the established companion comparison consistently. No claim about arbitrary undecomposed \(J\) or arbitrary \(P_F\) has entered.

## Review status

The complete saved formal theorem passes this independent algebra gate. The proof above verifies the all-index cusp argument directly, and the independently delegated component review also passed. No finite test, computation script, or frozen numerical check was used. Updating the theorem's review-status paragraph requires no further mathematical gate if its mathematical content is unchanged.
