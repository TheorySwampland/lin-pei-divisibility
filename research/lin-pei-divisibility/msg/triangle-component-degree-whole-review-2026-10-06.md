# Component degree whole-file review

Reviewer: Lacia, geometry/triangle_review. Date: 2026-10-06. **PASS with no mathematical correction** after reading the entire saved [formal component-degree theorem](../work/order-eight-even-component-degree.md), including every hypothesis, all fifteen numbered displays, the complete transfer argument, and the Niemeier consequence. The reviewed file has SHA-256 `06ee32945a46119c3e75579eb17d1a51254c2ddd8e7ef3bbf9d3e703b44978e1`; subsequent review-status-only changes do not alter this verdict.

The full [entry](../ENTRY.md) was read first. The complete [author review](geometry-component-degree-author-review-2026-10-06.md), [actual-scope review](nodal-component-degree-actual-scope-review-2026-10-06.md), [single-coset source proof](duality-component-coset-degree-review-2026-10-06.md), and its [independent saved-file review](component-coset-degree-independent-review-2026-10-06.md) were then read. The frozen general weighted reduction, finite coupling, ordinary even residue, completed companion, dual-theta identity, and fixed-rank-eight theorem were checked as the established inputs to the assembled conclusion. No finite numerical test was used and no frozen file was modified.

## Actual statement

Equations (1)–(4) retain the complete actual order-eight setting: the original positive definite even unimodular lattice, odd positive \(n\), the actual type-zero lift and fixed shift, both pairing-content hypotheses, zero second glue excess, fourth defect one, and even rescaled fixed lattice. The global swapped pair is an explicit additional hypothesis. Its factor \(P_0\) has rank \(r\), whereas \(P_F\) has rank \(2r\).

The orthogonal decomposition of \(J\) is likewise explicit and actual, with positive-rank even unimodular components. No existence of such a decomposition for a general \(J\), invariance of its components, or alignment of the finite coupling is assumed or deduced. The strict sufficient inequality is exactly \(r+d_{\max}<24m\).

The established finite embedding has dimension \(2r\) inside the \(24m\)-dimensional space \(J/2J\), giving \(r\le12m\). Since \(8\mid r\) and \(m\) is odd, \(12m\equiv4\pmod8\), so equality is impossible. Thus \(r<12m\) is correct and proves the stated sufficient condition when \(d_{\max}\le12m\).

## Integral polynomial gate

For arbitrary positive rank \(d=8k\), the general-rank finite theta transformation has factor \(2^{-d/2}\) and phase \((-i)^{d/2}=1\). Its \(T\)-eigenvalues square to one; the indicated generators give trivial \(\Gamma(2)\) action. Rescaling by two gives weight \(d/2=4k\) on \(\Gamma_0(4)\), and positive definiteness gives holomorphy at the cusps.

The valence bound is precisely \(4k\cdot6/12=2k\). The \(2k+1\) monomials in (5) have distinct leading terms \(q^j\) with coefficient one. They therefore form a basis, and successive leading-coefficient subtraction proves both integrality and saturation for every integer divisor. This is sufficient to compare congruences of homogeneous polynomials at each fixed weight. It does not identify polynomials of different total degrees.

The nonzero half-coset series is integral by antipodal pairing, excludes the zero vector, and has the asserted norm-parity support. For the zero label, both \(\theta_0^X\) and \(C^{2k}\) have the same weight, and their difference has even Fourier coefficients. Saturation therefore proves (6) as a polynomial congruence, exactly as needed later for component products.

## Universal cusp degree gate

The normalization in (7) is correct: the original coset of \(2X\) has Poisson factor \(2^{-d}\), its dual is \(X/2\), and passing to \(\theta_a^X/2\) adds another factor \(1/2\). Thus multiplication by \(2^{d+1}\) gives the signed theta series with constant one. The signs of \(y\) and \(-y\) agree, so every positive coefficient is even. This part uses no fourvolution.

The exact transformations in (8), the integral units \(W,V\), and the monic integral coordinate \(z\) all agree with the frozen cusp normalization. The even and odd changes of basis are unit triangular over \(\mathbb Z\), and each off-diagonal term contains a factor sixty-four. Division by either stated prefactor preserves the form \(1+2q'\mathbb Z[[q']]\); substitution of the integral inverse coordinate then proves, rather than assumes, \(d_0=1\) and \(d_t\in2\mathbb Z\) for \(t>0\).

The two exponent calculations in (9) and (10) independently give

\[
\begin{aligned}
8k+1-12j&=12t-4k+1 &&(t=k-j),\\
8k+1-3-6(2j+1)&=12t-4k+4 &&(t=k-1-j).
\end{aligned}
\]

All transformed signs are positive. At the constant index, the coefficients are respectively \(c_k=2^{4k-1}\) and \(c_{k-1}=2^{4k-4}\). The first is always even. The second is even exactly when \(k>1\); at \(k=1\), the odd polynomial is exactly \(CB\). This is the required exception, and the formal note retains it.

