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

Every genuine framed VOA now has \(3\mid\dim V_n\), hence the full target when \(4\mid n\). For a frame with \(s\)-dimensional support code, the stronger conclusions are \(24\mid\dim V_n\) for \(s\le6\), \(12\mid\dim V_n\) for \(s\le7\), and \(6\mid\dim V_n\) for \(s\le8\). An independently reconstructed chain of actual internal involutions connects every given framed VOA to a lattice VOA, but full \(2\)-primary preservation along its reverse steps remains unproved.

Internal type-zero orbifold congruences preserve the \(3\)-primary part for order two, the full target for order five, and the \(2\)-primary part for orders three, seven, and thirteen, whenever the standard extension exists. A separate actual family of fixed-point-free prime-order lattice orbifolds satisfies \(24/\gcd(24,p)\mid\dim W_n\); its only uncovered component is divisibility by three for order three when \(3\nmid n\), outside the already known \(n=1\) case.

The arithmetic route proves \(\operatorname{CT}P(j)\equiv P(0)\pmod{24}\), together with tensor, symmetric-product, and regular cyclic closure. Formal positive Virasoro characters and symmetrized Ising invariants can still violate the target. Every finite arbitrary-group permutation tower of the formal seeds passes positive-primary tests; the \(J^n+1\) towers also retain \(V_1=0\). Actual framed-VOA multiplicity constraints exclude the exhibited Ising polynomial. These barriers identify missing realization constraints rather than actual counterexamples.

## Investigation record

| Route | Assigned record | Question |
| --- | --- | --- |
| Modular arithmetic | [Derivation](modular-route.md), [review](arithmetic-review.md), [exact check](modular_check.py) | Polynomial reduction; all-weight formal Virasoro barriers, including \(V_1=0\). |
| Intrinsic VOA structure | [Derivation](voa-route.md), [review](trace-review.md) | Affine level and integral-current criteria; exact missing cases. |
| Construction | [Derivation](construction-route.md), [exact check](construction_check.py) | Mixed central charges; symmetric and regular cyclic closure. |
| Literature audit | [Audit](literature-audit.md) | Exact-class \(n=1\) theorem; lattice result; TMF scope; source discrepancy. |
| Permutation operation | [Symmetric case](permutation-route.md), [general case](permutation-general.md), [comparison failure](permutation-congruence.md) | Arbitrary-group formal tower; stronger comparison refuted by \(S_9,j+1\), while satisfying-seed closure remains open. |
| Framed VOA | [Formal obstruction](framed-route.md), [arithmetic](framed-arithmetic.md), [review](framed-trace-review.md), [actual reduction](framed-orbifold.md) | Divisibility by three for every frame; stronger code-dimension and local criteria; remaining \(2\)-primary gap. |
| Internal orbifold | [Cusp congruence](involution-route.md), [exact check](cusp_check.py), [prime lattice family](lattice-prime-orbifold.md) | Proven prime components, order-five closure, and actual lattice-orbifold coverage. |
| Conformal change | [Record](conformal-shift.md) | Admissible changes on the same vertex algebra preserve the character. |
| Higher genus | [Record](geometry-route.md) | All-genus geometric reduction; finite-genus and integrality limitations. |

Each route owns separate files. The research lead integrates and commits explicit paths in natural batches; another route's unfinished file is not included accidentally.

## Next research question

1. **Framed 2-primary gap.** Divisibility by three and the actual lattice/involution reduction are established. For larger support codes not covered by the local criterion, use compatibility among actual small-multiplicity sectors to obtain the missing factor of two or four. Alternatively control the negative eigenspace of the reverse involution, including its code-coset sector. The forward eigenspace bound cannot be substituted, and multiplication by two cannot be canceled modulo a power of two.
2. **Missing current and frame.** Find arithmetic structure operating for VOAs with \(V_1=0\) that need not be framed. The formal \(J^n+1\) examples show that imposing the complete Virasoro character and the absence of weight-one states still does not suffice. Tensoring with an \(E_8^3\) factor gives automatic positive-power-of-\(j\) congruences and loses the unknown polynomial constant. Internal order-five closure covers further actual constructions but supplies no universal generation theorem.
3. **All-genus arithmetic.** Investigate an integral or representation-theoretic refinement of the established complex Teichmüller partition function. Generic complex sewing coefficients are contracted structure constants, not integer state counts. Genus-one stack invariance and complex factorization through genus four are too weak.
4. **General permutation closure.** The stronger comparison \(N(\operatorname{CT}F_H(P(j))-O_H(P(0)))\equiv0\pmod{12}\) is now disproved by \(H=S_9,P=j+1\); do not continue attempting to prove it. The independently checked [counterexample](permutation-congruence.md) leaves closure for satisfying seeds open. Any further approach must use the seed divisibility essentially, and still needs a separate generation theorem to reach arbitrary VOAs.

## Completion audit

| Requirement | Current authoritative evidence | Result |
| --- | --- | --- |
| Read the root entry in full and retain its target | Full entry read at launch; this record and report retain the fixed class, normalization, and universal quantifier | Satisfied |
| Organize independent routes and review important claims | Separate derivations, arithmetic and trace review, construction and geometry source audits | Satisfied for the recorded partial result |
| Preserve sources, failed routes, and reproducible checks | Linked route records, source locations, five exact computation scripts, and the refuted stronger permutation comparison | Satisfied for this checkpoint |
| Commit in natural batches with concurrent tasks in mind | Git history contains explicit-path source, arithmetic, current-algebra, and geometry batches | Satisfied for completed batches |
| Prove divisibility for every specified VOA | Framed \(2\)-primary cases beyond the local criterion and general unframed cases remain uncovered | **Incomplete** |
| Alternatively, construct an actual counterexample satisfying every premise | Only formal violating data have been obtained; no such VOA has been constructed | **Incomplete** |

No completion claim or blocked claim is justified. The next turn should continue from the questions above and inspect current files and Git state before relying on this checkpoint.

## Evidence rule

An integral, nonnegative modular function is a formal candidate, not an actual VOA. An assertion for physical CFTs is not automatically a theorem for the problem's VOA class. Conditional use of TMF must remain conditional. Finite coefficient checks verify implementations and examples, not the universal proposition.

Important derived claims require an independent proof audit before entering the canonical result. A final completion audit must cover the universal scope or every premise of an actual counterexample. The original conjecture is currently unresolved by this investigation.
