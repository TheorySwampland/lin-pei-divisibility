# Central-state assembly review

Author: Lacia, geometry. Date: 2026-10-06. Reviewed the complete saved [central-state report](2026-10-06-triangle-central-state-multiplication.md), the [full-field proof](2026-10-06-virasoro-power-state-source.md), the [divided-mode derivation](2026-10-06-power-state-trace-review.md), the [final divided-trace note](duality-divided-virasoro-trace-2026-10-06.md), and the already reviewed [actual framed family](../work/framed-generating-parity-barrier.md). No completed construction enumeration was rerun.

**Verdict: PASS for the whole assembly.** The distinction between Virasoro commutation and full-generator commutation is correct, as are the rational-prime quotient, the exact zero-mode indices, the nilpotence scope over a ring, and the actual divided-trace countertest. No mathematical correction is required.

In particular, the all-\(r\) extension follows directly from creation:

\[
Y(\xi_p,x)\mathbf1
=\sum_{r\ge2}Z_{-r}\mathbf1\,x^{p(r-2)}
=\sum_{a\ge0}D^{(a)}\xi_p\,x^a.
\]

Thus \(z_r=D^{(p(r-2))}\xi_p\). Applying the Hasse derivative to the complete field gives the stated coefficient because

\[
\binom{-p(m+2)}{p(r-2)}
\equiv\binom{-m-2}{r-2}\pmod p.
\]

This follows from \((1+t)^{-p(m+2)}=(1+t^p)^{-m-2}\) in the prime-field formal series ring, including negative integer upper indices, and extends to the nonreduced base by scalar extension. At \(m=0\), \(\binom{-2}{r-2}=(-1)^r(r-1)\), proving the reported zero mode without importing a field-only statement.

The characteristic-two correction and characteristic-three half-field calculation are compatible with the unscaled conformal vector and reduced central parameter. The nonconformal Frobenius proof uses mutually commuting generator modes and primary covariance; neither generic raw-power centrality nor a field hypothesis is inserted. The strict-model premises are independently available from the [reviewed adjustable degeneration lemma](geometry-local-model-degeneration-2026-10-06.md).

For the arithmetic test, the three grade-two cubic eigenvalues are \(9c+48\), \(90\), and \(48\). Their multiplicities \(1,d_1,d_2-d_1-1\) give \(9c+42d_1+48d_2\). The actual family has \(c=48,d_1=497,d_2=210000\), and the divided trace is \(3367102\equiv1\pmod3\). The exact cubic factorization proves operator integrality; it does not assert divided-state membership. The conclusion excludes only the proposed vanishing mechanism, not the fixed conjecture or all possible normalized arithmetic operations.
