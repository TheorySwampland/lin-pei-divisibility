# Independent review of the current-free Pauli code gate

**PASS for the mathematical construction and every stated family.** The entire [code gate](modular-current-free-code-gate-2026-10-07.md), including all thirteen displays and the arithmetic boundary, was read independently. Its actual action, minima, anomaly, and extension arguments agree with the separately derived [multiplicity-sign calculation](modular-pauli-multiplicity-sign-feasibility-2026-10-07.md). The full frozen [elliptic congruence](../work/finite-group-elliptic-congruence.md) and both complete [real-sixteen](modular-extraspecial-sixteen-fixed-frame-obstruction-2026-10-06.md) and [real-thirty-two](modular-extraspecial-thirty-two-fixed-frame-obstruction-2026-10-06.md) frame constituents were also read for this review.

## Actual action and minimum

The block volumes have square one and commute with the diagonal Pauli lift. Their total product is the actual positive global volume, so the central-product relation and the subsequent positive-GSO quotient give exactly $K=A\times C/\langle\mathbf1\rangle$. The stated scalar-character condition is necessary: the character must kill both the Pauli commutator and the all-ones codeword.

The quarter calculation has the correct Clifford sign, since each $(1+B_j)B_j=-(1-B_j)$ and there are $d/2=8$ or $16$ factors. The even Weyl sign change is orientation preserving. Thus the quarter minimum is unchanged by code signs and changes by $1/4$ under a scalar Spin modification. The half-coordinate counts give exactly the singular and pure-code minima in the source's display (4), including both scalar signs and both representatives of a quotient codeword.

The elementary-two detector applies at the full enlarged rank, rather than just on the original Pauli subgroup. The type polynomial is $\ell q$ at even $n$. Its mixed code--Pauli cubic monomials force the code part of $\ell$ to vanish, and the established Pauli cubic argument forces its remaining part to vanish. Thus the canonical full anomaly is zero and its scalar choice is unique. Positivity covers every nonvacuum simple before the actual graph extension is invoked; no nonvacuum electric constituent occurs at zero flux in a magnetic graph.

## Current and frame

The surviving current generator indexed by $i,j$ is characterized exactly by equality of the two coordinate functionals on $C$. This is equivalent to $e_i+e_j\in C^\perp$, proving the dual-distance criterion. The listed twisted minima then justify every asserted transfer from zero fixed current to zero extension current.

For the frame conclusion, the source requires all added sectors to start strictly above weight two. A frame would then lie in the unchanged fixed weight-two space, hence would be fixed by the Pauli subgroup. The frozen trace identity on the odd fermion ground space and the actual admissible Ising-module argument give trace $1/2$, while the Pauli irreducible dimension forces the trace to be integral for $d=16$ and even integral for $d=32$. The contradiction applies unchanged. In particular the source does not incorrectly treat the ground space as a full VOA module or infer framing merely from absence of currents.

## Family and finite witness

For $4\mid n$, $k=3n/2$ is even and at least six. The even-weight code has dimension $k-1$, minimum two, and dual $\langle\mathbf1\rangle$ of distance $k$. The quotient code has dimension $k-2$, so $\dim K=k+8$. All nonzero pure-code minima are at least four, while the other minima are at least three. This proves the all-choice current and frame assertions for the full positive family.

The length-nine enumeration can be checked directly without relying on its reported computation. A linear coefficient vector of weight one gives weight three on the evaluation set. Of the six coefficient vectors of weight two, the four adjacent pairs on the cycle give weight four and the two opposite pairs give weight six. Weight-three coefficient vectors give weight five, and the all-ones coefficient vector gives weight four. Adding the complements gives exactly the source's code enumerator.

The affine evaluation columns are nonzero and distinct, and the code contains the constant word. Its dual therefore has no word of weight one, two, or three. The four indicated columns have sum zero, giving distance four. There is no dual word of weight eight: the sum of all evaluation points is $(1,1,1,1)$, which is absent from the set. Every dual coordinate is nontrivial because the primal code has no unit word. The dual has sixteen words and total weight $9\cdot8=72$, forcing nine words of weight four and six of weight six. This independently verifies both enumerators.

The quotient has six classes of minimum weight three and nine of minimum weight four. The four flux rows contain $6+9+7936+8432=16383=2^{14}-1$ elements, and their minima agree with the general formula. Thus every one of the $2^{91}$ coherent choices has the claimed actual current-free unframed extension at central charge $144$.

## Arithmetic and precision

The mod-three transfer applies to each actual magnetic graph after choosing its coherent labeling. The seed level-one criterion gives $24\mid\dim V_n$, and the two-group order is invertible modulo three. Hence three-divisibility survives even when the final VOA has no current. This proves the full target for $4\mid n$; at $n=6$ the target is two, which the argument does not prove.

One minor precision correction was made in the final arithmetic paragraph. For a pure-code insertion of weight $h$ in an anisotropic sector, the two complex multiplicities are $(d/2)(k-h)$ and $(d/2)h$. They can be equal when $h=k/2$; the corrected statement is that they need not be equal. The failure of the old universal balanced-trace reduction remains valid. No mathematical conclusion or displayed formula required alteration. The entire corrected source and this entire saved review were read back and pass; no correction remains.

This review establishes the bounded code gate and preserves its open critical-parity boundary. No additional character branch, String calculation, or sigma comparison was used.
