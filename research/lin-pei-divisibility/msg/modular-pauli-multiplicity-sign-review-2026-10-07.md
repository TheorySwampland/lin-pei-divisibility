# Independent review of the full multiplicity-sign feasibility note

**Verdict: PASS.** The reviewer read the entire [thirteen-display note](modular-pauli-multiplicity-sign-feasibility-2026-10-07.md). Its actual group, lift, exact minima, complete anomaly, current statements, and three-primary transfer agree with an independent derivation. The real-sixteen reference and its cross-cocycle construction also pass; the transversality detail is recorded below. No correction is required.

## Actual action and minimum

The block volumes give a faithful $A\times E'$ action with $E'=\mathbb F_2^k/\langle\mathbf1\rangle$. Positive total volume, rather than scalar Spin $-1$, is the killed global element. Scalar changes of individual volume lifts preserve this quotient precisely when their total parity is even.

Multiplying a principal anisotropic block word by its volume reverses eight or sixteen quarter planes with scalar sign $+1$; this is an even Weyl sign change. Thus every mixed canonical anisotropic flux has minimum $3n/4$. Nonzero singular Pauli fluxes retain minimum $3n/2$. Pure sign weight $h$ gives exactly $(d/16)\min(h,k-h)$, and the two half-coordinate cosets allow either scalar Spin parity at that same minimum. The full type function is consequently $(n+\ell)q$. The complete elementary-two line detector and its distinct cubic coefficients prove precisely even $n$ and $\ell=0$ for full anomaly vanishing.

Positivity and the solvable fixed-point theorem establish the actual magnetic extensions. Full multiplicity signs remove every fixed skew current. For real thirty-two, all nonzero twisted sectors begin above weight one, so every coherent extension remains current-free. The real-sixteen singleton sector begins at one and needs a separate projection, as the source correctly notes.

## Real-sixteen reference

The half-spin character is $128$ at the identity, $16$ at an anisotropic label, and zero at a nonzero singular label. Both half-spin products vanish in the last case; their sum gives $16$ in the quarter case. Fourier inversion with the plus quadratic Walsh sum gives multiplicities eight for the trivial character, zero for a nonzero singular character, and one for an anisotropic character. Their total is $8+120=128$.

The source's reference has an actual lattice realization. Write $Q=D_8^{\oplus k}\cup((s,\ldots,s)+D_8^{\oplus k})$. This is exactly the $E'$-fixed lattice: each block must have even integer label sum. The lattice $P=(D_8^+)^{\oplus k}$ contains $Q$, and $P\cap D_{8k}^+=Q$. Indeed, a spinor pattern belongs to the original global lattice only when it is constant across all blocks. Thus $V_P$ is an actual magnetic extension for $E'$, transverse to the original electric gluing.

The canonical Pauli action extends blockwise to $V_P=V_{E_8}^{\otimes k}$. A single block has cyclic type $q$, so at even $k=3n$ its diagonal action has zero full anomaly. Its nonzero twisted minima are positive. An actual $A$-magnetic extension therefore exists by the same fixed-point and positive extension theorem.

For completeness, consider this successive extension over the common fixed VOA $U=V^{A\times E'}$. The intermediate $V_P^A$ gives an isotropic subgroup $J$ projecting bijectively onto the $E'$ flux subgroup. An electric character orthogonal to $J$ must be trivial on $E'$, so lies in $A^*$. In $J^\perp/J$, the final $A$-magnetic subgroup meets this remaining electric $A^*$ only at zero. Hence the final Lagrangian has no nonzero intersection with the original electric $(A\times E')^*$. Its order equals $|A\times E'|$, so its flux projection is bijective: it is a joint magnetic graph. This justifies choosing it as a coherent zero graph rather than independently prescribing ground phases.

All singleton ground vectors lie in the corresponding block-spinor part of $V_P$. The natural joint projection therefore retains precisely their trivial Pauli character, giving eight currents per block. Their bracket is in the fixed $\mathfrak{so}(16)$ subspace, which is zero, so these $24n$ currents are abelian.

## Cross cocycle and arithmetic

For a nonzero singular character $\xi$ and even $k$, the parity $p$ is well defined on $E'$. The displayed function $b((v,e),(w,f))=(-1)^{\xi(v)p(f)}$ is a genuine two-cocycle because its exponent is bilinear. Its alternating commutator shifts every singleton's selected Pauli character to $\xi$ while preserving its trivial $E'$ projection. That character has zero multiplicity in the entire singleton ground. All other sectors begin above one, proving the claimed real-sixteen current-free extension. This changes coherent data, not the scalar Spin lift.

The entire frozen finite-group elliptic congruence applies directly to each joint graph in its coherent magnetic labeling. The seed's level-one current criterion supplies three-divisibility, and the two-group order is invertible modulo three. Thus the source correctly retains the factor three after removing the final currents. It also correctly leaves parity open for $n\equiv2\pmod4$ and does not omit pure sign sectors from the critical grade.

The reviewer read this entire saved review back and found no correction. No new character calculation was performed.
