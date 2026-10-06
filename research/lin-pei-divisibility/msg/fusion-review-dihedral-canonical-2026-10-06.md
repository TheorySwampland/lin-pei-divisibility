# Dihedral canonical whole-file review

**Verdict: PASS, no correction required.** Lacia read the entire final saved [dihedral fermion sigma comparison](../work/dihedral-fermion-sigma-comparison.md), including the updated notation, coefficient-triple wording, equation (13), and the precise statement that $24\nmid300$. The canonical assembly correctly joins the frozen physical and global String gates for every positive integer $n$.

## Reflection structure code

The new binary-target paragraph is correct. Use the standard Ising frame of the two real fermion eigenspace blocks, each of length $2m=24n$. In one block, the $D_m$ sectors $0,v$ are the two Neveu–Schwarz parity sectors and have zero $1/16$ support. The sectors $s,c$ are the two Ramond sectors and have full-block $1/16$ support. Thus the support map on discriminant labels is

\[
0,v\longmapsto0,\qquad s,c\longmapsto1.
\]

The odd glue $00,ss,cv,vc$ maps to $00,11,10,01$, and the even glue $00,ss,s0,0s$ maps to the same four words. Therefore the actual framed lattice VOA $V_{P_n}$ has $1/16$ code $D=K_h=\langle t,h\rangle$. Its zero-support code is

\[
C=K_h^\perp
=\operatorname{Even}(24n)\oplus\operatorname{Even}(24n),
\]

whose code VOA is $V_{D_m}\otimes V_{D_m}$. This is the full fermion algebra fixed by $K_h$; it is correctly distinguished from the larger GSO reflection-fixed VOA, which also contains the $ss$ glue sector in the canonical branch.

The nonzero weights of $K_h$ are $24n,24n,48n$, all divisible by eight. It contains the all-one word, and its length $48n$ is divisible by sixteen. The lattice is positive definite even unimodular and contains this standard frame with the same conformal vector. Thus every hypothesis of the frozen framed comparison applies to the specified reflection representation and the actual lattice target. An independent reader separately checked this entire paragraph and its theorem hypotheses, returned PASS, and then stopped.

## Global and physical compatibility

The physical section retains the actual positive-parity Spin actions, selects exactly the two good rotation lifts, proves both reflection minima and their lattice orbifolds, and uses the full rank-two anomaly detector. Its all-positive module bounds justify the cited actual holomorphic extension theorem. The six omitted traces still follow from actual centralizer covariance and the absence of fixed momentum, including the reflection-twisted directions and quantum signs. Its coherent self-insertion is the integral-weight projection used by all three cyclic orbifolds.

The global section uses the separately reviewed String gate with its hypotheses intact. The auxiliary rotation has square equal to the selected good lift, including the single weight-five modification for odd $n$, and the chosen reflection sign realizes either remaining Spin character. The integral degree-four detector is applied to this actual auxiliary lift. Restricting one auxiliary String class supplies one common reference. Conjugation compares two nonzero Euler values with identical multiplicities and no fixed summand, so it determines the equality of the two absolute vacuum bits. The diagonal restriction map then permits one global correction and gives uniqueness. The zero third integral cohomology of $C_4$ preserves the good rotation restriction. No local String choices have been reset independently, and no auxiliary physical orbifold is assumed.

The newly verified structure code makes the next use of the frozen binary theorem an application to $V_{P_n}$ itself. The rank-two vacuum normalization exhausts the relevant alternating correction. Hence the three local physical comparisons are restrictions of the one global Spin/String datum used in the spectral trace.

## Average and divisor

The physical denominator is four. Its six independent pairs vanish, and the other ten form the union of the three cyclic squares. The spectral denominator is eight; the three order-four subgroup squares have pairwise intersection the four parity pairs and union size forty. Their two respective inclusion-exclusion formulas give exactly the same one-half combination of the three cyclic orbifold characters and the seed character. Equation (13) is explicitly an identity of normalized character sums, so it introduces no unsupported division by two in integral homotopy. The common factor is $\eta^{-48n}=\Delta^{-2n}$.

All three lattice targets are positive definite even unimodular of rank $24n$, so the established lattice critical-coefficient divisibility applies to each. Their displayed combination divided by two has critical coefficient in $12\mathbb Z$, proving the stated conclusion. At $n=1$, the verified current counts give $(624+2\cdot552-1128)/2=300$ and $j-444$. The canonical note now draws precisely the supported conclusion $24\nmid300$, without claiming that this one coefficient determines the family's exact common divisor.

The full canonical note passes. Earlier frozen theorems were used with their stated hypotheses rather than reopened for research. This review and its narrow independent structure-code check are complete and frozen.