For positive \(t\), an odd original coefficient makes the valuation of \(d_t\) equal to its displayed power-of-two exponent. Even integrality forces that exponent to be at least one, including when it was initially negative. In the even case this says \(3t\ge k\). In the odd case the exponent is \(4(3t-k+1)\), so the same integer condition follows. Both thresholds are therefore \(t\ge\lceil k/3\rceil\).

Modulo two, \(K_0=C^2\). The surviving degree bounds are consequently \(2\lfloor2k/3\rfloor\) in the even case and \(2\lfloor2k/3\rfloor-1\) in the odd case for \(k>1\). Both are at most \(\lfloor4k/3\rfloor=\lfloor d/6\rfloor\). The exceptional degree one at \(k=1\) has the same required bound. A zero reduction causes no exception. This proves (11) for every allowed rank, without checking only finitely many \(k\).

## Component support and critical coefficient

The full label in (12) is \(f(a,0)\), including its zero complementary component in the coupling description. Injectivity makes it nonzero whenever \(a\ne0\). The product in (14) is an exact orthogonal theta factorization, and dividing it by two leaves precisely \(2^{s-1}\) when \(s\) component labels are nonzero.

Thus every term supported on at least two components vanishes modulo two in the homogeneous integral basis. With exactly one nonzero component, the others contribute only their fixed-degree powers of \(C\), by (6). Applying (11) to that component and to \(P_0\) gives exactly (15):

\[
\deg_B\le\lfloor r/6\rfloor+\lfloor d_i/6\rfloor
\le(r+d_{\max})/6<4m.
\]

All summands have homogeneous degree \(r/4+6m\), and multiplication respects their unique representing polynomials. The quadratic isometry makes their two norm parities equal, so the weighted form has even exponent support and uses the same even basis as the frozen reduction. Therefore the coefficient eliminated is the actual \(b_{4m}\) in (13), not a coefficient after a change of weight or normalization. Its index is in range because \(r/4+6m>4m\).

The [general exchanged-factor reduction](2026-10-06-dyadic-general-swap-weighted-gate.md) explicitly proves \(8\mid\mathcal D\) and \(\mathcal D/8\equiv b_{4m}\pmod2\). Its pure term has already been eliminated using \(r<12m\); the formal theorem does not silently discard it. The new coefficient vanishing therefore gives \(16\mid\mathcal D\). Neither component invariance nor coupling alignment enters the support calculation.

## Companion transfer and boundary

The [completed companion](../work/order-eight-even-companion.md) retains \(Q\) and its action, hence \(A,J\), the fixed shift, and the actual residue hypotheses. Its order, type, and canonical character comparison are already established. The [dual-theta identity](2026-10-06-arithmetic-even-dual-theta-gate.md) has precisely the sign and modulus used here:

\[
C_{L_c}+C_J\equiv-\mathcal D\pmod{16}.
\]

Both ordinary constants are multiples of twenty-four. Thus \(16\mid\mathcal D\) implies divisibility of their sum by \(\operatorname{lcm}(16,24)=48\). The ordinary-residue equivalence supplies the companion's divisor twelve, and the established critical comparison modulo twelve transfers it to the original orbifold. This argument derives the companion divisor in the new family; it does not assume that divisor as a prerequisite.

For a Niemeier-component decomposition, \(d_{\max}=24\). Every odd \(m\ge3\) satisfies \(24\le12m\), so the new theorem applies for every actual allowed paired factor. At \(m=1\), the inequalities \(0<r<12\) and \(8\mid r\) force \(r=8\); the separate frozen [fixed-rank-eight theorem](../work/order-eight-even-rank-eight.md) has exactly the actual hypotheses required. The formal note correctly uses that theorem instead of asserting its strict component bound at this boundary.

For the \(D_{16}^{+}\) pair, \(r=16\), so the actual positive odd range begins at \(m=3\). The Niemeier-component subfamily is therefore covered directly. The theorem consistently leaves arbitrary undecomposed \(J\), an arbitrary unpaired \(P_F\), and the unrestricted D16 cusp parity outside its conclusion.

## Saved-file gate

Every part of the complete formal theorem passes, including its stated range and its return to the actual VOA. The two supplied whole-file reviews are consistent with this independent derivation, and the single-coset source has separately completed its independent saved-file gate. Lacia freshly read this entire saved review before reporting the verdict. The formal theorem may update its review status and proceed to the authorized joint batch without a mathematical amendment.

The additional [algebra review](2026-10-06-triangle-component-degree-algebra-review.md), [homogeneous filtration audit](2026-10-06-component-filtration-homogeneous-audit.md), and [actual-scope review](2026-10-06-triangle-cc-component-degree-scope-review.md) also passed and were read in full by Lacia and the geometry lead. These links were added solely for traceability after the mathematical gate; no mathematical content changed.
