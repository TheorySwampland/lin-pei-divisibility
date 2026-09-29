# Research status

Started 2026-09-29. The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) have been read. The research objective remains a proof for every specified strongly rational holomorphic complex VOA, or an actual VOA counterexample satisfying all premises. No TMF lift is assumed.

## Exact target

Write

\[
Z_V(q)=q^{-n}\sum_{m\geq0}\dim V_mq^m,
\qquad D(n)=\frac{12}{\gcd(12,n)}.
\]

The target is \(D(n)\mid[q^0]Z_V\), equivalently \(12\mid n\dim V_n\). Its prime components are \(3\mid\dim V_n\) when \(3\nmid n\), \(4\mid\dim V_n\) when \(n\) is odd, and \(2\mid\dim V_n\) when \(n\equiv2\pmod4\). The case \(12\mid n\) is tautological.

## Current checkpoint

The [canonical partial report](../output/result.md) states the strongest reviewed conclusions. The universal problem remains unresolved. This checkpoint is research progress, not completion or a blocked state.

The main intrinsic result is \(24\mid k\dim V_n\) for every simple weight-one factor of affine level \(k\), with an integral-charge torus variant recovering every lattice case. The sufficient level criterion is \(\gcd(24,k_1,\ldots,k_s)\mid2n\). The full \(n=1\) case is already an unconditional literature theorem.

A separate conformal-factor criterion proves \(12\mid\dim V_n\) whenever the VOA contains a grading-preserving copy of the standard \(U_{3A}\) with quasiprimary conformal vector. The quasiprimary condition is automatic when \(V_1=0\). Actual counterexamples to universal factor existence are now established: a charge-48 lattice-inversion VOA has only integer-charge weight-two Virasoro vectors, and a charge-192 framed VOA has no \(3A\) factor. Both satisfy the target. Grade-specific spectral integrality remains useful beyond these particular rational factors.

Every genuine framed VOA has \(3\mid\dim V_n\), hence the full target when \(4\mid n\). For a frame with \(s\)-dimensional support code, the fixed bounds remain \(24\mid\dim V_n\) for \(s\le6\), \(12\mid\dim V_n\) for \(s\le7\), and \(6\mid\dim V_n\) for \(s\le8\). Elliptic-point evaluation gives \(3\cdot2^{\min(3,\max(0,8n-s))}\mid\dim V_n\), establishing the full target when \(s\le8n-a(n)\), where \(a(n)=\max(0,2-v_2(n))\). The actual relative extension signs now form a fully realized bilinear-twist family; its constants are explicit Walsh values. A known satisfying extension transfers the target to every extension with the same code when \(s\le8n-a(n)+1\). Absolute signs cannot be modeled by a single polynomial of degree at most three, as an actual \(E_8\) frame shows.

An actual framed involution chain reaches a lattice VOA, but every permitted reverse eigenspace has the original dimension modulo four, so choosing the reduction word does not improve the missing condition. The extended-doubling recognition theorem is now established at every central charge divisible by eight through an independently audited reconstruction. It proves \(12\mid\dim V_n\) for that family. A universal change to such a frame is false: 17 of the 56 charge-24 framed classes admit none.

Internal type-zero orbifold congruences preserve the \(3\)-primary part for order two, the full target for order five, and the \(2\)-primary part for orders three, seven, and thirteen, whenever the standard extension exists. The full target is now proved for **every prime-order lattice isometry whose standard lift has type zero**, including fixed vectors and order-doubled involution lifts. Integral fixed currents handle most cases; an invariant rank-four projection and twisted multiplicity handle the remaining order-three branch. The proven divisor is 12 for lattice-isometry order two, 24 for primes at least five, and 24 for order three when \(3\nmid n\). Order three always gives eight; the uncovered extra-three branch forces \(3\mid n\), when it is unnecessary. The fixed-point-free subfamily still has the stronger divisor 24 for every odd prime and every \(n\). Shifted lifts and composite-order lattice isometries remain outside this theorem.

The arithmetic route proves \(\operatorname{CT}P(j)\equiv P(0)\pmod{24}\), tensor closure, and now arbitrary finite-group permutation closure for satisfying seeds. The general result is \(\gcd(12,\operatorname{CT}f)\mid N\operatorname{CT}F_H(f)\); its proof constructs integral Jacobi lifts and preserves their integrality under the refined permutation sum. The stronger comparison refuted by \(S_9,j+1\) remains false. Formal positive Virasoro characters and symmetrized Ising invariants can still violate the target, and every finite arbitrary-group permutation tower of the formal seeds passes positive-primary tests. Actual framed-VOA multiplicity constraints exclude the exhibited Ising polynomial. These barriers identify missing realization constraints rather than actual counterexamples.

The actual Moonshine character has no nonnegative index-one Jacobi lift, so a universal refinement at the required index must allow signed cancellation. Canonical local integral sewing needs unimodular invariant pairings. A hypothetical charge-\(24n\) VOA with \(\dim V_2=1\) cannot have a self-dual degree-two form over \(\mathbb Z_{(3)}\) containing its conformal vector; this is an obstruction to that extra integral structure, not to the VOA's existence. Ordinary modular-category and line-bundle indices do not retain the required character coefficient.

## Investigation record

