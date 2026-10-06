# D16 cusp synthesis final review

Reviewer: Lacia, `geometry/nodal_gluing`. Date: 2026-10-06. **Final saved-file verdict: PASS, with no remaining correction.** This is an independent read of the complete saved [final synthesis](geometry-d16-pair-cusp-gate-2026-10-06.md), its [author review](geometry-d16-pair-cusp-author-review-2026-10-06.md), and the complete expanded [neighbor derivation](2026-10-06-d16-neighbor-bridge-obstruction.md). The full coset proof, finite Fourier proof and review, and complete contraction proof and review were also read. The frozen residue and cusp identities are established inputs; their baseline proofs were not rerun.

## Complete synthesis

All twenty-one numbered formulas and the unnumbered neighbor conclusion pass. The actual global pair hypothesis and original dual graph are retained, with zero complementary components in the initial full-label theta sums. The opposite-cusp theta sums correctly run over all of $J$. The actual range is positive odd $m\geq3$; every algebraic critical index used also lies in its stated range for $m\geq1$.

The full rank-sixteen coset identities and class counts imply precisely the three surviving nonzero local reductions. Every nonzero coset theta series is even. For two nonzero labels, their product is invariant under exchange, so the actual free four-orbits provide the required additional factor four. This includes equal labels and does not require a single nonzero coset to be invariant. The root and singular single-label families give exactly synthesis (7).

The constant-term extraction uses $\Delta(4\tau)^{-m}$ after substitution. The integral divisibility $\mathcal D\in8\mathbb Z$ precedes the division by eight. Positive and negative powers of $\Delta$ leave exactly the root index $4m-1$ and singular index $4m-2$ modulo two.

The finite root transform counts root classes, with one half of the $480$-root sum. Its divisor is $16$, while the singular divisor is $128$. The Poisson factor includes the additional half from $\beta_X$ and the dual lattice $J/2$; no unitary finite-Fourier factor is inserted. The resulting normalized constants are respectively $15$ and $128$.

Both initially rational cusp coefficient sequences become integral through division by integral units and the monic integral coordinate. Antipodal pairing makes their positive-index coefficients even. At the root target, the multiplier is one, proving $b_{R,4m-1}$ even. At the singular target, the multiplier is $64$, so the remaining exact condition is $128\mid[z^{m+1}]G_S$. The combined weight-$12m+4$ identity contributes the same singular bit; its root contributions are already zero modulo $128$.

The four-orbit example uses the label $(0,a,0)$ in the declared order $H\perp E_1\perp E_2$ and gives the exact weight sum $258$. Its scope is correctly restricted to failure of termwise divisibility. The formal family in (20) has the stated weight, exponent support, and zero constant. Its original coefficient is $b^*_{S,4m-2}=1$, whereas its normalized cusp coefficient is $[z^{m+1}]G_S^*=64$. No coefficient positivity or actual theta realization is asserted. These examples do not refute the actual-lattice parity.

## Expanded neighbor dependency

The three markings in neighbor (7a) are the nonzero vectors of a totally singular plane in $v^\perp$, and each marks a split neighbor. In every binary stratum the specified marking pairs distinct elements of $S$ and preserves that stratum. The perfect matching therefore expresses $\mathbf1_S$ as a sum of pair-average rows. This coexists with its membership in the common kernel over $\mathbb F_2$; no contraction impossibility follows from that kernel.

For each edge $e=\{a,a+w\}$, the plane $K_w=\langle w,\bar\iota w\rangle$ has four elements. Expansion of the two plane rows gives twice the original edge row plus exactly the four cross-label terms in neighbor (12). Both right-hand numerators in (13) consist of distinct nonzero cosets stable under the actual order-four action. Consequently both quarter-normalizations are integral.

For the actual neighbor $J''_w$, the group $M_w=2J+2J''_w$ has four-element quotients over both $2J$ and $2J''_w$. The latter quotient is a singular plane: representatives are sums of twice a $J$-vector and the two orthogonal lifts of norm divisible by eight. A lift of $a$ lies in $J_{00}$ because $a$ is orthogonal to both markings. Thus the transferred row in neighbor (14) partitions exactly the same affine set. All its labels remain singular, so the normalized neighbor row and cross-label form have even exponent support.

Summing the exact edge equality gives

\[
\beta_S=\sum_e(\mathscr N_e-\mathscr C_e).
\]

The synthesis accurately retains the cross-label correction. Its quarter-normalization already uses the free orbit factor, and its local theta weight comes from the replaced single-$S$ contribution. The additional nonzero local theta factor from the original double-label contraction is absent. Therefore synthesis (7) does not justify discarding this correction. No critical-parity cancellation or full-graph theta equality is inferred from the neighbor construction.

## Final scope

The established result is the exact modulo-sixteen contraction, all-$m$ root-family closure, and the equivalence between the remaining actual singular parity and synthesis (17). The neighbor identity supplies a precise alternative expression for the same unresolved parity. The final text leaves further lattice constraints and higher two-adic neighbor arguments open, and claims neither a completed original branch nor a counterexample.

One wording clarification was requested and applied by the author: immediately after (21), the odd coefficient is now explicitly the original coefficient $b^*_{S,4m-2}=1$, since the immediately preceding cusp coefficient is $64$. This changes no formula or mathematical assertion. The reviewer then freshly reread the complete final saved synthesis and confirmed the clarification and every other section. No further correction remains. No source, frozen proof, or canonical file was edited by this reviewer.
