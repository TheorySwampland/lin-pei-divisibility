# Sixteen-dimensional Pauli untwisted review

Reviewer: Lacia, geometry/duality_scan/frobenius_spanning_audit. Date: 2026-10-06. Independently read the complete final [untwisted character proof](duality-extraspecial-sixteen-untwisted-character-2026-10-06.md), including all fifteen numbered displays and the final twenty-four-divisibility statement, and the complete [Python script](../work/computation/extraspecial_sixteen_untwisted.py). The group average and critical coefficient had first been derived independently from the [proposal](root-extraspecial-sixteen-character-gate-2026-10-06.md), before receiving the author's script.

**Verdict: PASS. No mathematical or computational correction is required.** The result is the untwisted invariant contribution at \(n=6\); it is not the full magnetic-extension coefficient.

The explicit Pauli matrices give \(512\) group elements, with quadratic form \(u\cdot v\) on the quotient. The counts \(120\) anisotropic and \(135\) nonzero singular labels are correct. Every noncentral matrix has trace zero, and its square fixes whether its eigenvalues are equally many \(\pm i\) or \(\pm1\). On \(3n\) blocks, the multiplicity of each eigenvalue is \(24n\). Both lifts of a quotient label have the same determinant trace, giving exactly the multiplicities \(240\) and \(270\) in the average.

The exterior Fock trace uses \(48n\) creation operators at every positive half-integral mode, with vacuum fixed. The products are unshifted \(q^{L_0}\) traces, so their \(q^n\) coefficients require no additional vacuum-power adjustment. The center acts as fermion parity, proving equality of full \(G\)-invariants with even Neveu–Schwarz \(A\)-invariants. The denominator is therefore \(512\), or equivalently \(2\cdot256\) after parity projection. The spinor summand begins at conformal weight \(3n\), which is eighteen at the tested parameter, so it does not alter grade six.

The sign assignments are correct: the \(\pm i\) eigenvalue pair gives \(1+z^2\), while the \(\pm1\) pair gives \(1-z^2\). Thus (8) agrees with the independent group average. At \(n=6\), both plus/minus pairs have equal critical coefficients, and the reduction to \((A+255B)/256\) is valid.

The independent calculation summed all fifteen odd-part occupations of twelve with multiplicity \(288\), and all four odd-part occupations of six with multiplicity \(144\). Their grouped binomial expressions are exactly (12) and (13). They give

\[
A=548459154504255539904,
\qquad B=11213572800,
\]

and hence

\[
\frac{2A+510B}{512}
=2142418583452017984
=24\cdot89267440977167416.
\]

The coefficient is therefore even and zero modulo both twelve and twenty-four. This uses exact integer arithmetic, not division of a congruence by a nonunit.

The entire script was checked for truncation, the two logarithmic-derivative signs, exact recurrence division, conversion between half-step and integral-grade indices, and central parity cancellation. Its product and recurrence are separately implemented and compare all retained coefficients. The added occupation checks agree with the independently derived expressions. One final execution used only

~~~sh
uv run python research/lin-pei-divisibility/work/computation/extraspecial_sixteen_untwisted.py --n 6
~~~

It passed every check and reproduced all four critical trace coefficients, the Reynolds numerator, and the full grade-zero-through-six list in (15). No other parameter or frozen baseline calculation was run for this saved-file gate. The subsequent twenty-four-divisibility wording follows from the same exact integer and required no rerun.

The scope is correctly retained. The positive-\(n\) script option computes the untwisted representation invariant and does not establish magnetic-extension existence at every parameter. The proof does not calculate a twisted module, its projective centralizer projection, or a coherent magnetic character. At \(n=6\), the full extension's residue modulo twenty-four, and hence modulo twelve, remains determined by those additional twisted contributions. No assertion about their parity is certified here.

Only the source's review-status link remains to be updated before freezing this bounded calculation.
