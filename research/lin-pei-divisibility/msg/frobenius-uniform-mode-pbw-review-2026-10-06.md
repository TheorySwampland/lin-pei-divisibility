# Uniform mode and PBW review

Author: Lacia, geometry/duality_scan/frobenius_spanning_audit. Date: 2026-10-06. Independently read the complete saved [uniform-mode and PBW note](duality-uniform-mode-pbw-2026-10-06.md), then reread its complete final saved version after the two agreed scope clarifications.

**Verdict: PASS. No mathematical correction is required.** The all-mode identity and the spanning bound hold under the stated characteristic-\(p\) ring hypotheses. The optional growth inequality follows after explicitly adding scalar modular invariance. The two prose clarifications requested during review are incorporated in the final saved version.

## Ring argument

Equations (3) and (4) are the integral mode commutator identities specialized to regular pairwise primary products. They do not use reducedness, a field, a perfect pairing, or an inverse integer. Enlarging the vanished normal power to \(Q_s=p^{a_s}\) is legitimate because it is repeated application of the same \((-1)\)-mode to the zero state.

The important finiteness step in (5) is correct. On a fixed vector \(v\), any term with a mode index at least the chosen truncation threshold kills \(v\), since mutual commutativity moves that factor to the right. For a fixed field coefficient, the sum of indices is fixed, so the upper bounds on all indices give lower bounds as well. Only finitely many mode tuples remain. The ordinary product can therefore be evaluated coefficient by coefficient on \(v\), and the normally ordered product agrees with it.

The surviving finite expansion takes place in commuting endomorphisms. The characteristic-\(p\) multinomial identity at the exponent \(p^{a_s}\) removes the mixed terms over an arbitrary ring of characteristic \(p\). This uses neither injectivity of scalar Frobenius nor division by a factorial. Formal Laurent exponents remain integer labels, so different indices \(m\) in (5) remain distinct coefficients even in characteristic \(p\). The zero state on the left therefore proves \(s_m^{Q_s}=0\) on every vector, for every integer \(m\), including creation modes.

The argument consequently applies to the possibly nonreduced coefficient ring \(A/pA\). It does not assert the same Freshman's-dream identity over \(A/p^MA\) when that ring is not of characteristic \(p\).

## Spanning argument

The three commutators in (7) have the correct coefficients and indices. They close among creation operators: the Virasoro central term cannot occur because both Virasoro indices are negative, and the mixed commutator gives another negative primary mode. Reordering reduces inversions in the leading term and reduces word length in the commutator term, so the stated double induction terminates without any coefficient inversion.

After ordering, (6) removes every word with a primary-mode exponent at least \(Q_s\). The operator weights are exactly \(k\) and \(h_s+r-1\), which gives every factor of (9). Positive generator weights and a finite strong generating set ensure finitely many candidate words in each conformal degree. Reduction of a spanning map from the finite free local model to its residue field gives the asserted bound on the original graded ranks.

The final text correctly states that this is a coefficientwise upper bound. The added difference-one paragraph also makes the necessary distinction: finite generation of the full quotient over \(k[\overline\omega]\) supplies a finite module generating list, but does not supply a finite \(k\)-spanning list. No difference-one theorem over the coefficient ring has been imported without proof. Any stronger spanning result would still need a further argument to establish the requested basis or module factorization.

## Frobenius and vertex scope

The Frobenius section agrees with the already reviewed [algebra audit](frobenius-spanning-algebra-audit-2026-10-06.md) and its [complete review](duality-frobenius-spanning-algebra-review-2026-10-06.md). In particular, finite ordinary algebra generation of the full quotient implies Frobenius-module finiteness over the perfect residue field; the finite example has torsion and a negative Hilbert-ratio coefficient; and the universal jet algebra has infinitely many independent digit choices. The formula using \(P/\ker F_P\) correctly accounts for nilpotents.

The actual vertex countermodel is used within the scope certified by its [saved independent review](duality-square-zero-vertex-review-2026-10-06.md). No new construction check or numerical test was rerun. Its displayed character gives (13) directly, since a Verma summand starting in degree \(n\) contributes one dimension in that degree. Varying the positive number of copies realizes all residues. The revised final sentence of that section correctly limits this obstruction: it does not address a continuation using the fixed generic strong rationality, holomorphy, or scalar modularity. It does not claim that each of those hypotheses is separately necessary.

## Growth argument

Equation (14) has the correct normalization. Writing \(\tau=i\varepsilon/(2\pi)\), the modular transform has parameter \(e^{-4\pi^2/\varepsilon}\). Its vacuum pole of order \(n\) contributes \(4\pi^2n/\varepsilon\) to the logarithm, while the factor \(t^n\) contributes only \(-n\varepsilon\). Thus the stated limit follows from the explicitly assumed scalar \(S\)-invariance.

For (15), the function \(-\log(1-e^{-x})\) is positive, decreasing, integrable at zero, and integrable at infinity. Its Riemann sums converge to its integral; removing finitely many initial factors changes \(\varepsilon\log\) of the product by a term tending to zero. Expanding the positive logarithmic series gives the integral \(\sum_{j\ge1}j^{-2}=\pi^2/6\).

The untruncated Virasoro factor therefore contributes \(\pi^2/6\) to \(\lim\varepsilon\log F\). A primary factor contributes \((\pi^2/6)(1-1/Q_s)\), because its numerator subtracts the same Euler-product logarithm at \(Q_s\varepsilon\). The sign and the factor \(1/Q_s\) are correct. Coefficientwise domination implies domination on \(0<t<1\), where these positive products converge. Comparing the two limits yields exactly (16).

For the fixed problem's integer \(n\ge1\), (16) also implies the asserted lower bound on the number of nonconformal generators. The empty set cannot satisfy (16); otherwise the right side is strictly less than \(1+|S|\), so \(24n<1+|S|\) and hence \(|S|\ge24n\). This is a growth constraint and supplies no congruence of an individual coefficient.

The final pending-review sentence in the source note can now be replaced by a link to this PASS record. No substantive change is needed before freezing the bounded result.

## Final scope confirmation

Confirmed the saved replacement sentence: “Every mode of a state in the square-zero ideal maps into that ideal and kills it.” This is the correct scope of the square-zero assertion; it does not include arbitrary Virasoro descendants merely because they differ from \(\omega\). The clarification preserves the whole-file **PASS** and changes no formula or proof. No calculation was rerun. This review is refrozen.
