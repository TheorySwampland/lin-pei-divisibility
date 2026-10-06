# Complete saved-file review of the generating barrier

**PASS.** The complete canonical [note](../work/framed-generating-parity-barrier.md) and [checker](../work/framed_generating_parity_barrier_check.py) were read in full against the [saved-file request](framed-generating-barrier-saved-audit-request-2026-10-06.md) and this reviewer's already completed [independent derivation audit](framed-generating-polynomial-family-review-2026-10-06.md). No new scope, realization, phase, counting, character, or substantive notation error entered the canonical version. No canonical file was modified.

## Construction and convention

The new explicit cyclic generator agrees with `golay_section()`: its exponents are \(0,1,5,6,7,9,11\); its twelve shifts occupy coordinates zero through 22, and parity is appended in coordinate 23. Doubling uses adjacent pairs. The ordered basis starts with the length-48 all-one word, retains the doubled rows exactly when they increase the rank, and then appends the alternating word. This reproduces the coefficient convention for all five linear forms and the hexadecimal support mask \(\mathtt{aee}\).

The standard \(\operatorname{RM}(1,4)\) basis, first-bit convention for the map, concatenation order, and graph dimension are unchanged. The graph contains the all-one word and is triply even. The exact distinct-column statement excludes ordinary weight-two codewords. No inference of framedness from an unverified lattice presentation has been introduced; realization continues to use the actual Clifford module theorem.

## Phase and count

The canonical proof retains the full pullback phase, including the ordered-coordinate cross term and the half triple-intersection correction. The cross term vanishes because the relevant component words are pair intersections with weights divisible by four. The half triple-intersection correction adds before reduction modulo two. The singularity identity pulls back because the map preserves the all-one word. Thus the displayed section lies in the actual graph-code module space and is a maximal singular fusion section.

The thirteen relative-twist rows, all-support linearity, symmetry, and diagonal condition agree with the previously verified certificate. The canonical explanation correctly observes that the shared polarization makes basis-value comparison sufficient to identify the full row difference.

The weight-one argument includes every possible contribution: no ordinary weight-two codeword, no vacuum Ising state at weight one, no support larger than 16, and no oscillator excitation beyond the ground for a weight-16 support. Each of the 24 remaining supports has zero tail, restriction rank eight, and multiplicity one. The unique outside-vacuum support remains \(\mathtt{aee}\), with actual first-block word \(\mathtt{c0c03030fc3}\). These are the same values obtained in this reviewer's completed full-kernel enumeration of all 32 elements for each candidate. That previous calculation also established the stated 16-zero/16-one balance for every other row. The new saved write-up neither weakens the full-kernel condition nor independently chooses outside cosets.

## Character and scope

The intermediate VOA \(U\) has central charge 32. Its scalar modular-form calculation remains exact: \(\eta^{32}\operatorname{ch}U\in M_{16}\), with constant term one, and the basis \(E_4^4,E_4\Delta\) gives \(\operatorname{ch}U=f^4+af\), where \(f=E_4/\eta^8\). Since \(\dim U_1=1\), the coefficient is \(a=1-992=-991\).

The new notation \(W^{(n)}\) correctly distinguishes the tensor-family member from its graded piece. For every \(n\ge2\), the exponent \(3n-4\) is a nonnegative integer, the total central charge is \(32+8(3n-4)=24n\), and the character is exactly

\[
f^{3n-3}(j-991)=j^{n-1}(j-991).
\]

The identity \(R_n=1+z^2\) follows for all parameters from this exact polynomial, not extrapolation. Its \(z^2\) term excludes membership in \(\mathbb F_2[z^{2^a}]\) for every \(a\ge2\), including odd \(n\ge3\). It also excludes \(R_n=1\). The stated failure of the stronger character congruence is valid because

\[
j^n\equiv\Delta^{-n}=\eta^{-24n}\pmod2,
\qquad
\overline{P_n}(j)=j^n+j^{n-1},
\]

and the second summand is nonzero. The polynomial square-root derivative and second Hasse derivative are both one as claimed.

The note preserves the essential critical-grade distinction. Since \(n-1\ge1\), every \(P_n(0)\) is zero; the reviewed constant-term congruence gives critical dimension divisible by 24. The numerical example \(947304-991\cdot744=210000\) is consistent. No assertion about a central-charge-32 Lin–Pei parameter is made, and no universal critical-evenness conclusion is added.

## Sector square root

The final section accurately preserves the previously reviewed formal argument. Integral grading makes both exponents even after \(z=x(1+x)\); complement closure makes the displayed square root invariant under \(x\mapsto1+x\); the invariant ring is \(\mathbb F_2[x^2+x]\). Thus the ordinary derivative vanishes in each sector, while the critical coefficient remains the degree-\(n\) coefficient of the summed square roots. The actual family gives the sum \(1+z\), whose derivative is nonzero but whose degree-\(n\) coefficient vanishes for every \(n\ge2\). The separate odd-sector obstruction is stated with its existing actual scope, without implying a failure of total critical parity.

## Checker readback

No enumeration or underlying Clifford check was rerun. A fresh text comparison confirms that the entire canonical checker is exactly the passed message-stage checker after replacing its documented command path. A fresh AST comparison, after removing the module docstring, confirms identical executable content. The canonical `parents[1] / "work"` import path resolves to the existing Clifford and binary-rank source files. Therefore the already completed checker run and independent full-kernel calculation apply unchanged to this saved checker.

The complete canonical files pass independent saved-file review. No correction is required before canonical promotion.
