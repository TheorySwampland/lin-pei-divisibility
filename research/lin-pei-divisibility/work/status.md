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

A grading-preserving unital homomorphism from a standard Jordan VOA \(V_{\operatorname{Sym}_k,r}\), \(k\ge2\), into a strongly rational VOA forces \(r\) integral by a PBW-versus-modular growth argument. A weight-two algebra embedding alone does not supply this homomorphism. The exact quadratic trace at charge 48 has a weight-four primary correction; the actual lattice-inversion example makes that correction nonzero, excluding universal weight-four trace vanishing.

Every genuine framed VOA has \(3\mid\dim V_n\), hence the full target when \(4\mid n\). For a frame with \(s\)-dimensional support code, the fixed bounds remain \(24\mid\dim V_n\) for \(s\le6\), \(12\mid\dim V_n\) for \(s\le7\), and \(6\mid\dim V_n\) for \(s\le8\). Elliptic-point evaluation gives \(3\cdot2^{\min(3,\max(0,8n-s))}\mid\dim V_n\), establishing the full target when \(s\le8n-a(n)\), where \(a(n)=\max(0,2-v_2(n))\). The actual relative extension signs now form a fully realized bilinear-twist family; its constants are explicit Walsh values. A known satisfying extension transfers the target to every extension with the same code when \(s\le8n-a(n)+1\). Absolute signs cannot be modeled by a single polynomial of degree at most three, as an actual \(E_8\) frame shows.

An actual framed involution chain reaches a lattice VOA, but every permitted reverse eigenspace has the original dimension modulo four, so choosing the reduction word does not improve the missing condition. The extended-doubling recognition theorem is now established at every central charge divisible by eight through an independently audited reconstruction. It proves \(12\mid\dim V_n\) for that family. A universal change to such a frame is false: 17 of the 56 charge-24 framed classes admit none.

Every holomorphic simple-current extension of \((V_{\sqrt2E_8}^{+})^{\otimes3n}\) now satisfies the full target. Its polynomial constant obeys \(v_2(P_V(0))\ge\lceil n/2\rceil\), so \(24\mid\dim V_n\) for \(n\ge5\). This covers all relative Reed–Muller block twists and the extensions with smaller support; the proof uses a Boolean divisibility filtration stable under arbitrary binary linear substitutions. The \(n=1\) target uses the established charge-24 theorem.

The full maximal-isotropic extension space also yields an exact six-extension character identity. If every proper-support extension has constant divisible by \(m\), then for \(s\ge4\), all full-support extensions have one residue modulo \(m\), annihilated by two. One satisfying full-support seed transfers divisibility without a dimension bound. Independently reviewed arithmetic witnesses show that incidence, coordinate traces, ineffective fusion, complementary-support vanishing, and feasible support sizes still leave the final bit. Actual Ising multiplicities exclude those witnesses; they are not VOA counterexamples.

Internal type-zero orbifold congruences preserve the \(3\)-primary part for order two, the full target for order five, and the \(2\)-primary part for orders three, seven, and thirteen, whenever the standard extension exists. The lattice theorem now covers **every type-zero prime-order automorphism of a lattice VOA**, including rational shifts, fixed vectors, rooted lattices, and involutions whose shift cancels an order-four standard lift. The general normal form is source-audited. Integral fixed currents handle most cases; rank-four projection traces handle the large-defect order-three branch, while both small-defect branches force \(3\mid n\). For order two, the remaining fixed rank is at most two, putting all twisted states above grade \(n\); a rank-two projection supplies four. The proven divisor is 12 at order two, 24 at primes at least five, and 24 at order three when \(3\nmid n\). Order three always gives eight. Pure inner prime-order automorphisms give 24. The fixed-point-free odd-prime subfamily gives 24 for every \(n\). The earlier standard-lift order-doubling corollary additionally covers a particular order-four subfamily; general composite order remains open.

The arithmetic route proves \(\operatorname{CT}P(j)\equiv P(0)\pmod{24}\), tensor closure, and now arbitrary finite-group permutation closure for satisfying seeds. The general result is \(\gcd(12,\operatorname{CT}f)\mid N\operatorname{CT}F_H(f)\); its proof constructs integral Jacobi lifts and preserves their integrality under the refined permutation sum. The stronger comparison refuted by \(S_9,j+1\) remains false. Formal positive Virasoro characters and symmetrized Ising invariants can still violate the target, and every finite arbitrary-group permutation tower of the formal seeds passes positive-primary tests. Actual framed-VOA multiplicity constraints exclude the exhibited Ising polynomial. These barriers identify missing realization constraints rather than actual counterexamples.

