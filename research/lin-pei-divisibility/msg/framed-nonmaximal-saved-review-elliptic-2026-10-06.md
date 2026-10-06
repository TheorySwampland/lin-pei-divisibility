# Saved supercode proof review

**Verdict: PASS.** The complete saved [supercode proof](../work/code-nonmaximal-parity.md) was read as requested in [the review assignment](framed-nonmaximal-saved-review-request-2026-10-06.md). Its actual Clifford realization, even-coset enlargement, individual Ising trace, involution congruence, and fixed-code parity dependencies were reused with their established scope. No new hypothesis or scope error entered the saved proof. No canonical edit or unrelated computation was needed.

## Supercode and duality

A proper triply even supercode supplies a word $\alpha\notin D$, and the codimension-one intermediate $D^+=D+\langle\alpha\rangle$ remains triply even. It contains the all-one word because $D$ does. Its length $48n$ is divisible by sixteen, so the proved abstract-code realization theorem applies without requiring an extension of the original VOA or its chosen fusion section.

The functional on $D^+$ which vanishes on $D$ and takes value one on $\alpha$ extends to the ambient binary space. Representing it by $\delta$ gives

\[
\delta\in D^\perp\setminus(D^+)^\perp.
\]

It is even since $\mathbf1\in D$. Thus its Miyamoto product on the realized $X$ is nontrivial. The kernel of that functional on $D^+$ is exactly $D$. Also $C^+=(D^+)^\perp$ has codimension one in $C=D^\perp$, and $\delta\in C\setminus C^+$, so $C=C^++\langle\delta\rangle$. Both equalities in the saved equation (3) hold for the actual displayed codes.

## Actual orbifold

The fixed algebra has support sectors indexed by $D$ and ordinary code $C^+$. The even-coset enlargement theorem therefore gives exactly the displayed extension $W$ with structure codes $(C,D)$. The induced twisted summands are indexed by all of $D^+$, with conformal weights shifted modulo integers by $\langle\delta,\beta\rangle/2$. Consequently their integral part is exactly the part indexed by $D$. The saved construction is the standard type-zero orbifold, not a different choice of holomorphic extension with the same scalar character.

Positivity is complete. Every nonzero support has positive Ising ground weight. The sole support-zero twisted summand is the nontrivial even coset $\delta+C^+$, which does not contain the vacuum and has positive lowest weight. The extension theorem supplies the requested strong rationality, holomorphicity, CFT grading, and central charge. These facts justify applying the established involution congruence to $X\to W$.

## Forward arithmetic and transfer

The trace identity $3a_i\equiv d_X\pmod{24}$ and $3\mid d_X$ imply $a_i\equiv d_X/3\pmod2$. Simultaneous Miyamoto eigenspaces give

\[
e_\delta\equiv\sum_i\delta_i a_i
\equiv\operatorname{wt}(\delta)\,d_X/3
\equiv0\pmod2.
\]

Hence the forward congruence

\[
\dim W_n\equiv2d_X-3e_\delta\pmod{24}
\]

forces evenness independently of the unknown parity of $d_X$. This is an actual even anchor at the smaller support code. No inverse orbifold is used to transfer arithmetic, and no factor two is canceled in a congruence.

The code-algebra identification required by unrestricted fixed-code parity is available because both ordinary algebras have the same concrete binary code $C$, and their multiplication choices are related by the already proved rescaling equivalence. That theorem thus transfers even critical dimension from $W$ to every given actual extension $V$ with code $D$. The established factor of three for all framed VOAs completes six-divisibility.

## Scope

For even $n$,

\[
\frac{24}{\gcd(24,2n)}=\frac{12}{\gcd(12,n)}
\]

divides six. Thus the full-target assertion for even $n$ is correct, including cases where the three-primary target is trivial. For odd $n$, the target requires a two-primary factor four, whereas the new theorem supplies only a factor two; the saved boundary correctly leaves this extra factor unresolved. The proof supplies no family-wide residue modulo four.

The reduction of the remaining parity question to maximal triply even support codes containing the all-one word is valid. The argument does not require the original extension to embed into $X$ or its section to extend to $D^+$. It makes no assertion that maximality produces a parity counterexample. The pending Hamming-frame change is not used anywhere in the saved proof.

A second focused reader independently checked the complete saved note and the same dependency statements and reached the same verdict. No correction is requested.