| Route | Assigned record | Question |
| --- | --- | --- |
| Modular arithmetic | [Derivation](modular-route.md), [review](arithmetic-review.md), [exact check](modular_check.py) | Polynomial reduction; all-weight formal Virasoro barriers, including \(V_1=0\). |
| Intrinsic VOA structure | [Current derivation](voa-route.md), [review](trace-review.md), [conformal factor](conformal-factor.md), [embedding obstruction](conformal-embedding.md) | Affine levels, integral currents, the \(3A\) criterion, and actual limitations of factor existence. |
| Construction | [Derivation](construction-route.md), [exact check](construction_check.py) | Mixed central charges; symmetric and regular cyclic closure. |
| Literature audit | [Audit](literature-audit.md) | Exact-class \(n=1\) theorem; lattice result; TMF scope; source discrepancy. |
| Permutation operation | [Formal tower](permutation-general.md), [all-group closure](permutation-closure.md), [comparison failure](permutation-congruence.md) | Full satisfying-seed closure via integral Jacobi lifts; the stronger comparison remains refuted. |
| Framed VOA | [Formal obstruction](framed-route.md), [local arithmetic](framed-arithmetic.md), [review](framed-trace-review.md), [elliptic evaluation](framed-parity.md), [sign family](framed-sign.md), [actual reduction](framed-orbifold.md), [reverse barrier](reverse-orbifold.md), [extended doubling](extended-doubling.md) | Divisibility by three; code bounds and transfer; actual Walsh family; lattice recognition. |
| Internal orbifold | [Cusp congruence](involution-route.md), [cusp check](cusp_check.py), [fixed-point-free family](lattice-prime-orbifold.md), [projection](lattice-projection.md), [projection review](lattice-projection-review.md), [general prime family](lattice-defect.md), [defect review](lattice-defect-review.md), [defect check](lattice_defect_check.py) | Prime components, order-five closure, and full standard-lift prime lattice coverage. |
| Conformal change | [Record](conformal-shift.md) | Admissible changes on the same vertex algebra preserve the character. |
| Higher genus | [Record](geometry-route.md), [integral refinement](geometric-integrality.md) | All-genus reduction; cancellation, pairing, and ordinary-index limitations. |

Each route owns separate files. The research lead integrates and commits explicit paths in natural batches; another route's unfinished file is not included accidentally.

## Next research question

1. **Framed 2-primary gap.** Prove the missing valuation of the specific Walsh values in [the sign-family note](framed-sign.md), using both partition geometry and the compatible reference phase. Every relative bilinear twist is an actual extension, so realizability is no longer missing within this fixed-code family. Direct sums of \(\operatorname{RM}(1,4)\) offer a concrete family with a known reference extension. A single low-degree absolute phase, arbitrary reduction-word choices, and a universal extended-doubling frame are all ruled out by actual examples or exact congruences. A sufficiently small different frame remains a separate possible route.
2. **Broader spectral and orbifold coverage.** Extend the new prime lattice theorem to shifted lifts or composite order, tracking integral fixed charges and inserted twisted traces. For general \(V_1=0\) VOAs, seek useful grade-specific spectra beyond the now disproved universal existence of the listed small conformal factors. Ordinary Virasoro spectra and first Griess trace identities alone remain insufficient.
3. **All-genus arithmetic.** Seek an integral or representation-theoretic refinement retaining graded coefficients. A required-index Jacobi lift must allow cancellation already for Moonshine; integral local sewing requires self-dual pairings, and that extra hypothesis can fail for hypothetical one-dimensional degree-two spaces. The ordinary modular category, characteristic-class formula, and divisor index do not supply the missing coefficient-sensitive construction.
4. **From closure to coverage.** Arbitrary permutation closure is proved; do not reopen it or the refuted stronger comparison. The Jacobi specialization image is exactly the desired arithmetic ideal, so an intrinsic signed lift would suffice but is not supplied by that equivalence. A generation theorem from covered seeds would be another sufficient input; none is assumed.

## Completion audit

| Requirement | Current authoritative evidence | Result |
| --- | --- | --- |
| Read the root entry in full and retain its target | Full entry read at launch; this record and report retain the fixed class, normalization, and universal quantifier | Satisfied |
| Organize independent routes and review important claims | Separate derivations, arithmetic and trace review, construction and geometry source audits | Satisfied for the recorded partial result |
| Preserve sources, failed routes, and reproducible checks | Linked route records, source locations, six exact computation scripts, and the refuted stronger permutation comparison | Satisfied for this checkpoint |
| Commit in natural batches with concurrent tasks in mind | Git history contains explicit-path source, arithmetic, current-algebra, and geometry batches | Satisfied for completed batches |
| Prove divisibility for every specified VOA | Framed \(2\)-primary cases beyond the code, transfer, and recognition bounds, plus general cases outside the current, projection, and orbifold families remain uncovered | **Incomplete** |
| Alternatively, construct an actual counterexample satisfying every premise | Only formal violating data have been obtained; no such VOA has been constructed | **Incomplete** |

No completion claim or blocked claim is justified. The next turn should continue from the questions above and inspect current files and Git state before relying on this checkpoint.

## Evidence rule

An integral, nonnegative modular function is a formal candidate, not an actual VOA. An assertion for physical CFTs is not automatically a theorem for the problem's VOA class. Conditional use of TMF must remain conditional. Finite coefficient checks verify implementations and examples, not the universal proposition.

Important derived claims require an independent proof audit before entering the canonical result. A final completion audit must cover the universal scope or every premise of an actual counterexample. The original conjecture is currently unresolved by this investigation.
