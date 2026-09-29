# Literature audit

Audit date: 2026-09-29. This note concerns exactly the strongly rational, holomorphic complex VOA class and normalization in [the problem](../input/problem.md). The unit's [ENTRY](../ENTRY.md) was read in full. The literature search is finite; failure to find a proof is not proof of openness.

## Established case

### Central charge 24

The case \(n=1\) is an unconditional theorem for the specified class. [Van Ekeren–Lam–Möller–Shimakura, Theorem 6.3](https://arxiv.org/html/2005.12248v2#S6.Thmthm3) places every nonzero \(V_1\) among the 70 nonzero Lie algebras on Schellekens' list. Their [Table 2](https://arxiv.org/html/2005.12248v2#A1.T2) and its continuation give the dimensions. Including the zero case, the distinct values are

\[
\begin{gathered}
0,24,36,48,60,72,84,96,108,120,132,144,156,168,192,216,\\
240,264,288,300,312,336,360,384,408,456,552,624,744,1128.
\end{gathered}
\]

Every entry is divisible by 12. The unknown uniqueness of a VOA with \(V_1=0\) is irrelevant: its required dimension is already zero. The theorem uses strong rationality and holomorphicity, not an extra unitarity assumption. All 70 table rows were independently extracted from the primary arXiv HTML and checked modulo 12; this checks the table reading, while the classification theorem supplies exhaustiveness.

There is a minor discrepancy in the supplied papers: [Lin–Pei](../input/arxiv/2112.10724v2/source/tmf.tex), lines 159–163, correctly includes dimension 132, whereas the \(\ell\)-list in [Lin](../input/arxiv/2207.14076v3/source/monster.tex), lines 115–120, omits \(\ell=11\). The primary table has \(A_{8,2}F_{4,2}\), whose dimension is \(80+52=132\). This omission has no effect on the divisibility argument; do not use that \(\ell\)-list as an exhaustive list without correction.

### Lattice VOA

For an even positive definite unimodular lattice \(L\) of rank \(24n>0\),

\[
\operatorname{ch}_{V_L}=\Theta_L/\eta^{24n}=\Theta_L/\Delta^n.
\]

[Borcherds, *Automorphic forms on \(O_{s+2,2}(\mathbb R)\) and infinite products*, Theorem 12.1](https://math.berkeley.edu/~reb/papers/on2/on2.pdf#page=37), states that this constant coefficient is divisible by 24. The proof identifies it with 24 times an integral Weyl-vector pairing. Thus the lattice case satisfies a stronger conclusion than the target for every positive \(n\). It is not restricted to a finite list of lattices or to low central charge. The hypotheses are supplied by \(L\); no corresponding lattice or Weyl-vector construction for an arbitrary target VOA has been established here.

The same result and its consequence for constant terms of powers of \(j\) are recorded in the supplied [Lin–Pei source](../input/arxiv/2112.10724v2/source/tmf.tex), lines 146–153.

### Trivial residue class

For \(12\mid n\), the target divisor is \(24/\gcd(24,2n)=1\). This is unconditional but gives no constraint on the VOA.

## Precise scope of the supplied source

### Lin–Pei

The supplied [v2 source](../input/arxiv/2112.10724v2/source/tmf.tex), read in full, distinguishes two assertions that must stay separate:

* Lines 77–94 specify the established arithmetic description of the image of the TMF Witten-genus homomorphism.
* Lines 99–138 apply that description to a bosonic theory **using the conjectural field-theory/TMF association**. With \(Z=P(j)\), the relevant weak modular form is \(\Delta^{-2n}P(j)\), of weight \(-24n\). Its \(j\)-polynomial constant coefficient must be divisible by \(24/\gcd(24,2n)\) if it lies in that image.
* Lines 148–153 identify the relevant polynomial coefficient with the character's \(q^0\) coefficient modulo 24.
* Lines 210–215 explicitly formulate the universal VOA assertion as Conjecture 1 and suggest a VOA-theoretic proof as future work.

Consequently the TMF image computation is a correct conditional route, not a proof that its membership condition holds for every VOA in this unit. [The primary version](https://arxiv.org/abs/2112.10724v2) is dated 2022-09-16.

The extremal-character calculation in lines 177–197 gives \(\dim V_n=p(n)-p(n-1)\) **if an extremal VOA exists**. Excluding central charges by the divisibility requirement remains conditional on the universal conjecture. Neither those characters nor nonnegative integral genus-one coefficients establish actual VOA existence.

### Lin

The supplied [v3 source](../input/arxiv/2207.14076v3/source/monster.tex) was inspected throughout. Its evidence has different levels of strength:

| Statement | Exact source location | What is established |
| --- | --- | --- |
| Multiplication and inverse preserve series divisibility | Lines 193–233 | A formal power-series lemma: \(D\mid S'(p)\). |
| \(pj\), \(pJ\), and \(-p^{-2}(dj/dp)^{-1}\) have base 24 | Lines 235–294 | A proved arithmetic proposition using eta and Eisenstein series. |
| Symmetric orbifolds of central-charge-24 theories | Lines 881–916 | A proved divisibility identity for the DMVV constant-coefficient series. |
| General Monster conjugacy classes | Lines 308–318 and 742–754 | The stronger all-class base-24 assertion is explicitly a conjecture supported by high-order checks. |
| Particular further nonabelian orbifolds | Lines 763–877 | Explicit computations, including \(108\) for the specified \(L_2(71)\) example. |

For example, when the seed character is \(J+12\ell\), the bosonic symmetric-product constant-coefficient series is

\[
S_\ell(p)=-p^{-2}J'(p)^{-1}
\prod_{r\geq1}(1-p^r)^{-12\ell}.
\]

The first factor has derivative divisible by 24 and the second has derivative divisible by \(12\ell\), hence \(12\mid S_\ell'(p)\). Its \(p^r\) coefficient is therefore divisible by \(12/\gcd(12,r)\). This proves the arithmetic claim for those series without assuming TMF. Applying it to an actual VOA requires the corresponding orbifold construction and its character formula; it does not show that every target VOA is such an orbifold. In particular, the fixed-point VOA alone is generally not the holomorphic orbifold extension intended by the physics notation.

The abstract's broad phrase about further Monster orbifolds must not be promoted to an all-orbifolds theorem. The primary [v3 version](https://arxiv.org/abs/2207.14076v3) is dated 2023-07-25.

### Yoshida

The supplied [2026 paper](../input/arxiv/2609.17359v1/source/draft_arxiv1.tex) concerns a supersymmetric Ramond Witten index and assumes the expected TMF divisibility. Its [abstract](https://arxiv.org/abs/2609.17359v1) explicitly states that assumption. It supplies recent context, not a proof or disproof of this unit's bosonic statement, and not proof that the latter remains open.

## New geometric lead

[Carpi–Codogni, arXiv:2605.26972v1](https://arxiv.org/html/2605.26972v1#S1), submitted 2026-05-26, provides an unconditional geometric construction relevant to the entire class. Section 2.2 defines holomorphic VOAs using strong rationality. Theorem 1.1 associates their normalized partition functions to Teichmüller modular forms in every genus, equivalently sections of the appropriate Hodge-bundle power on the compactified moduli space of curves. This supplies more structure than the genus-one character.

[Proposition 10.3](https://arxiv.org/html/2605.26972v1#S10.Thmtheorem3) gives a rigorous obstruction to reducing every partition function to stable lattice theta series: nonlattice **unitary** holomorphic VOAs provide additional Teichmüller modular forms. Those examples already prevent that universal shortcut.

Scope caveat: Proposition 10.4 is stated for all nonlattice holomorphic VOAs, but its proof invokes Example 13.8, which assumes simple unitarity; Theorem 13.9 and Proposition 10.3 also explicitly require unitarity. This audit verifies the obstruction for the unitary subclass and leaves the broader proof dependency unresolved. No integral mod-12 conclusion is obtained here.

## Large-gap construction check

A further source check on 2026-09-29 inspected the abstract of [Keller–Roberts–Roberts, *CFTs with large gap from Barnes-Wall lattice orbifolds*, JHEP 04 (2026) 009](https://doi.org/10.1007/JHEP04%282026%29009), corresponding to [arXiv:2411.13646](https://arxiv.org/abs/2411.13646). Its proposed holomorphic central-charge-128 theory with gap four is conditional on vanishing of an anomaly 3-cocycle, which the authors conjecture. It is not an unconditional VOA counterexample, and 128 is not of the form \(24n\). This check concerns the stated construction and does not infer anything about all higher-central-charge orbifolds from it.

## Search boundary

A separate primary-source audit checked two possible TMF bridges:

* [Ganter–Laures, arXiv:2103.13636v2, Theorem 5.4 and Corollary 6.1](https://arxiv.org/html/2103.13636v2#S6.Thmthm1), concerns specified Eisenstein lattice VOAs, level structures, localized coefficient rings, and self-dual ternary codes. It does not construct the needed integral class for arbitrary holomorphic VOAs. Section 6.1 explains why ordinary bundles of representations produce a K-theoretic object rather than the desired elliptic cocycles. Thus a title mentioning vertex algebras and TMF is not enough to invoke this result in the present problem.
* The [Simons 2025 annual-meeting announcement](https://www.simonsfoundation.org/event/simons-collaboration-on-global-categorical-symmetries-annual-meeting-2025/) describes ongoing Berwick-Evans–Johnson-Freyd–Yamashita work on extending equivariant Tmf to the cusp using vertex algebras and modular tensor categories. The announcement gives no theorem establishing the needed integral TMF class for every VOA in the problem. A [July 2026 EPFL program](https://bernoulli.epfl.ch/programs/elliptic-objects-von-neumann-algebras-and-functorial-field-theory/) lists Laures' talk on vertex algebras and TMF of level \(N\), but its accessible recording page gives no theorem statement from which the required application can be verified.

The targeted web search included the exact original title, “Lin-Pei divisibility conjecture”, combinations of “holomorphic”, “VOA”, “divisibility”, and “topological modular forms”, and 2024–2026 literature. It located the original conjecture, Lin's later orbifold work, supersymmetric relatives, the rigorous central-charge-24 classification, and the new all-genus geometric construction. Primary arXiv pages and author-hosted material were inspected rather than treating search snippets as theorems.

No source inspected in this audit proves the universal target or constructs an actual counterexample satisfying all its hypotheses. This is the supported report of the search, not an exhaustive literature theorem. A proposed general solution must still identify the additional VOA mechanism that forces the coefficient congruence, or produce a fully verified VOA realization of a violating character.
