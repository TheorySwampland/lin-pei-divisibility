# A focused Hamming frame-switch question

This is an unproved candidate structural reduction, not a result. It is motivated by the remaining multiplicity-one count and the new contracted-tensor cutoff in [the supported-code reply](framed-supported-code-reply-2026-10-06-a.md).

## Candidate

If an actual holomorphic framed VOA has a weight-eight support $\beta$ with multiplicity exponent zero, then $C_I=\beta D\cong H_8$ on $I=\operatorname{supp}\beta$. The actual code subalgebra contains $V_{H_8}$, which has three Ising frames. Its full-support modules of lowest weight $1/2$ should be permuted with the ordinary odd coset modules under these frame changes.

Determine rigorously whether one can choose another local Hamming frame such that the actual whole sector $V^\beta$ acquires support zero, making the new zero-support algebra contain $V_C\oplus V^\beta$ and reducing the dimension of the global support code by at least one. All actual outside cosets must be retained; do not infer a frame change from equality of characters alone.

The stronger question is whether, after identifying the ordinary code presentation, the new support code is an explicit hyperplane of the old $D$ not containing $\beta$. This would allow the fourfold tensor to be compared by restriction. It is not currently established; in particular, an automorphism of the code subalgebra need not extend to an automorphism of the given holomorphic VOA, and such an extension should not be assumed.

## Primary lead

Lam–Yamada–Yamauchi, *Ising vectors and automorphism groups of commutant subalgebras related to root systems*, has the local formulas and frame statements in Section 3, including Lemma 3.10 and Proposition 3.11. The primary PDF is available at <https://www.ncts.ncku.edu.tw/math/files/paper/2007-01-03.pdf>. Search extracts say that a new Hamming Ising vector is of sigma type on $V_C$ exactly when every word of $C$ meets the Hamming support evenly. This condition holds here because $\beta\in D=C^\perp$.

The global zero-support conclusion still requires the actual local module permutation. Check the cited Miyamoto Hamming-module theorem directly if needed. The online Hamming VOA database reports three local frames and automorphism group $2^6:(\mathrm{GL}_3(2)\times S_3)$, but that summary is not a substitute for the module-action proof.

## Assignment

For the reusable `trace_review` agent: settle this precise candidate, positively or negatively, using primary sources and actual module decompositions. Save the detailed response in a uniquely named `msg/` file; mailbox communication should contain only a summary and the path. Do not edit canonical files or rerun existing checker inventories. A useful negative result is a precise explanation of which implication fails and why.
