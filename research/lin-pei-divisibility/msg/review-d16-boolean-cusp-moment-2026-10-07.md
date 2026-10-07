# D16 Boolean cusp independent review

Reviewer: Lacia, review geometry. Date: 2026-10-07. The full [entry](../ENTRY.md) governs this bounded review. The Markdown style skill is applied. This review reads the complete saved [Boolean cusp candidate](duality-d16-boolean-cusp-moment-2026-10-07.md), all twenty-four numbered formulas, and its actual return through the frozen [D16 gate](geometry-d16-pair-cusp-gate-2026-10-06.md), [coset saturation and cusp lemma](../work/order-eight-even-component-degree.md), [ordinary residue](../work/order-eight-even-fourth-residue.md), [dual-theta identity](2026-10-06-arithmetic-even-dual-theta-gate.md), and [completed companion](../work/order-eight-even-companion.md).

**Verdict: PASS.** The saved candidate proves its vector-valued singular critical moment and closes the actual paired \(D_{16}^{+}\) family for arbitrary allowed \(J\) and finite coupling. No numerical sample or rerun of an old computation enters this verdict. The candidate read here has SHA-256 `b0864663c0a40a7832c57a74fa162254fd0be8db7507555546f013b69fa59393`; later review-status edits do not affect the argument.

## Simultaneous integral datum

Candidate (1)–(8) use a full label of \(J/2J\), not merely a projection defining a union of cosets. This agrees with the frozen gate. The opposite-cusp Fourier transform sums over all \(y\in J\), weighted by the character of that full label. For rank \(24m\), the Poisson phase is \((-i)^{12m}=1\), the reciprocal covolume of \(2J\) is \(2^{-24m}\), and the half in \(\beta_a=\theta_a/2\) accounts for the additional factor two. Thus the normalization \(\mathcal R_a=2^{24m+1}\beta_a|S\) is correct, including at \(a=0\).

The units \(V,W\), cusp transformations, and integral coordinate \(z=q'+O(q'^2)\) are exactly those of the frozen lemma. A formal power series with integral coefficients and linear coefficient one has an integral compositional inverse. Division by \(W^{6m}\), followed by this inverse substitution, is an integral linear operation independent of the label. No rational denominator is introduced into the Boolean coefficients by either operation.

For a nonzero antipodal pair \(\{y,-y\}\), its contribution is twice the same character. Expanding that character as \(\prod(1-2x_i)\) supplies a factor \(2^{j+1}\) to every degree-\(j\) coefficient. The zero vector contributes only a label-independent series. At positive coefficient index, this contribution is even because \(W^{-6m}\equiv1\pmod2\); antipodal contributions are already even. Therefore the empty-support case and every nonempty-support case of candidate (8) hold. The argument establishes an integral coefficient relation across all labels; it makes no assertion that individual coset theta series are equal.

## Cusp parity and the zero label

The homogeneous saturation lemma gives integral coefficients for \(\beta_a\) when \(a\ne0\). Norm parity restricts the original \(B\)-index to the parity of \(q(a)\). Replacing \(C^2\) by \(K_0+64B^2\) is unit triangular over \(\mathbb Z\) and is the identity modulo two. This proves both integral basis changes and candidate (11).

The powers of two in candidate (9) and (12) can be checked directly. A singular term indexed by \(j\) has transformed denominator \(64^{2j}=2^{12j}\). With \(t=3m-j\), multiplying by \(2^{24m+1}\) gives

\[
2^{24m+1-12j}=2^{12(t-m)+1}.
\]

An anisotropic term \(CB^{2j+1}K_0^{3m-1-j}\) has denominator \(8\cdot64^{2j+1}=2^{12j+9}\). Putting \(t=3m-1-j\) gives

\[
2^{24m+1-(12j+9)}=2^{12(t-m)+4}.
\]

The signs are positive because each term contains an even total number of factors receiving the negative sign in the \(C,B\) transformations. Division by the appropriate unit then produces exactly the indicated powers of \(z\).

The zero label requires separate treatment, which the candidate supplies. Saturation proves \(\theta_0\equiv C^{6m}\pmod2\), so only the coefficient of \(C^{6m}\) in \(\beta_0\) is half-integral. In the changed basis,

