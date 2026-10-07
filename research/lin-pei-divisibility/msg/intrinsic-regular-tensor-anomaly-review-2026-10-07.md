# Independent review of regular tensor anomaly cancellation

Status: **PASS** for the complete final fourteen-equation [regular tensor note](../work/regular-tensor-anomaly-cancellation.md), read in full after the author incorporated the faithfulness and subgroup-restriction clarifications. The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this review. The separately reviewed [tensor-code base](modular-tensor-code-transitive-framed-base-2026-10-07.md) is reused as an established input.

## Scope

The reviewed result is an actual strongly rational holomorphic VOA \(V\) with a faithful finite solvable action of \(K\), vanishing full anomaly, no weight-one states, a one-dimensional fixed weight-two space, and lowest weight greater than two in every nonidentity twisted sector. The concrete central charge is \(2^{10415}\). The note expressly leaves the reconstruction of the holomorphic extension with one-dimensional full weight-two space to a separate proof. This review does not merge that later assertion into the scope of the fourteen-equation note.

## Actual categorical input

[Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5), applies to the solvable fixed points of the holomorphic input and the intermediate tensor products. These VOAs are simple, regular, nonnegatively graded and self-contragredient. The concrete groups are finite two-groups. Thus all fixed-point VOAs needed to invoke the actual orbifold category theorem are strongly rational.

[Gannon–Riesen, Section 3.1 and Section 6](https://arxiv.org/html/2410.00809v1), supplies the actual twisted category and its tensor construction. The holomorphic case has one simple object in each group degree, so componentwise tensor products of multiplication intertwiners multiply the associator cocycles. This proves the additive anomaly formula for a diagonal action on independent tensor factors. An identification of the unknown full wreath-product cocycle is unnecessary.

The normal-subgroup wording of Lemma 6.1(b) does not obstruct this use: for an arbitrary subgroup, its degrees are closed under multiplication, its own action preserves those degrees under conjugation, and the crossed structure restricts. The diagonal subgroup therefore gives the stated graded Deligne tensor product even for nonabelian groups. The saved note explicitly explains this point. Natural subgroup restriction and diagonal tensor additivity refer to the actual VOA anomaly, rather than a freely chosen abstract crossed category.

## Integral homology check

The detection argument is valid with torsion present. Normalized integral chains of a classifying space split naturally into the degree-zero copy of \(\mathbb Z\) and its reduced complex, which starts in degree one. Distributing these direct sums through the tensor product gives the complexes \(D_S\) used in the note. Each \(D_S\) starts in degree \(|S|\), so only \(|S|\le3\) contributes to degree-three homology.

For each such \(S\), the coordinate inclusion contains \(D_S\) as an actual direct summand of chain complexes. Naturality of Eilenberg–Zilber carries this statement to the product of groups. Consequently the indicated coordinate images generate all integral \(H_3\). The argument takes homology after forming the full tensor complex; it does not replace that homology by only the tensor terms of a Künneth formula. Every \(\operatorname{Tor}\) contribution is therefore retained.

The divisible abelian group \(\mathbb C^\times\) is injective, so the universal coefficient theorem identifies degree-three cohomology naturally with the homomorphisms from integral \(H_3\). Joint detection follows. There is no missing class involving four or more of the chosen \(H\)-coordinates.

## Cancellation and faithfulness check

For \(H=(C_M)^a\), restriction to \(G\times H_S\) is a diagonal tensor product over its \(M^{a-s}\) regular cosets. These are isomorphic actual actions, which justifies the anomaly multiplication in equation (9). Restriction followed by corestriction shows that \(NM^s\) annihilates the positive-degree cohomology of \(G\times H_S\). Since \(N\mid M\) and \(a\ge2s+1\) for \(s\le3\), that order divides \(M^{a-s}\). Rank seven is sufficient, including the boundary case \(s=3\). Detection then annihilates the entire class, including mixed and permutation terms.

The positive central charge ensures a nonzero positive-weight vector in a tensor factor. A nontrivial regular translation sends its one-factor support to a different factor; a diagonal automorphism cannot undo that support movement. If the translation is trivial, faithfulness reduces to the given subgroup of \(\operatorname{Aut}(F)\). Thus \(G\times H\) is indeed the actual faithful group used by the category theorem. Solvability and strong rationality are preserved in the required constructions.

## Twisted-weight check

The frozen base gives an actual bound \(\rho(F(g))\ge1/2\), including its quantum grading kernel. Its construction and twisted induction are already independently reviewed and are not assumed from unitarity. The regular note correctly states the restriction to the inducing coset and the vacuum exclusion that produces this lower bound.

[Barron–Dong–Mason, the conformal-operator calculation in Theorem 3.9 and Theorem 6.4(3)](https://arxiv.org/html/math/9803118v2), gives the actual permutation-twisted Ising-frame modules. An \(\ell\)-cycle contributes at least \((\ell-\ell^{-1})/48\). For \(\ell\ge2\), this is at least \(\ell/64\), with equality at \(\ell=2\).

When \(h\ne1\), projection of a frame orbit to the copy label is a nontrivial regular translation orbit, so every full frame cycle has length at least two, independently of \(g\). Summing the cycle bound gives \(kR/64\). When \(h=1\) and \(g\ne1\), the actual twisted tensor module has minimum \(k\rho(F(g))\ge k/2\). The bounds remain valid when the full automorphism has greater order than its restriction to the frame: decompose the grading into congruence classes for the frame action and apply its admissible twisted-module semisimplicity. The shared conformal vector preserves the same \(L_0\). Both bounds exceed two for the concrete parameters.

Finally, \(F_1=0\) excludes weight-two cross terms in the tensor product. The product action is transitive on all frame axes, so the fixed part of their span is exactly the total conformal vector. This establishes equation (14).

## Numerical and final check

At \(m=9\), the frozen base has \(c_F=2^{13}\), \(R=2^{14}\), and \(N=2^{1486}\). With \(M=N\) and \(a=7\), the tensor multiplicity is \(2^{10402}\), giving \(c_V=2^{10415}\). No divisibility by twenty-four was used in anomaly cancellation or the weight argument.

The final saved note, all fourteen numbered displays, cited actual-category input, torsion detection, arithmetic, group faithfulness, and twisted-weight inference have been checked. There is no unresolved mathematical correction within its stated scope. **PASS**.
