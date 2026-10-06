# Thirty-two-dimensional critical-character review

Lacia independently read the complete [character theorem](../work/extraspecial-thirty-two-character-divisibility.md), all sixteen numbered equations, and checked every normalization and residue case. **PASS, with no correction.** The complete thirty-equation [physical construction](fusion-extraspecial-thirty-two-anomaly-and-extension-2026-10-06.md), ten-equation [finite theorem](../work/extraspecial-thirty-two-finite-phase.md), its complete [independent certificate review](2026-10-06-beta-thirty-two-finite-phase-review.md), nine-equation [actual reciprocity proof](modular-extraspecial-thirty-two-ground-reciprocity-review-2026-10-06.md), complete [common-Cartan review](modular-extraspecial-thirty-two-common-cartan-review-2026-10-06.md), and [replication proof](root-pauli-untwisted-replication-2026-10-06.md) were also read in full. The established affine-level criterion was checked at its stated normalization. This review applies the Markdown style skill and opens no new research direction.

## Coefficient and untwisted normalization

The theorem's \(D_m\) is defined for positive \(m\), and \(A_n=D_{n/2}\) for every positive even \(n\). The logarithmic derivative of the integral unit \(f\) is integral, so cancellation of the positive integer \(m\) in the coefficient identity gives \(D_m\in24\mathbb Z\) exactly. This is a formal integral calculation, with no modular-form denominator.

At half-energy degree \(2n\), the \(48n\)-fermion identity coefficient is \(D_{2n}\). Every contributing exterior monomial has even fermion number, because all creation degrees are odd and \(2n\) is even. Thus central parity has the same coefficient. A noncentral singular real matrix gives the paired product \(f(-x^2)^{24n}\), and an anisotropic matrix gives \(f(x^2)^{24n}\). Their coefficients agree with \(D_n\) because \(n\) is even. There are two central elements and \(2046=2\cdot1023\) noncentral elements. Averaging over the actual group of order \(2048\) proves precisely equation (5), with denominator \(1024\).

The replication formula is also correctly transferred. Its two roots have product \(-t\), so the recurrence for their even power sums gives the positive \(2t^n\) term and the displayed integral coefficients \(c_{n,l}\). Taking constant coefficients is valid before division by two. For \(l\ge2\), the factor \(16^{2l}/2\) supplies at least \(2^{15}\). For \(l=1\), the constant-in-\(1/t\) term has factors \(n^2/2\), \(48^2\), and \(C_{n-1}\), with valuations at least \(1,8,3\). Here \(n\ge2\), so \(n-1>0\) and \(C_{n-1}\in24\mathbb Z\). The terms containing \(4096/t\) have even stronger bounds; negative powers of \(t\) simply have zero constant coefficient. Thus the estimate extends from the source's stated \(n\equiv2\pmod4\) case to **every positive even \(n\)**. Equations (6)–(7) and \(4\mid d_n^{\mathrm{untw}}\) follow.

## Actual branch and excitation trace

The canonical positive quarter chart has exactly the two ground momenta \(u,-u\), both with energy \(3n/4\) and current charges \(\pm N/4=\pm6n\). The second coset contains \(-u\), because its difference from \(s+u\) is the all-minus-one integer vector, whose coordinate sum is even. Each minimum is unique in its coset.

The actual centralizer action is an ordinary representation of \(A\). The subgroup \(H_v\) preserves the two ground lines, and any outside label exchanges them. Commutation therefore forces equal ground characters on both lines. Actual self-insertion gives \(\lambda_v(v)=e^{2\pi i3n/4}=(-1)^{n/2}\), exactly as in equation (9).

In quarter-energy units, the two creation series together have every positive odd degree, each with multiplicity \(N=24n\). The critical excess has degree \(n\). Since \(n\) is even, every monomial at this degree has even creation parity already. Thus the dimension is \(D_n\) **per branch**, with no extra factor of one half. The two branches supply the factor two in equation (11).

For \(w\in H_v\setminus\{0,v\}\), the vanishing real traces of \(w\) and \(vw\) imply zero complex trace in the complex structure supplied by \(v\). Its square is the scalar \(\sigma=(-1)^{q(w)}\), so the eigenvalues on each creation space occur in equal opposite pairs. Each such pair contributes \(1-\sigma x^{2d}\) at odd degree \(d\). This independently gives equation (10), including its sign \((-\sigma)^{n/2}\).

