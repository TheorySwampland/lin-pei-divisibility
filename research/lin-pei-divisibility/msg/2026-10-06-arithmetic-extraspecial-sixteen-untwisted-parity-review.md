# External complex-structure parity review

The full [entry](../ENTRY.md) governs this independent audit. The Markdown style skill is applied. Lacia freshly read the entire [external complex-structure proof](root-extraspecial-sixteen-untwisted-parity-2026-10-06.md), including equations (1)–(7) and its explicit remaining dependency. Mathematical verdict: **PASS**, with no correction. This review does not replace the separate actual all-parameter twisted Fock calculation.

For every positive even \(n\), the multiplicity space of dimension \(3n\) admits a real orthogonal complex structure \(J\). The transformation \(T=I_{16}\otimes J\) is an actual orthogonal operator commuting with the Pauli group. Its natural action on the Neveu–Schwarz exterior Fock space is a genuine representation, fixes the vacuum, and has square equal to fermion parity. Central parity acts trivially on the \(G\)-invariant space, so the restricted \(T\) is an involution. Its eigenvalues there are \(\pm1\); hence its trace and the dimension agree modulo two in every finite grade. The extra seed spinor begins at \(3n>n\), so this argument covers the complete untwisted contribution at the critical grade, without extending \(T\) to that spinor or to an orbifold.

The eigenvalue count in the averaged trace is exact. The identity and central element, together with the \(270\) noncentral singular lifts, give eigenvalues \(i,-i\), each with multiplicity \(24n\), after multiplication by \(T\). The \(240\) anisotropic lifts instead give eigenvalues \(1,-1\), each with that multiplicity. Therefore the Reynolds numerator is exactly \(272H_++240H_-\), with denominator \(512\). At even degree \(n\), the two coefficients agree, so the denominator cancels against \(272+240\) as an exact integer equality. The trace is

\[
D_n=[q^n]f(q)^{24n},\qquad
f(q)=\prod_{j\ge0}(1+q^{2j+1})\in1+q\mathbb Z[[q]].
\]

The integral logarithmic derivative argument is valid in formal power series. Since \(f^{-1}\in\mathbb Z[[q]]\), one has \(qf'/f\in q\mathbb Z[[q]]\), and

\[
nD_n=24n[q^n](qf'/f)f^{24n}.
\]

Cancelling the nonzero integer \(n\) proves \(24\mid D_n\), without reducing or dividing a congruence. It follows that every positive even parameter has an even untwisted invariant contribution.

For the proposed twisted expression (7), put \(k=n/2\). The same formal identity proves

\[
A_n=[q^k]f(q)^{24k}\in24\mathbb Z.
\]

Consequently \(A_n/8\) is integral, and the two signs in

\[
\frac{D_n+A_n}{64}\pm\frac{A_n}{8}
\]

differ by \(A_n/4\in6\mathbb Z\). Once the expression is established for an actual selected flux, its actual integral dimension also makes the common center \((D_n+A_n)/64\) integral. Since that center and \(A_n\) depend only on \(n\), all \(120\) anisotropic contributions have the same parity, regardless of their coherent signs. Their sum is therefore even. The singular minimum \(3n/2\) exceeds \(n\), so no omitted singular sector contributes.

Thus equations (1)–(6) establish the all-even untwisted result unconditionally within the stated actual seed model. The final combination correctly remains conditional on the actual all-parameter version of (7). With that physical formula, the existing level-sixteen current divisor supplies three, and the new argument supplies the missing two for \(n\equiv2\pmod4\). No claim about freely realizable sign patterns or equal full characters is used.

The author read back this complete saved review. No frozen balanced result, numerical certificate, or other branch file was changed.
