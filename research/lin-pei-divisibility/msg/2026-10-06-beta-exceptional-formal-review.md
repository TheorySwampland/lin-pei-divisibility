# Exceptional-factor formal proof review

Lacia freshly read the complete saved [formal exceptional-factor theorem](../work/order-eight-even-exceptional-factor.md), including all fifteen displayed equations and the return to the actual orbifold. This review also freshly read the complete committed [rank-eight theorem](../work/order-eight-even-rank-eight.md), the [completed companion transfer](../work/order-eight-even-companion.md), the full entry, and the fixed problem. The earlier extension messages are preserved unchanged. The Markdown style skill is applied.

**Mathematical verdict: PASS.** The assembled theorem retains its full actual hypotheses and the additional global exceptional-factor condition. Its factor exchange is proved, and its separate invocation of the existing lattice cusp lemma is valid.

## Complete hypothesis

The formal statement explicitly requires positive definite even unimodular \(L\) of rank \(24n\), positive odd \(n\), an order-eight lattice isometry \(\nu\), a standard lift with fixed rational shift, and an actual order-eight type-zero automorphism \(g\). It also states the nonzero fixed lattice, full bilinear content eight for both fixed and negative lattices, zero second-glue excess, scalar fourth-twisted defect one, and evenness of \(K/\sqrt8\).

These are the actual assumptions used by the ordinary-lattice residue theorem and companion transfer. The additional global condition is \(P_F\cong E_8^{r/4}\). The notation \(s=r/4\), \(n=m+s\), with \(s\) positive even and \(m\) positive odd, agrees with those dependencies. The theorem does not replace the actual coupling by an abstract finite isometry, nor assert the global exceptional decomposition for all \(P_F\).

The companion keeps \(Q\), its action, the lattice \(J\), and the relevant shift. Its proved congruence transfers the critical divisor modulo twelve. The dual-theta identity evaluates \(C_{L_c}+C_J\) modulo sixteen, and the ordinary lattice factor three completes the residue modulo forty-eight. Thus the unweighted quantity \(\mathcal D\) in equation (5) is the correct target for the stated conclusion.

## Derived exchange

The proof of \((1-\sigma)P=V\) uses the actual maximal first-glue index, not just the involution. The quotient map to \(V/2V\) is well defined and injective: if \((1-\sigma)p=2v\), then \(p-v\) is fixed. Both groups have order \(2^r\), and the image of \(1-\sigma\) contains \(2V\). Surjectivity of the quotient map therefore proves the integral equality.

For \(v=(1-\sigma)p\) and \(u=(1+\sigma)p\), the eigenspaces are orthogonal and \(u+v=2p\). Hence

\[
\frac{v^2}{2}=2p^2-\frac{u^2}{2}\in2\mathbb Z.
\]

The second term is even because \(U/\sqrt2\) is even. This proves the missing negative parity. Both eigensublattices have minimum at least four, so both are rootless.

The intrinsic irreducible root components of \(E_8^s\) force \(\sigma\) to permute its factors. If a factor were preserved, its restricted involution \(t\) would have no fixed root. A generic negative eigenvector is regular because no root is perpendicular to its entire negative eigenspace. The automorphism \(-t\) fixes that vector and its chamber; the absence of an \(E_8\) diagram symmetry makes \(-t=1\). This puts all roots of that factor in \(V\), contradicting the proved negative parity. Therefore every factor lies in a two-cycle.

The displayed coordinate conjugacy turns each twisted exchange into the ordinary swap and transports the original quadratic map \(f\). No new discriminant extension or lattice decomposition of \(J\) is introduced.

## Exact contraction

The half-graph formula in equation (11) uses the complete label in \(J/2J\), with its \(H\)-component zero. The supplied coset definition makes this explicit. The three \(E_8\) coset series have the correct \(\tau/4\) scaling.

After removing terms containing a nonzero singular label, exactly \(a\) anisotropic labels supply the common factor

\[
2^a\mathcal A(\tau/4)^aE_4(\tau)^{s-a}.
\]

Their label tuples are in bijection with distinct \(J\)-cosets. The full union is stable under \(\iota\), and is zero-free when \(a>0\). Its norm-preserving orbits have four elements because \(\iota^2=-1\). Therefore every term with \(a\ge2\) is a multiple of sixteen. This includes supports lying in one exchanged pair and supports crossing several pairs.

The zero term is exactly \(E_4(\tau)^s\Theta_J(\tau)\). In the single-label stratum, the two halves of each pair have equal theta sums, so \(\mathcal T_1=2\sum_j\mathcal F_j\). Since \(E_4\equiv1\pmod{16}\), equation (13) follows with coefficient four. There is no missing binomial multiplicity or extra sum over \(H\).

## Invocation of the cusp lemma

The committed rank-eight proof explicitly establishes its lattice cusp lemma for every positive \(m\) from an actual fourvolution on a rank-\(24m\) even unimodular \(J\) and two orthogonal exchanged plus eight-spaces. Its opposite-cusp argument and triangular integral basis use no additional property of the original \(r=8\) lattice or its complement.

For each pair in the new theorem,

\[
H_j=H\perp\bigperp_{i\notin\{2j-1,2j\}}E_i
\]

is the full nondegenerate invariant complement. Consequently the same \(J,\iota,m\) satisfy every hypothesis separately for each \(\beta_j=\mathcal F_j/2\). Antipodal pairing proves integrality before any division or coefficient extraction. The existing lemma gives \(2\mid b_{j,4m-1}\), and its critical calculation gives the even integer in equation (14).

This application uses a lattice coefficient theorem. It does not require a separate VOA, a new lift, or a new orbifold attached to a factor pair.

Finally, multiplying the coefficientwise contraction by \(\eta^{-24m}\), taking the constant coefficient, and substituting \(\tau\mapsto4\tau\) gives exactly

\[
\mathcal D\equiv
8\sum_j\operatorname{CT}
\left[\Delta(4\tau)^{-m}\mathcal A(\tau)\beta_j(\tau)\right]
\equiv0\pmod{16}.
\]

The constant coefficient is unchanged by that substitution, including in the original common fractional-power ring. The established dual identity, companion transfer, and ordinary-lattice residue theorem then prove \(12\mid\dim(V_L^{\operatorname{orb}(g)})_n\) under the additional global \(E_8^{r/4}\) hypothesis.

## Review

The complete saved formal proof passes without mathematical correction. A separate focused reviewer also freshly read the complete formal file and committed cusp theorem, independently passed the actual hypotheses, derived exchange, per-pair invocation, exact theta factors, and return to the orbifold, and requested no correction. The author read back this complete review. Final saved-source mathematical verdict: **PASS**. No prior frozen file was edited and no enumeration was used.
