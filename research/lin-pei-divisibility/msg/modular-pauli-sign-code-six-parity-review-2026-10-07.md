# Whole review of the nine-block critical parity theorem

Lacia read the complete [seventeen-display proof](../work/pauli-sign-code-six-parity.md), including its general code hypotheses, all actual projector normalizations, arithmetic, and scope. The [seven-display physical audit](fusion-code-nine-critical-physical-audit-2026-10-07.md) was read in full, and its three physical formulas had also been independently derived before the final proof was written. This is the requested single independent entire-file review of the arithmetic theorem; no additional review lane or phase classification was opened.

**PASS, with one literal display correction completed.** The second and third summands of \(Q_2\), and the third summand of \(Q_0\), were missing their plus signs in equation (6). The author inserted all three; the reviewer read the corrected display and confirmed it. The numerical values and all mathematical conclusions were already correct.

## Coefficient and character

The color-rotation proof of \(O_{2^a}\in2^a\mathbb Z[[x]]\) is valid as a count of exterior basis occupations. A nontrivial stabilizer contains the order-two color rotation, which pairs equal occupations and forces even total degree. This proof does not confuse the signed linear permutation operator with the underlying basis count.

The one-block coefficients in (4) follow from the partitions into odd fermion energies. For example the degree-six coefficient is
\[
\binom{16}{6}+16\binom{16}{3}
+\binom{16}{2}+16^2=17344.
\]
The degree-five odd coefficient is \(\binom{16}{5}+16\binom{16}{2}+16=6304\).

The two finite sums in (6) give exactly \(97150976\) and \(163244736\), with residues \(0\) and \(192\) modulo \(512\). A parity pattern of weight at least four contributes a multiple of \(16^4\); every weight-two pattern contributes the same \(Q_2\). Therefore the congruence (7) holds for every sign character, without enumerating extension choices or using a particular code weight enumerator.

## Actual anisotropic projection

The paired ground lines and opposite current-charge intervals are the actual quarter-twisted Fock branches. The code signs act on each sixteen-dimensional complex block by its real scalar, so the parity-pattern multiplicities are honest \(B\)-character multiplicities. The outside Pauli insertions exchange the two nonzero charge intervals and have zero trace.

The self-insertion normalization uses the actual flux \(x=(v,b)\). Grouping the insertion cosets \((0,c)\) and \(x+(0,c)\) is correct because the coherent self operator is the identity at critical weight six and the selected magnetic character is one on \(x\). Equivalently, the raw insertion with Pauli label \(v\) shifts \(F_c\) to \(-F_{c+b}\); the actual ground character supplies precisely the compensating sign. Thus the factor \(4|B|m_a\) is correct for every flux mask.

For every other perpendicular Pauli label, the eigenvalues are balanced separately in each block. The raw excitation coefficient is \((-1)^{q(u)+1}A_6\), independent of every code sign, with \(A_6=59712\). The code Fourier sum removes these terms unless the corrected code character is trivial. In the latter case the self condition makes the quadratic form descend to the nonsingular eight-dimensional quotient, and its Gauss sum on \(v^\perp\) is \(\pm32\). This proves (11), with its exact factor \(256\), without a numerical ground-phase reference.

Now \(m_a\) for \(a\ne0\) is divisible by \(512\), while \(m_0+A_6\equiv192+320=0\pmod{512}\). Also \(A_6/16=3732\) is even. Each individual selected anisotropic critical space is therefore even. No relation among different fluxes is needed.

## Untwisted and pure-sign term

At NS degree twelve the fermion parity is already even, and the seed spinor is absent. Every nonzero Pauli insertion remains balanced in each real block after multiplying by a code sign. Its trace is \(D_6\), giving the exact average (13), with no extra GSO factor.

For the NS block series, every parity support of size at least four is divisible by \(32^4\). Coordinate separation excludes invariant supports of size two. In the unrestricted series the size-two coefficient has the common multiplicity \(\binom92=36\), so its contribution is divisible by \(36\cdot32^2\), hence by \(4096\). Consequently \(M-D_{12}\in4096\mathbb Z\), and division by \(1024\) preserves the asserted congruence modulo four. The frozen replication result supplies the old four-divisible dimension; it need not be recomputed.

The code minimum and complement symmetry leave only weight-three pure-sign classes at critical grade six. Their ground is one half-spin module of the ninety-six negative real fermions, of dimension \(2^{47}\), with no second branch or oscillator contribution. A pure insertion has trace zero or \(\pm2^{47}\); a nonzero singular Pauli insertion has trace zero; and the chiral-spin formula gives zero or \(\pm2^{24}\) for an anisotropic insertion.

The actual scalar comparison is controlled without unitarity of the VOA. The raw operator squares to a scalar sign on the chiral ground, while the coherent operator squares to one. Its comparison scalar is therefore a fourth root of unity. A nonzero actual involution trace is an integer, forcing that scalar to be real in the nonzero-trace case. Thus every selected trace retains the factor \(2^{24}\). Division by \(|E|=2^{10+s}\) gives (17); the elementary bound \(s\le8\) already makes this even.

## Scope and completion

The general code hypotheses are used exactly where stated. A specific code enumerator, Hamming bound, reciprocity theorem, and classification of coherent phases are unnecessary. All contributing fluxes are exhausted: untwisted, anisotropic, and weight-three pure-sign ground sectors. Combining their evenness with the actual joint construction's divisor three proves the claimed divisor six for every code and every coherent choice in the theorem. Current-freeness and unframedness are imported with precisely the hypotheses already checked by the structural source.

No universal coverage conclusion follows from this bounded theorem. The three missing plus signs in (6) have been corrected and the changed display read back. No correction remains. The complete mathematical proof and this saved review pass.