At critical excess, there are at most \(n\) creation operators. They move the charge by at most \(n\), so the two charge ranges are \([5n,7n]\) and \([-7n,-5n]\). An outside insertion reverses charge and has zero trace. The identity and self-insertion both have critical trace \(2D_n\), the latter because the critical weight is the integer \(n\). These facts verify every case in equation (11).

## Projection and reciprocal parity

The eigenspace projector in equation (12) averages over all \(1024\) elements of \(A\). Its selected character is alternating on the diagonal, so \(\chi_v(v)=1\). All coherent magnetic extensions in the physical construction satisfy this condition.

For \(n\equiv2\pmod4\), put

\[
G_v=\sum_{w\in H_v}(-1)^{q(w)+\ell_v(w)}.
\]

The two excluded terms \(w=0,v\) are both \(1\), since \(q(v)=\ell_v(v)=1\). Direct substitution into equation (12) gives

\[
d_v(c)=\frac{4D_n-2A_n(G_v-2)}{1024}
=\frac{D_n+A_n}{256}-\frac{A_nG_v}{512}.
\]

The descended eight-dimensional nonsingular quadratic form has quotient Gauss sum \(\pm16\), hence \(G_v=\pm32\). This proves equation (13) with the stated assignment of the larger value to the negative Gauss sum.

The actual reciprocal-ground theorem applies to every coherent normalization. Multiplying by the symmetric alternating bicharacter preserves reciprocity, so the corrected family has exactly the hypotheses of the finite classification. Its algebraic affine origin is not assumed to be physically selected. The independently reconstructed binary rank \(3924\), nullity \(44\), and alternating-image dimension \(44\) establish the complete classification used here. The resulting indicator \(q((P+T)v)\), summed over anisotropic \(v\), is the full binary sum of \(q(v)q((P+T)v)\). Its reduced degree is at most four in ten variables, so its total parity is zero. Therefore \(N_+(c)\) is even for every actual coherent choice.

The difference between the two candidate dimensions is \(A_n/8\in3\mathbb Z\). At least one candidate is an actual eigenspace dimension, since anisotropic labels and actual extensions exist. Subtracting this integral difference if necessary proves that \(d_{\mathrm{low}}=(D_n-15A_n)/256\) is integral, without requiring that both signs occur. Hence equation (14) is an even integer.

For \(4\mid n\), the corrected insertion character has value one on \(v\), and the excitation sign is identically one. Its full sum on \(H_v\) is \(512\) or zero. Subtracting the two distinguished elements gives

\[
d_v(c)=\frac{4D_n+2A_n(S_v-2)}{1024}
=\frac{D_n-A_n}{256}
+A_n\mathbf1_{S_v=512}.
\]

This is exactly equation (15). The common first term is integral because an actual dimension differs from it by either zero or the integer \(A_n\). Since \(A_n\) is even and there are \(496\) sectors, their total is even. This residue case requires no reciprocal-sign classification.

## Final divisor and numerical check

The singular minimum \(3n/2\) is strictly above the critical weight. Thus the untwisted and anisotropic terms exhaust that weight, proving evenness for every positive even \(n\). The actual current algebra always has a simple factor: its exceptional \(n=2\) level is \(64\), and its other levels are \(32\). The established criterion \(24\mid K\dim(W_c)_n\), with \(\gcd(24,K)=8\), gives the factor three. Combining the two coprime divisors proves equation (2), and \(12/\gcd(12,n)\mid6\) for every allowed \(n\).

A separate exact coefficient expansion using binomial products reproduced \(D_2=1128\), \(D_4=3331176\), \(A_2=24\), the untwisted value \(4380\), and the two anisotropic values \(3,6\). Hence equation (16) is \(4380+496\cdot3+3N_+=5868+3N_+\), with the stated even count. The same independent coefficient calculation for \(n=4,6,8,10,12\) checked the displayed integrality and replication congruences in both residue classes. These finite checks supplement the complete all-\(n\) arguments above.

The author read this complete saved review back. No correction is requested, no frozen predecessor was changed, and this bounded audit is complete.
