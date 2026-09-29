# 1. Lin–Pei divisibility for holomorphic VOA characters

[Main comparison table](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/d0c8131eb9f51453042d264498160cf9bb410486/research/hep-th-open-problems-significance-2026-09-28.md#problem-1) · [Review record](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/d0c8131eb9f51453042d264498160cf9bb410486/research/a-grade-review-2026-09-29.md)

Stable problem ID: 1. Reviewed 2026-09-29. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

**Specified proposition.** For every integer \(n\geq1\) and every strongly rational holomorphic complex VOA \(V=\bigoplus_{m\geq0}V_m\) of central charge \(c=24n\), prove
\[
\frac{24}{\gcd(24,2n)}\mid\dim_{\mathbb C}V_n.
\]
Here strongly rational means simple, self-contragredient, rational, \(C_2\)-cofinite, and of CFT type; holomorphic means that \(V\) is its only irreducible module up to isomorphism. The character is \(\operatorname{Tr}_V q^{L_0-c/24}=\sum_{m\geq0}(\dim V_m)q^{m-n}\), so the specified integer is its constant coefficient.

**Precision A.** The integer parameter, VOA class, grading, character normalization, and divisibility conclusion are fixed. The added explicit \(n\in\mathbb Z_{\geq1}\) and standard definition of strong rationality are clarifications. Neither a construction of a TMF class from an arbitrary VOA nor the Stolz–Teichner correspondence is assumed.

**Scope: conditional version.** The strongly rational version of the original conjecture.

**Existing baseline.** Lin–Pei formulate this arithmetic assertion as Conjecture 1 and verify substantial classes, including lattice theories and examples of lattice orbifolds. Lin subsequently checks further Monster symmetric products and orbifolds. Those examples and TMF motivation do not supply a theorem for every VOA in the specified class. The fresh status check found no general proof or counterexample through 2026-09-29. [Lin–Pei, §§3–5 and Conjecture 1](https://arxiv.org/html/2112.10724v2), [Lin, Topological modularity of Monstrous Moonshine](https://arxiv.org/abs/2207.14076)

**Pure theoretical physics: Tier 2 (subdivision unresolved).** Adds a constraint on CFT realizability beyond modular invariance and integral characters, for example excluding the specified c=48 extremal VOA. This is a concrete new restriction. Its weight within hep-th depends on the importance assigned to extremal CFTs, so a stable upper-band assessment is withdrawn.

**Mathematics: Tier 2, lower.** Supplies a new necessary arithmetic condition across the specified holomorphic VOA class, without determining existence or isomorphism classification.

**Cross-field contribution.** Connects VOA character arithmetic with obstructions to CFT realization; it captures only part of the TMF prediction.

**Limits.** The condition is vacuous when n is a multiple of 12. It does not exclude all extremal theories at arbitrarily large c or prove the full TMF correspondence.

**Plausible range and confidence.** Physics: Tier 2 lower–upper, medium. Mathematics: Tier 2 lower, medium.

## Well-posedness and open-status check

**WELL-POSEDNESS CHECK — PASS, with clarifications; retain A.** The original formula is the strongly rational restriction of Lin–Pei's explicitly algebraic Conjecture 1. Its coefficient is unambiguous: with the stated vacuum shift, the coefficient of \(q^0\) is \(\dim V_n\). The replacement makes the previously implicit positive-integer domain of \(n\) explicit and expands the standard VOA terminology. These edits do not change the intended class or conclusion. No choice of TMF lift, physical Hilbert space completion, or supersymmetric extension is part of the proposition.

There are two useful elementary boundary checks. The divisor is one precisely when \(12\mid n\); those instances are tautological but do not trivialize the other instances of the universal statement. At \(c=48\), an extremal candidate would have \(\dim V_2=1\), which fails divisibility by six. This is a genuine obstruction conditional on the proposed theorem, rather than a counterexample furnished by a known VOA. The assertion does not ban every extremal theory at every large central charge.

**OPEN CHECK — supported-open as of 2026-09-29.** The pinned original source is [Lin–Pei, v2, 16 September 2022, Conjecture 1](https://arxiv.org/html/2112.10724v2). [Lin's follow-up](https://arxiv.org/abs/2207.14076) treats explicit Monster constructions rather than the universal VOA class. A separate recent check found [Yoshida, 15 September 2026](https://arxiv.org/html/2609.17359v1), which still assumes the related TMF divisibility input for an \(\mathcal N=1\) Ramond index. That is a different observable and supports only the limited observation that the wider TMF program remains conjectural; it is not independent proof that this exact bosonic statement is open.

Fresh searches included “Lin-Pei divisibility conjecture proof 2026”, “holomorphic VOA divisibility conjecture 2026”, “Lin Pei divisibility constraint VOA”, and the exact original title plus “proof”. No later universal proof, counterexample, or credible claimed resolution was located. The open assessment therefore combines an exact conjecture source, checked follow-up scope, and a negative literature search; it does not claim exhaustive coverage of unpublished work.

**Scope/significance impact.** None. Retain the strongly rational conditional-version label and the existing physics/mathematics assessments. A successful proof supplies the specified arithmetic restriction; it must not be credited with proving a general VOA-to-TMF correspondence.
