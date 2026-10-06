# Cyclic comparison through one EE8 involution

This records a bounded comparison gate for the [even-form continuation](2026-10-06-arithmetic-even-defect-next.md). The [local replacement](2026-10-06-dyadic-even-hermitian-gate.md) supplies mutually orthogonal \(EE_8=\sqrt2E_8\) summands. Its local and same-\(Q\) conclusions have passed [independent review](2026-10-06-even-hermitian-extension-review.md). The compatible individual involution lifts and the neighbor comparison below are separate issues.

## Lattice involution

Let \(M\cong\sqrt2E_8\) be one displayed summand of the primitive eighth-root lattice. The lattice map \(t\) that negates \(M\) and is the identity on its perpendicular preserves the unimodular graph completion: inversion acts trivially on \(M^*/M\), which is elementary two-primary. It commutes with \(\nu\), since the chosen negative-four-cycle action preserves \(M\).

This establishes commuting lattice isometries. It does not, by itself, establish commuting VOA lifts. If a standard lift of \(t\) is used individually, its doubling sign is trivial. Indeed, for \(x\in L_c\) and \(p=\pi_Mx\in M^*\),

\[
B(x,tx)=x^2-2p^2\in2\mathbb Z,
\]

because \(p=c/\sqrt2\), with \(c\in E_8\), and \(2p^2=c^2\) is even. Its unshifted twisted vacuum weight is \(8/16=1/2\), and its scalar twisted defect is one. Thus the individual standard involution is actual order two and type zero. Simultaneous compatibility with the given \(g\) remains necessary.

## Conditional equality on the original seed

Suppose that an actual involution \(\tau\) lifting \(t\) has been chosen such that

\[
\tau g=g\tau,\qquad \tau|_{V_K}=1.
\tag{1}
\]

Then \(g\tau\) has actual order eight and type zero, and

\[
\boxed{
\operatorname{ch}\bigl(V_{L_c}^{\operatorname{orb}(g\tau)}\bigr)
=\operatorname{ch}\bigl(V_{L_c}^{\operatorname{orb}(g)}\bigr).}
\tag{2}
\]

For even \(j\), \((g\tau)^j=g^j\) exactly. For odd \(j\), the isometry on the selected \(M\)-block changes from \(\nu^j\) to \(-\nu^j=\nu^{j+4}\). Its primitive eighth-root eigenvalue multiplicities are unchanged, while all other blocks are identical. Its fixed lattice remains \(K\), and (1) preserves the full phase there. Thus every ordinary seed twining function agrees, including the untwisted character.

For the generator, the fixed momentum shift and oscillator eigenvalues also give the same twisted ground weight. Its isometry has order eight, while commutation in (1) gives \((g\tau)^8=1\), so its actual order is eight and its type is zero. Positivity follows from the same nontrivial moving profiles. Canonical modular covariance then matches all pairs and proves (2).

Equation (2) is a comparison between two cyclic actions on the **original seed**. It does not compare that character with an action transported to the \(\tau\)-orbifold.

## Required mixed trace

The following identity makes the remaining distinction explicit. Assume, in addition to (1), a coherent anomaly-free action of

\[
G=\langle g,\tau\rangle\cong C_8\times C_2
\]

and the corresponding actual iterated orbifolds. These are hypotheses for this calculation, not conclusions asserted from the commuting lattice isometries. Put

\[
H_0=\langle g\rangle,\qquad
H_1=\langle g\tau\rangle,\qquad
H_2=\langle g^2,\tau\rangle,\qquad
J=\langle g^2\rangle.
\]

Let \(Z_H\) denote the coherent \(H\)-orbifold character, and let \(S_{\mathrm{gen}}\) be the sum of the joint trace functions over all ordered pairs generating \(G\). Then inclusion-exclusion gives

\[
16Z_G=8Z_{H_0}+8Z_{H_1}+8Z_{H_2}-8Z_J+S_{\mathrm{gen}}.
\tag{3}
\]

Indeed the three \(H_i\) are exactly the index-two subgroups. Their pairwise intersections are \(J\). Every nongenerating ordered pair lies in an index-two subgroup, while each generating pair lies in none. A pair in \(J\times J\) is counted three times in the subgroup sum and needs a correction by twice its sum. There are 96 generating ordered pairs, obtained from the six ordered bases of \(G/2G\cong\mathbb F_2^2\), with sixteen lifts each.

Using (2), equation (3) becomes

\[
\boxed{
Z_G-Z_{H_0}
=\frac{Z_{H_2}-Z_J}{2}
+\frac{S_{\mathrm{gen}}}{16}.}
\tag{4}
\]

If an actual compatible action on the \(\tau\)-neighbor realizes the full \(G\)-orbifold, its character is the left term \(Z_G\), not automatically \(Z_{H_0}\). The equality of the two cyclic characters in (2) leaves the two terms on the right of (4). In particular, the joint traces for generating pairs, such as the trace of \(g\) on the \(\tau\)-twisted module, are extra data absent from the cyclic comparison.

## Current status

The individual lattice involution and the implication (1) \(\Rightarrow\) (2) are derived above. The [subsequent EE8 derivation](2026-10-06-ee8-neighbor-child.md) supplies the compatible lift and an Ising sigma isomorphism identifying the neighbor's two transported actions with \(g\) and \(g\tau\). Thus an actual cyclic-character comparison is obtained, but it forces the new Cartan block to retain \(\Phi_8^2\) and supplies no order reduction. That proof does not require the additional joint-action hypotheses used only in (3)–(4).

No vanishing of \(S_{\mathrm{gen}}\) or even-fixed-form closure is claimed. **Review state:** complete independent [arithmetic review](2026-10-06-arithmetic-ee8-comparison-review.md), **PASS**. This note remains a bounded message calculation.
