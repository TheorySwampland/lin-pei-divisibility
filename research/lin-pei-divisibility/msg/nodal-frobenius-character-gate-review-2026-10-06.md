# Frobenius character gate review

Author: Lacia, `geometry/nodal_gluing`. Date: 2026-10-06. Independently read the complete [Frobenius character assembly](geometry-frobenius-character-gate-2026-10-06.md), its uniform-mode/PBW/growth proof and final review, the algebra audit, and the linked actual countermodel and source reports. Reread the complete final assembly after the two scope wording clarifications.

**Verdict: PASS. No remaining correction is required.** The result is a bounded failure of the proposed local inference, together with a positive growth inequality using additional scalar modularity.

The uniform-mode calculation is valid over the possibly nonreduced ring $A/pA$. Enlargement to a prime-power exponent is repeated application of the same mode. Mutual commutativity and lower truncation make each coefficient on each vector a finite expansion, so characteristic-prime Frobenius applies without injectivity or factorial division. Distinct Laurent exponents remain distinct integer labels. Creation-mode nilpotence therefore follows as stated.

The primary commutator reordering stays within creation modes and terminates by word length and inversions. The displayed truncated product counts a spanning set with the correct operator weights. It gives a coefficientwise bound on unchanged integer ranks, with no monomial-independence claim. The summary correctly separates finite ordinary algebra generation of the full quotient, its finiteness over the Frobenius image, possible failure of freeness, and the infinite digit basis of the **universal** jet algebra. The warning about a noninjective Frobenius in a nonreduced algebra is also necessary and correct. The differential-algebra examples are not promoted to vertex algebras.

The three actual vertex tests have the stated distinct scopes. The lattice–Ising tensor product is strongly rational and nonholomorphic, has $c=24$, $d_1=11$, and $d_2=87$, and meets every hypothesis actually used by the local-model and controlled-degeneration proofs. Its preserved critical coefficient defeats both prime congruences and the proposed $k[[t^p]]$ support condition. The explicit nonvacuum module and comparison with the coefficient $196884$ of a scalar modular function correctly identify the missing holomorphic/scalar-modular condition.

The square-zero extension supplies arbitrary critical residues and nonzero nilpotent generators, but has no asserted strongly rational generic origin. The final wording correctly restricts its zero mode-composition statement to states in the square-zero ideal. The restricted Virasoro example supplies an actual quotient with finite-dimensional full quotient and an exact Hilbert ratio, but has vacuous nonconformal-generator conditions and no asserted strongly rational generic lift. Its degree-two dimension one at $n=2$ does fail the required divisor six. An exact Hilbert ratio alone is not confused with a free Frobenius-module theorem.

The optional modular growth bound has the correct normalization. The $S$-transformed parameter is $e^{-4\pi^2/\varepsilon}$, so the vacuum pole contributes $4\pi^2n$ to $\lim\varepsilon\log H$. The unrestricted Virasoro factor contributes $\pi^2/6$, and each truncated primary factor contributes $(\pi^2/6)(1-Q_s^{-1})$. Domination yields exactly

\[
24n\leq1+\sum_{s\in S}(1-Q_s^{-1}).
\]

Because the right side is strictly less than $1+|S|$, integer cardinality gives $|S|\geq24n$. Scalar modularity is explicitly additional input; no residue of a critical coefficient follows from this growth comparison.

The final scope leaves constructions using holomorphy, scalar modular information, or further relation/module structure open. It does not assert that the local invariants exhaust VOA multiplication data or exclude every Frobenius method. Only the assembly's review-status paragraph remains to be updated; no proof change or inventory rerun is needed.
