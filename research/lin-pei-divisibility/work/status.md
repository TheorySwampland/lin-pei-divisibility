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

A separate conformal-factor criterion proves \(12\mid\dim V_n\) whenever the VOA contains a grading-preserving copy of the standard \(U_{3A}\) with quasiprimary conformal vector. The quasiprimary condition is automatic when \(V_1=0\). No full frame is needed, but existence of such a subalgebra is not universal here.

Every genuine framed VOA has \(3\mid\dim V_n\), hence the full target when \(4\mid n\). For a frame with \(s\)-dimensional support code, the fixed bounds remain \(24\mid\dim V_n\) for \(s\le6\), \(12\mid\dim V_n\) for \(s\le7\), and \(6\mid\dim V_n\) for \(s\le8\). A new elliptic-point evaluation gives \(3\cdot2^{\min(3,\max(0,8n-s))}\mid\dim V_n\), establishing the full target when \(s\le8n-\max(0,2-v_2(n))\). The residual large-code problem is an exact signed-count congruence for actual code-sector cosets. An actual involution chain reaches a lattice VOA, but every permitted reverse eigenspace has the original dimension modulo four, so choosing the reduction word does not improve the missing condition.

Internal type-zero orbifold congruences preserve the \(3\)-primary part for order two, the full target for order five, and the \(2\)-primary part for orders three, seven, and thirteen, whenever the standard extension exists. Every fixed-point-free prime-order lattice orbifold now satisfies the full target: divisibility by 12 for order two and by 24 for every odd prime. The former order-three gap is closed by an invariant rank-four Heisenberg projection whose spectral denominator is prime to three at the required grade.

The arithmetic route proves \(\operatorname{CT}P(j)\equiv P(0)\pmod{24}\), tensor closure, and now arbitrary finite-group permutation closure for satisfying seeds. The general result is \(\gcd(12,\operatorname{CT}f)\mid N\operatorname{CT}F_H(f)\); its proof constructs integral Jacobi lifts and preserves their integrality under the refined permutation sum. The stronger comparison refuted by \(S_9,j+1\) remains false. Formal positive Virasoro characters and symmetrized Ising invariants can still violate the target, and every finite arbitrary-group permutation tower of the formal seeds passes positive-primary tests. Actual framed-VOA multiplicity constraints exclude the exhibited Ising polynomial. These barriers identify missing realization constraints rather than actual counterexamples.

## Investigation record

| Route | Assigned record | Question |
| --- | --- | --- |
| Modular arithmetic | [Derivation](modular-route.md), [review](arithmetic-review.md), [exact check](modular_check.py) | Polynomial reduction; all-weight formal Virasoro barriers, including \(V_1=0\). |
| Intrinsic VOA structure | [Current derivation](voa-route.md), [review](trace-review.md), [conformal factor](conformal-factor.md) | Affine levels, integral currents, and the \(3A\) subalgebra criterion; precise missing cases. |
| Construction | [Derivation](construction-route.md), [exact check](construction_check.py) | Mixed central charges; symmetric and regular cyclic closure. |
| Literature audit | [Audit](literature-audit.md) | Exact-class \(n=1\) theorem; lattice result; TMF scope; source discrepancy. |
| Permutation operation | [Formal tower](permutation-general.md), [all-group closure](permutation-closure.md), [comparison failure](permutation-congruence.md) | Full satisfying-seed closure via integral Jacobi lifts; the stronger comparison remains refuted. |
| Framed VOA | [Formal obstruction](framed-route.md), [local arithmetic](framed-arithmetic.md), [review](framed-trace-review.md), [elliptic evaluation](framed-parity.md), [actual reduction](framed-orbifold.md), [reverse barrier](reverse-orbifold.md) | Divisibility by three for every frame; charge-dependent code bounds; exact residual signed count. |
| Internal orbifold | [Cusp congruence](involution-route.md), [exact check](cusp_check.py), [prime lattice family](lattice-prime-orbifold.md), [projection](lattice-projection.md), [review](lattice-projection-review.md) | Prime components, order-five closure, and complete fixed-point-free prime lattice coverage. |
| Conformal change | [Record](conformal-shift.md) | Admissible changes on the same vertex algebra preserve the character. |
| Higher genus | [Record](geometry-route.md) | All-genus geometric reduction; finite-genus and integrality limitations. |

Each route owns separate files. The research lead integrates and commits explicit paths in natural batches; another route's unfinished file is not included accidentally.

## Next research question

1. **Framed 2-primary gap.** Use the genuine extension signs in the finite partition counts of [the elliptic-point note](framed-parity.md) to prove the residual factor of two or four. Another route is to establish existence of a sufficiently small frame in the uncovered VOAs. Arbitrary choices of the reduction involution do not improve its reverse eigenspace residue; the all-reduction sum and the pointwise-frame commutator argument also stop at explicit barriers. The unrestricted scope of the extended-doubling classification remains a separate primary-source check recorded in [the reverse note](reverse-orbifold.md).
2. **Missing current and frame.** Find arithmetic structure for \(V_1=0\) VOAs without a known \(3A\) conformal factor. The new criterion makes actual subalgebra embeddings a concrete target. Ordinary unitary Virasoro spectra and first Griess trace identities do not alone supply the missing power of two. The formal \(J^n+1\) examples still show that full Virasoro multiplicities and absence of currents are insufficient.
3. **All-genus arithmetic.** Investigate an integral or representation-theoretic refinement of the established complex Teichmüller partition function. Generic complex sewing coefficients are contracted structure constants, not integer state counts. Genus-one stack invariance and complex factorization through genus four are too weak.
4. **From closure to coverage.** Arbitrary permutation closure is proved; do not reopen it or the refuted stronger comparison. The Jacobi specialization image is exactly the desired arithmetic ideal, so an unconditional VOA construction of a suitable integral Jacobi refinement would suffice but is not supplied by that equivalence. A generation theorem from covered seeds would be another sufficient input; none is assumed.

## Completion audit

| Requirement | Current authoritative evidence | Result |
| --- | --- | --- |
| Read the root entry in full and retain its target | Full entry read at launch; this record and report retain the fixed class, normalization, and universal quantifier | Satisfied |
| Organize independent routes and review important claims | Separate derivations, arithmetic and trace review, construction and geometry source audits | Satisfied for the recorded partial result |
| Preserve sources, failed routes, and reproducible checks | Linked route records, source locations, five exact computation scripts, and the refuted stronger permutation comparison | Satisfied for this checkpoint |
| Commit in natural batches with concurrent tasks in mind | Git history contains explicit-path source, arithmetic, current-algebra, and geometry batches | Satisfied for completed batches |
| Prove divisibility for every specified VOA | Framed \(2\)-primary cases beyond the new code bounds and general cases without suitable currents or conformal factors remain uncovered | **Incomplete** |
| Alternatively, construct an actual counterexample satisfying every premise | Only formal violating data have been obtained; no such VOA has been constructed | **Incomplete** |

No completion claim or blocked claim is justified. The next turn should continue from the questions above and inspect current files and Git state before relying on this checkpoint.

## Evidence rule

An integral, nonnegative modular function is a formal candidate, not an actual VOA. An assertion for physical CFTs is not automatically a theorem for the problem's VOA class. Conditional use of TMF must remain conditional. Finite coefficient checks verify implementations and examples, not the universal proposition.

Important derived claims require an independent proof audit before entering the canonical result. A final completion audit must cover the universal scope or every premise of an actual counterexample. The original conjecture is currently unresolved by this investigation.