\[
\frac12C^{6m}=\frac12(K_0+64B^2)^{3m},
\]

and every coefficient with positive \(B^2\)-index is integral. Its sole half-integral coefficient is \(c_0(0)=1/2\); the corresponding cusp index is \(t=3m\). This lies strictly beyond \(m+1\). Both \(c_{2m}(0)\) and \(c_{2m-1}(0)\) used in the proof are integral. Consequently \(K_{m+1}\) is divisible by \(2^{13}\) on every singular label, including zero. There is no exceptional zero-label term hidden in the later division.

For anisotropic labels, all coefficients \(d_t\) in candidate (12) are integers because they also arise by integral unit division and integral substitution. This remains valid when the displayed scaling exponent is negative. The identity \(V^2-W^2=64B'(C'+8B')\) gives \(V/W=(1+64z)^{1/2}\), with the unique constant-one square root. Its nonconstant coefficients are divisible by \(32\). Since \(d_m=16c^{\mathrm o}_{2m-1}\), candidate (14) follows.

## Uniform factor eight

The congruence \(2\chi\equiv2\pmod4\) makes \(K_m\pmod4\) constant on the label cube. Candidate (14) at one anisotropic point therefore proves divisibility by four everywhere. Integer finite differences then make every multilinear coefficient divisible by four.

Combining that uniform factor with candidate (8), the quotient \(K_m/4\pmod2\) has degree at most one. It vanishes on every anisotropic point. In a hyperbolic basis, for each basis direction one may select a different hyperbolic pair: the vector formed by that pair and its translate by the chosen basis direction are both anisotropic. Their differences span all of \(E\). Hence an affine function vanishing on the anisotropic set has zero linear part and zero constant. This proves the uniform factor eight and its coefficient version in candidate (15). Neither a fourvolution nor a special lattice decomposition is used here.

## Integer quadratic lift and corrected coefficient

Candidate (16) correctly uses the integer-valued zero-one lift of the quadratic form. Its degree over \(\mathbb Z\) can be sixteen. A product involving \(h\) distinct hyperbolic pair monomials has degree \(2h\) and coefficient of valuation \(h-1\), so the stated support-size bound follows. Replacing this function prematurely by an integer quadratic polynomial would invalidate the subsequent divisions; the saved proof does not do that.

For the inverse square root, the coefficient is

\[
u_j=(-1)^j\binom{2j}{j}16^j.
\]

Thus \(u_1=-32\), \(u_2=1536\), and \(u_3=-81920\) has valuation fourteen. All terms with \(j\ge4\) are divisible by \(2^{16}\) before even using the central binomial coefficient. Candidate (17) subtracts precisely the first two nonconstant terms required to match the inverse square root. On anisotropic labels,

\[
F=d_{m+1}-\sum_{j=3}^{m+1}u_jK_{m+1-j},
\qquad 2^{16}\mid d_{m+1}.
\]

The last possible coefficient \(K_0(a)=1\) is integral, so it does not spoil the valuation-fourteen bound on the tail. Together with the singular calculation, this proves candidate (19)–(20): \(F\) is divisible by \(2^{13}\) everywhere, and its quotient vanishes modulo two on every anisotropic label. Finite differences justify division of the multilinear polynomial itself; pointwise divisibility is not being confused with divisibility in an unrelated polynomial representation.

## High degree and moment

For a contribution to support size at least fifteen in a Boolean product, let the original support sizes be \(a_0\) and \(b_0\). Replacing repeated variables by one variable only decreases their total degree, so \(a_0+b_0\ge15\), including all overlapping-support cases. The valuations are therefore at least

\[
4+\lceil a_0/2\rceil+\max(3,b_0+1)\ge14
\]

for \(32QK_m\), and at least

\[
9+\lceil a_0/2\rceil+b_0\ge17
\]

for \(1536QK_{m-1}\). The first minimum is attained at boundary cases such as \((a_0,b_0)=(14,1)\) or \((12,3)\); these still give fourteen. The second bound follows from \(\lceil a_0/2\rceil+b_0\ge\lceil(a_0+b_0)/2\rceil\ge8\). The use of the positive-index estimate for \(K_{m-1}\) is legitimate since \(m\ge3\). The direct \(K_{m+1}\) contribution has valuation at least sixteen in those degrees. Addition of contributions cannot lower their common divisibility.

After the established division by \(2^{13}\), the resulting polynomial \(f\) consequently has degree at most fourteen over \(\mathbb F_2\). Multiplication by an arbitrary linear functional has degree at most fifteen on the sixteen-dimensional cube. Every such monomial has an even number of nonzero evaluations, so its total sum is zero. Anisotropic points contribute zero by construction; the zero label contributes zero because the linear functional vanishes there. Candidate (11) identifies every remaining value with the stated critical coefficient. Nondegeneracy is not needed to pass from all linear functionals to zero in \(E\); ordinary finite-dimensional duality suffices. This verifies candidate (22) and the vector identity (3).

## Actual return and scope

The frozen D16 setup supplies the required plus-type subspace \(E_1\) and identifies the relevant support as \(S=\{a:q(a)=0,\ b(v,a)=1\}\). The moment theorem therefore makes \(b_{S,4m-2}\) even. The root critical coefficient is already even by the frozen gate, whose integral identity then gives \(16\mid\mathcal D\).

The completed companion retains \(Q,A,J\) and the actual residue hypotheses. The frozen dual-theta identity gives \(C_{L_c}+C_J\equiv-\mathcal D\pmod{16}\). Each ordinary lattice constant is divisible by twenty-four; hence their sum is divisible by forty-eight. Applying the ordinary residue theorem to the actual companion gives the divisor twelve for its critical orbifold dimension. The completed-companion comparison transfers that divisor to the original actual orbifold. This is exactly candidate (24).

The additional paired isometry has \(r=16\), so \(m=n-4\). The ordinary hypotheses make \(m\) positive odd, and the two rank-sixteen finite factors exclude \(m=1\); thus the required \(m\ge3\) holds. No orthogonal decomposition of \(J\), preservation of hypothetical factors, special finite coupling, or neighbor transfer is assumed. The Boolean moment theorem itself has the broader stated range \(m\ge3\) and does not require a fourvolution. The actual conclusion remains the specified paired D16 order-eight subfamily; it does not assert the full Lin–Pei conjecture or the arbitrary paired-factor case.

## Formal assembly

Lacia also read the entire new [formal theorem](../work/order-eight-even-d16-pair.md), all fifteen numbered formulas and all prose, at SHA-256 `3808e6e59be8bbb7e5ba6461d517b42964b2f72c3e7eeb4aaee4cef311a16853`. The mathematical verdict was PASS, with one TeX correction: formula (14) needed `=\operatorname{CT}` in place of `=operatorname{CT}`. The author made that single correction, and Lacia read back the corrected formula and its surrounding return argument. **Final saved-assembly verdict: PASS.** No mathematical correction or further verification remains; subsequent review-status and link updates are editorial.

The actual theorem retains all ordinary even defect-one hypotheses and the global paired isometry. Its signed-coefficient proof contains the zero-label argument, anisotropic square-root relation, finite-difference divisions, uniform factor eight, integer quadratic lift, and support-overlap valuation bound in the same valid order as the complete source. Formula (12) states the lower-bound minimum; for the relaxed support-size inequalities its minimum is indeed fourteen at the listed small values of the second support size. Only positive coefficient indices invoke the antipodal degree estimate. The final moment and both constant congruences agree with the source and the frozen return. The shorter organization drops no needed integrality premise or actual-orbifold hypothesis. The conclusion remains exactly the paired D16 family with arbitrary allowed fourvolution lattice and coupling.

## Review record

The sole delegated reviewer read the entire saved candidate and independently passed the [Boolean coefficient, degree, and moment argument](d16-boolean-degree-independent-audit-2026-10-07.md), including arbitrary support overlap, integer finite differences, and the zero-label exclusion. Lacia read that complete saved audit and agrees with its scoped verdict. Its accepted cusp inputs were checked independently above; it did not replace the whole-proof or actual-return review.

Lacia independently checked the complete saved candidate and all required return hypotheses before writing this report, then read this complete report. No mathematical correction is required. Only this new review file was written; no frozen proof, canonical result, or repository instruction was changed.