The actual Moonshine character has no nonnegative index-one Jacobi lift, so a universal refinement at index \(n\) must allow signed cancellation. Canonical local integral sewing needs unimodular invariant pairings. A hypothetical charge-\(24n\) VOA with \(\dim V_2=1\) cannot have a self-dual degree-two form over \(\mathbb Z_{(3)}\) containing its conformal vector; this is an obstruction to that extra integral structure, not to the VOA's existence. Ordinary modular-category and line-bundle indices do not retain the required character coefficient.

A universal auxiliary tensor factor giving integral Jacobi lifts for all actual charge-\(24n\) VOAs must have index divisible by 12, so it cannot supply the missing required-index refinement in the nontrivial cases. The normalized balanced nonzero-mode product \(R^{2m}\) fails even the second-order anomaly identity. A weaker sufficient target is an intrinsic signed second moment with even integral constant term and anomaly \((m/6)E_2Z_V\), where \(m\equiv n\pmod{12}\). Standard BRST and chiral de Rham constructions have not supplied it.

Finite parameter-independent sums of ordinary one-point insertions cannot have that anomaly. A conditional construction uses products of odd-primary zero modes: integral characteristic polynomials imply even quadratic traces. Weight-seven primaries would suffice with normalization \(\sum b_i Z(a_i[1]a_i)=2n\Delta Z_V\), \(b_i\in\mathbb Z\), and integral characteristic polynomials through grade \(n+1\). Neither input is established universally. The corresponding normalization using only weights three or five modulo six is impossible for Moonshine tensor powers.

## Investigation record

| Route | Assigned record | Question |
| --- | --- | --- |
| Modular arithmetic | [Derivation](modular-route.md), [review](arithmetic-review.md), [exact check](modular_check.py) | Polynomial reduction; all-weight formal Virasoro barriers, including \(V_1=0\). |
| Intrinsic VOA structure | [Current derivation](voa-route.md), [review](trace-review.md), [conformal factor](conformal-factor.md), [embedding obstruction](conformal-embedding.md), [higher trace](higher-trace.md) | Affine levels, integral currents, the \(3A\) criterion, Jordan-VOA integrality, and actual higher-trace correction. |
| Construction | [Derivation](construction-route.md), [exact check](construction_check.py) | Mixed central charges; symmetric and regular cyclic closure. |
| Literature audit | [Audit](literature-audit.md) | Exact-class \(n=1\) theorem; lattice result; TMF scope; source discrepancy. |
| Permutation operation | [Formal tower](permutation-general.md), [all-group closure](permutation-closure.md), [comparison failure](permutation-congruence.md) | Full satisfying-seed closure via integral Jacobi lifts; the stronger comparison remains refuted. |
| Framed VOA | [Formal obstruction](framed-route.md), [local arithmetic](framed-arithmetic.md), [review](framed-trace-review.md), [elliptic evaluation](framed-parity.md), [sign family](framed-sign.md), [actual reduction](framed-orbifold.md), [reverse barrier](reverse-orbifold.md), [extended doubling](extended-doubling.md) | Divisibility by three; code bounds and transfer; actual Walsh family; lattice recognition. |
| Framed extension | [Block theorem](reed-muller-extension.md), [incidence](isotropic-incidence.md), [cutoff barrier](isotropic-cutoff.md), [incidence check](isotropic_incidence_check.py), [cutoff check](isotropic_cutoff_check.py) | All holomorphic \(V_{\sqrt2E_8}^{+}\) block extensions; conditional transfer and the exact multiplicity gap. |
| Internal orbifold | [Cusp congruence](involution-route.md), [cusp check](cusp_check.py), [fixed-point-free family](lattice-prime-orbifold.md), [projection](lattice-projection.md), [projection review](lattice-projection-review.md), [standard-lift theorem](lattice-defect.md), [defect review](lattice-defect-review.md), [defect check](lattice_defect_check.py) | Prime components, order-five closure, and the standard-lift order-doubling subfamily. |
| Shifted lattice orbifold | [Normal form](lattice-normal-form.md), [odd-prime proof](lattice-shift.md), [review](lattice-shift-review.md), [involution proof](lattice-involution.md), [shift check](lattice_shift_check.py) | Every type-zero prime-order lattice-VOA automorphism, with actual extensions and contributing twisted examples. |
| Conformal change | [Record](conformal-shift.md) | Admissible changes on the same vertex algebra preserve the character. |
| Higher genus | [Record](geometry-route.md), [integral refinement](geometric-integrality.md), [signed refinement](signed-refinement.md), [intrinsic second moment](intrinsic-second-moment.md) | Cancellation and pairing requirements; auxiliary-factor and one-point obstruction; conditional odd-primary construction. |

