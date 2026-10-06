# Lattice–Ising source audit review

Reviewer: Lacia, geometry/triangle_review. Date: 2026-10-06. Reviewed the entire saved [focused report](2026-10-06-triangle-lattice-ising-source-audit.md), SHA-256 `e4e61b6610efbe5821c185f0393b5b952fb53fd5896a0bf49a5831c1b23f922f`. **PASS; no mathematical or citation correction is required.** A later review-status update alone does not alter this verdict.

## Primary source

Lacia independently reopened all three cited versioned PDFs and checked the stated theorem locations and their applicability.

* [Dong–Li–Mason, q-alg/9508018v1](https://arxiv.org/pdf/q-alg/9508018v1), Section 2(3), p. 5 gives the minimal-series central charge; Theorem 3.13, p. 11 proves the required Virasoro regularity; Theorem 3.16, p. 13 proves positive definite lattice regularity and the stated coset-module description; Proposition 3.3, p. 6 proves regularity of the tensor product. The specialization \((p,q)=(3,4)\) has charge \(1/2\).
* [Abe–Buhl–Dong, math/0204021v1](https://arxiv.org/pdf/math/0204021v1), Theorem 4.5, p. 9 has exactly the CFT-type hypothesis used here and gives rationality and \(C_2\)-cofiniteness from regularity.
* [Allen–Lentner–Schweigert–Wood, 2107.05718v2](https://arxiv.org/pdf/2107.05718v2), Proposition 3.11(4), equation (3.36), p. 24 gives the contragredient lattice module. The standard conformal vector has shift zero, so the vacuum coset is its own contragredient. No unimodularity hypothesis is introduced.

These are source checks of the specific hypotheses, not an appeal to a classification of holomorphic VOAs.

## Mathematical check

The simplicity argument from regularity and the one-dimensional vacuum grade is valid: a simple summand containing the vacuum contains every state. The restricted-dual argument for the Ising factor is valid in its finite-dimensional graded spaces, and finite tensor products preserve this duality. Thus every component of the fixed definition of strong rationality is present.

The direct counts give lattice degree-one dimension \(3+2+6=11\), lattice degree-two dimension \(12+24+9=45\), and total degree-two dimension \(45+42=87\). The Ising degree-two conformal state is nonzero since its norm is \(1/4\). Central charges add to \(3+21=24\).

The half-root coset module has weights in \(1/4+\mathbb Z_{\ge0}\). The displayed formula \(1/4+m(m+1)+(\beta,\beta)/2\) proves this for every lattice state, and all oscillator and Ising additions are integral. Regularity supplies a nonvacuum irreducible summand. This establishes nonholomorphy without assuming a tensor-product irreducibility theorem.

The existing local-model proof explicitly does not use holomorphy, and its controlled nilpotence argument additionally requires only the generic \(C_2\)-cofiniteness just proved. Hence its rank-preserving reduction really applies at two and three to this example. Including a basis of degree one among the quasiprimary generators makes the nonconformal premise nonvacuous; the reduced degree-one dimension remains eleven. The commuting-mode Frobenius implication is valid over \(A/pA\) as stated.

The conclusion has the correct boundary: the listed local conditions, even with a strongly rational generic fibre, cannot imply \(12\mid\dim V_1\). This example is outside the fixed class because it is not holomorphic, so no contradiction to Lin–Pei is claimed. No canonical file or computation script was edited or executed during this review.
