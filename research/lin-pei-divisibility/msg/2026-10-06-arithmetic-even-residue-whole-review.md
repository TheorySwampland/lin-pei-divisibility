# Even residue whole-file review

Lacia freshly read the complete saved [ordinary-lattice residue note](../work/order-eight-even-fourth-residue.md), including all eleven displayed numbered assertions and the final polynomial simplification. The complete result passes. This review establishes the stated reduction, not the remaining ordinary-lattice congruence.

## Lattice and phase

The discriminant graph gives \(\pi_AQ=A+2A^*=J\). The even form on \(F/2\) makes the graph subgroup in \(A^*/A\) isotropic, so \(J\) is even. Its index \(2^{2r}\) exactly cancels the determinant \(2^{4r}\). Consequently \(Q^*\cap A_{\mathbb Q}=J\), and evenness of \(P\) gives the positive odd integer \(m=n-r/4\). The actual fourth shift \(w/4\) lies in \(Q^*\), so the pure-\(A\) slice is this actual lattice \(J\), with no residual shifted coset.

## Selected trace

The trace-four operator \(S\) is integral over \(\mathbb Z_{(2)}\) on the relevant momenta. Its ordinary momentum insertion has constant term \(C_X/6\), including the factor \(1/2\) in \(q_S\). The untwisted average has residue \(C_L/12\) modulo four, while each primitive square-twisted sector is four-divisible by \(D_2\ge16\).

For the selected fourth sector, equal-norm full momentum blocks have the same dimension before projection. The canonical square action exchanges each two-block pair and squares to one at integer grade, so the selected dimension equals one full block dimension. A mixed nonzero \(F,A\) signed orbit has four such pairs, proving its four-divisibility without prescribing an antipodal lift. The pure-\(A\) contribution is exactly one half of the full \(J\) momentum insertion at the critical integer grade. The statement is correctly restricted to that grade.

The selected oscillator estimate keeps the complementary eigenspace dimension after projection. The symmetric-power derivation trace is an integral multiple of \(\operatorname{Tr}S=4\). The complete fourth oscillator quotient is \(\theta_4^{-2r}\equiv1\pmod{32}\), and its vacuum shift agrees with the rank of \(J\). These facts give the fourth residue \(C_J/12\) modulo four.

## Divisor and polynomial

Combining actual sectors gives \(2\dim U_n-C_L-C_J\equiv0\pmod{16}\); ordinary lattice divisibility and the order-four divisor supply the factor three. The canonical tower therefore gives the claimed equivalence between \(12\mid\dim W_n\) and \(48\mid C_L+C_J\).

Lacia independently verified the [Eisenstein simplification](root-eisenstein-constant-residue-2026-10-06.md): \(E_4^3-1\) is divisible by 720 in the integral power-series ring, and \(\operatorname{CT}(E_2\Delta^{-k})=0\) exactly. The remaining product is integral, so no division by \(k\) enters the congruence. Thus \(C_X\equiv P_X(0)\pmod{720}\), and the polynomial criterion modulo 48 follows. The note correctly distinguishes these constants from ordinary seed critical dimensions.

Final mathematical and saved-file review: **PASS**. No numerical checker was needed or rerun.

## Companion theta observation

Lacia also passes the separate [companion theta observation](root-even-companion-theta-2026-10-06.md). A nonzero primitive-eighth component forces a fixing power to be \(0\bmod8\), or a negating power to be \(4\bmod8\). The latter cannot negate a simultaneously nonzero \(Q\)-component. Thus the mixed signed orbits have exactly sixteen elements. The pure-component correction counts zero once. Since \(E_4(2\tau)\equiv1\pmod{16}\), the completed companion satisfies \(\Theta_{L_c}\equiv\Theta_Q\pmod{16}\). Multiplying by integral Laurent series preserves the congruence, and the rank difference gives the exact factor \(\Delta^{r/4}\). This observation does not settle the binary-coupling residue.
