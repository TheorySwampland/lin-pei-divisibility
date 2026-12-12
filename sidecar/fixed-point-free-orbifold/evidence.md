# Source and evidence

The review copy presents a proof for the family in Theorem 1.1. Its argument uses the cited results in their stated ranges. The bibliographies in the two articles use the same keys. The English paper gives the reference wording and the Chinese paper gives the same statements, equations and proofs.

## Question and status

The *Theoretical Physics Research Atlas*, problem 1, “Lin–Pei divisibility for holomorphic VOA characters”, specifies the strongly rational version of [Lin and Pei, Conjecture 1](https://arxiv.org/html/2112.10724v2#S5). For central charge $24n$ the vacuum shift is $-n$, hence the coefficient is $[q^0]Z_X=\dim X_n$. The divisor $24/\gcd(24,2n)$ gives precisely $12\mid n\dim X_n$.

The source survey records the Atlas text at revision `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`. The checked statement has SHA-256 `e35723c1c7d5e51b760ab8023fc68f048fcca2c578babad5e9bcd3d9930cc13f`. The full hypothesis and conclusion for this family are reproduced on page 1 of each paper. No access to the source archive is needed.

The family result leaves the general question open. The proof gives no construction placing an arbitrary holomorphic VOA over one of these fixed algebras. In particular, it supplies neither a general VOA-to-TMF map nor a counterexample to the conjecture.

## External input

| Location | Precisely what is used |
| --- | --- |
| §1 and §4 | [Borcherds, Theorem 12.1](https://math.berkeley.edu/~reb/papers/on2/on2.pdf#page=37) gives the factor 24 for the lattice character. [Lin and Pei, §3](https://arxiv.org/html/2112.10724v2#S3) discuss lattice and orbifold checks. [Lin](https://arxiv.org/abs/2207.14076v3) treats Monster constructions. |
| Theorem 1.1, solvable action | [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/pdf/1603.05645v4#page=34) applies to a simple, regular, self-dual VOA with nonnegative grading. Together with [Abe–Buhl–Dong, Theorem 4.5](https://arxiv.org/pdf/math/0204021v1#page=9) and the inherited CFT grading, this supplies strong rationality of the fixed algebra. |
| Theorem 1.1, arbitrary finite action | [Riesen, Theorem 1.4, v1 of 2 November 2026](https://arxiv.org/html/2611.03611v1#S1) asserts descent for any strongly rational VOA and finite group of VOA automorphisms. This preprint is used only if strong rationality of the fixed algebra has not already been supplied. Its proof has not been independently established in this review. |
| Fact 2.1 | [Möller, Proposition 4.2](https://arxiv.org/pdf/1803.03702v1#page=8) gives positive ground weight for the lattice twists after elementwise conjugacy. His [Proposition 1.3](https://arxiv.org/pdf/1803.03702v1#page=3) assumes solvability. For a general finite group, [Dong–Ren–Xu, Theorem 3.3 and Remark 3.4](https://arxiv.org/pdf/1507.03306v2#page=10) supply occurrence in twisted modules under (V1)–(V3) and self-duality of the fixed algebra. The argument for that theorem dispenses with (V4). This avoids assuming the positivity being deduced. |
| Lemma 2.2 | [Dong–Ng–Ren, §§3–7](https://arxiv.org/pdf/2108.05225v2#page=9) provide the marked electric subcategory and the group center. [Davydov–Simmons, Theorem 2.11, Corollary 2.21 and Remark 2.22](https://arxiv.org/pdf/1603.04650v1#page=11) describe the subgroup fiber. The article specifies the direction of the half-braiding and the tensor map, and keeps the multiplication on the given extension. |
| Extension tower | [HKL, Theorems 3.2 and 3.4](https://arxiv.org/pdf/1406.3420v1#page=13), [CKM, Proposition 3.50 and Theorem 3.65](https://arxiv.org/pdf/1705.05017v2#page=78), [DMNO, Example 3.3(ii) and Corollary 3.32](https://arxiv.org/pdf/1009.2117v2#page=7), and [McRae, Theorem 1.2(1)](https://arxiv.org/pdf/2103.07657v2#page=3) connect algebra objects, local modules, dimensions and actual strongly rational extensions. |
| §§2–5 | [Zhu](https://doi.org/10.1090/S0894-0347-96-00182-8) and [van Ekeren–Möller–Scheithauer, Theorems 2.1–2.2, 5.13 and 5.16](https://arxiv.org/html/1507.08142v3#S5) supply modularity, fusion and cyclic labels. [Abe–Dong, §3](https://arxiv.org/pdf/math/0210274v1#page=8) and [FLM] describe the inversion-twisted lattice module. |
| §§3, 7 and 8 | [Brown](https://pi.math.cornell.edu/~kbrown/scan/1975.0029.pdf) underlies the denominator count, which is proved in §3.1. [Katz–Mazur](https://doi.org/10.1515/9781400881710), Chapters 3, 4 and 8–10, provide the good-level curve and cusp framework. The theta normalization uses [DLMF Chapter 20](https://dlmf.nist.gov/20) and [§23.6](https://dlmf.nist.gov/23.6). |

## Proof provenance

The short revision identifiers below identify the earlier working manuscripts compared during preparation. No mathematical step depends on retrieving them. All deductions beyond the public inputs are given in the papers.

* **Earlier work on the same question.** Revision `1cc20464` already extracted a subgroup from a holomorphic extension and trivialized the restricted anomaly. It also treated coprime transfer, earlier forms of subgroup induction, a four-dimensional projection at three, and some normal Sylow cases. Its quaternion example passed through a quotient action on a particular fermionic construction. The unit at `adaae4f7` studied related transfers under unitary net hypotheses. The unit at `edd7239f` developed general arithmetic criteria. The article reuses the earlier subgroup and projection arguments.
* **Family proof.** The quaternion notes at `76eabe59` and the synthesis at `14cd98e9` supply the two main arguments. The first removes mixed orders at primes dividing the group order under the indicated normalizer conditions. The second combines the sign obstruction for the free reduction of the lattice with a theta congruence in the nonfree case. The fixed-algebra positivity argument incorporates the correction at `561ff7d5`. No priority claim is made on the basis of this comparison.
* **Presentation of the implication needed here.** Lemma 5.1 uses (2.2) twice to place the same multiplicity-one summand in the positive eigenspace for each of the three cyclic normalizations. This proves the necessary sign condition directly. The manuscript does not use a classification or uniqueness theorem for all quaternion extensions.

## Points for checking the proof

1. In (2.1) the cochain is determined by the multiplication of the supplied extension. The trivialization lives on the extracted subgroup. In (2.2) the smaller subgroup need not be normal. In (2.6) the inverse double braiding is paired with the positive twist.
2. In (3.6) average using the joint centralizer. Taking the eigenspaces of $v$ and then (3.4) removes the possible $p$ denominator. For (3.12), equality on the special fiber alone gives only a factor two. The linear terms cancel in the lifted orbit.
3. Equation (4.4) uses cyclic groups of prime-power order. Mixed twists can start below grade $n$. The two group-theoretic exclusions in §4 apply to the subgroup selected by the extension.
4. At $n\equiv2\pmod{4}$ the free case contradicts (5.6). In the nonfree case, (5.7) and Theorem 5.3 imply evenness. In (7.3) divide by eight before reducing. In (7.5) keep one matching for both quaternion copies of every block. In (8.7) compute the numerator modulo four before dividing by two.
5. Appendix A is a separate deduction for a compatible character system. It retains the $p$-groups and specific exceptional actions. The proof of Theorem 1.1 only needs the first two rows of Theorem 3.1.

## Extent of verification

The mathematical text and translation were prepared with AI assistance. Separate AI readings examined the marked category and tower, the local lattice and theta computation, and the mixed-order reduction together with the shortened quaternion implication. The readings prompted clarifications of conventions and found no blocking gap within those scopes. Human peer review and formal verification are outstanding.

A targeted literature and formalization check on 12 December 2026 found no matching proof of the family theorem among the items examined. [OpenAI, entry 280](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md#L7020-L7029) treats strong locality under unitarity. The [Anthropic index](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md) and [DeepMind index](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/README.md) were checked at the cited versions. The related [DeepMind rationality theorem](https://github.com/google-deepmind/formal-papers-2023/blob/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2303.12268/Papers/arxiv_2303_12268/Rationality.lean#L714-L724) assumes unitarity and establishes rationality, already a hypothesis here. This search was limited to the sources inspected.

The computer checks for this copy cover typesetting, cross-references, the agreement of displayed mathematics, embedded fonts, file integrity and isolated builds. There was no numerical batch and no Lean run. A formal statement of the universal question is a specification only. No machine-checked proof of the paper or acceptance of the full Atlas problem is claimed.