Each route owns separate files. The research lead integrates and commits explicit paths in natural batches; another route's unfinished file is not included accidentally.

## Next research question

1. **Framed 2-primary gap.** Extend the Boolean-filtration method beyond the now completed \(V_{\sqrt2E_8}^{+}\) block family, or combine exact Ising multiplicities with the six-extension transfer. The minimal-counterexample reduction leaves one common failing bit. Full incidence, complementary cutoff, and trace constraints do not remove it. Every relative bilinear twist is an actual extension, so arbitrary sign assignments are not the remaining issue. A sufficiently small different frame remains a separate possible route.
2. **Broader spectral and orbifold coverage.** Extend the all-prime lattice theorem to composite order, starting with order four and tracking the exact twisted-eigenspace projection. Shifted prime-order automorphisms are complete. For general \(V_1=0\) VOAs, seek grade-specific spectra beyond the disproved universal existence of the listed small conformal factors. Standard Jordan-VOA embeddings have integral parameter, but a weight-two algebra embedding does not imply such a VOA map. Universal vanishing of the weight-four primary correction is false.
3. **Intrinsic second moment.** Test the finite-grade weight-seven criterion: find arithmetic odd-primary zero modes and prove their bracket-one normalization with integral modular coefficients. One-point insertions cannot supply the anomaly; weights three or five modulo six alone cannot handle Moonshine tensor powers. A full Jacobi lift is stronger than necessary. Universal auxiliary factors cannot give the required Jacobi index when \(12\nmid n\), while the normalized balanced nonzero-mode product \(R^{2m}\) fails even the anomaly identity. No argument supplies the simultaneous normalization and arithmetic conditions for arbitrary VOAs.
4. **From closure to coverage.** Arbitrary permutation closure is proved; do not reopen it or the refuted stronger comparison. The Jacobi specialization image is exactly the desired arithmetic ideal, so an intrinsic signed lift would suffice but is not supplied by that equivalence. A generation theorem from covered seeds would be another sufficient input; none is assumed.

## Completion audit

| Requirement | Current authoritative evidence | Result |
| --- | --- | --- |
| Read the root entry in full and retain its target | Full entry read at launch; this record and report retain the fixed class, normalization, and universal quantifier | Satisfied |
| Organize independent routes and review important claims | Separate derivations, arithmetic and trace review, construction and geometry source audits | Satisfied for the recorded partial result |
| Preserve sources, failed routes, and reproducible checks | Linked route records, source locations, nine exact computation scripts, and explicit formal and arithmetic obstructions | Satisfied for this checkpoint |
| Commit in natural batches with concurrent tasks in mind | Git history contains explicit-path source, arithmetic, current-algebra, and geometry batches | Satisfied for completed batches |
| Prove divisibility for every specified VOA | Framed \(2\)-primary cases beyond the code, transfer, recognition, and block-extension theorems, plus general cases outside the current, projection, and orbifold families remain uncovered | **Incomplete** |
| Alternatively, construct an actual counterexample satisfying every premise | Only formal violating data have been obtained; no such VOA has been constructed | **Incomplete** |

No completion claim or blocked claim is justified. The next turn should continue from the questions above and inspect current files and Git state before relying on this checkpoint.

## Evidence rule

An integral, nonnegative modular function is a formal candidate, not an actual VOA. An assertion for physical CFTs is not automatically a theorem for the problem's VOA class. Conditional use of TMF must remain conditional. Finite coefficient checks verify implementations and examples, not the universal proposition.

Important derived claims require an independent proof audit before entering the canonical result. A final completion audit must cover the universal scope or every premise of an actual counterexample. The original conjecture is currently unresolved by this investigation.
