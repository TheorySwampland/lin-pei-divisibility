# Frobenius countermodel algebra review

Author: Lacia, geometry/triangle_review/algebra_review. Date: 2026-10-06. Independently reviewed the complete saved [countermodel synthesis](2026-10-06-triangle-frobenius-countermodel-audit.md), the complete [focused source audit](2026-10-06-triangle-lattice-ising-source-audit.md), and the applicability statement and proof of the [local conformal theorem](../work/local-conformal-model.md). No canonical file was edited.

## Verdict

**PASS for the whole saved synthesis.** The stronger lattice–Ising example has an actual strongly rational complex generic fibre and the required local degeneration, with a nonempty family of nonconformal generators. It is not holomorphic, and the report consistently retains that essential limitation. No mathematical correction is required.

## Generic hypothesis and source

The cited locations were independently reopened in their exact PDF versions. [Dong–Li–Mason](https://arxiv.org/pdf/q-alg/9508018v1), Proposition 3.3 and Theorems 3.13 and 3.16, give the asserted tensor regularity, minimal-model regularity, and positive-definite lattice regularity. The minimal-model parameters \((3,4)\) give central charge \(1/2\). [Abe–Buhl–Dong](https://arxiv.org/pdf/math/0204021v1), Theorem 4.5, has exactly the stated CFT-type equivalence with rationality and \(C_2\)-cofiniteness. The standard-conformal-structure specialization of [Allen–Lentner–Schweigert–Wood](https://arxiv.org/pdf/2107.05718v2), Proposition 3.11(4), equation (3.36), gives self-contragredience of the lattice vacuum module without any unimodularity assumption.

The source audit's remaining direct arguments are valid. Regularity and the one-dimensional vacuum space imply simplicity: a simple summand of the adjoint module containing the vacuum contains every state. The restricted dual of the irreducible Ising vacuum Virasoro module is again the irreducible lowest-weight-zero module. Finite-dimensional grades allow restricted duals to commute with the finite tensor product, giving the normalized nondegenerate invariant form needed by the local theorem.

The explicit module from the coset \(\alpha/2+L\), for a root \(\alpha\) in the \(A_1\) summand, has all weights in \(1/4+\mathbb Z_{\ge0}\). Its nonzero irreducible summands cannot be the integer-graded vacuum module. Thus the claimed failure of holomorphy is independently demonstrated; it is not inferred solely from a failure of the target congruence.

## Independent low-grade check

For \(L=A_1\oplus A_2\), the rank is three, there are eight norm-two vectors, and there are twelve norm-four vectors. The latter arise only from choosing a root in each summand: neither summand has a norm-four vector. The lattice grade-two space therefore consists of nine pure oscillator states, twenty-four root states with one oscillator, and twelve norm-four states. Hence

\[
\dim(V_L)_1=3+8=11,
\qquad
\dim(V_L)_2=9+24+12=45.
\]

Each Ising factor has degree-one dimension zero and degree-two dimension one. Tensoring forty-two such factors introduces no degree-one cross term, and gives

\[
c=3+42/2=24,
\qquad d_1=11,
\qquad d_2=45+42=87.
\]

Thus the normalized character is \(q^{-1}+11+87q+O(q^2)\). The scalar modular comparison is correct: a weight-zero full-modular-group invariant holomorphic on the upper half-plane with this sole simple cusp pole would be \(J+\text{constant}\), and would have \(q\)-coefficient \(196884\). This is a comparison under an additional scalar-invariance assumption, not a claim that the nonholomorphic VOA's vacuum character has that invariance.

The delegated assembly check independently obtained the same counts and passed the modular comparison and restricted Virasoro summary. No enumeration or computation script was rerun for this review.

## Degeneration and ring scope

The local theorem explicitly states that its proof uses finite strong generation, CFT type, finite grades, a nondegenerate normalized invariant form, and integral \(c/2\). The proof contains no additional use of holomorphy. The controlled-degeneration step adds generic \(C_2\)-cofiniteness. All these hypotheses hold here, with \(c/2=12\), so applying the proofs beyond the theorem's originally named holomorphic class is justified.

The selected model retains every graded rank. Its weight-one word span is the free span of the eleven rescaled weight-one basis generators; no word in the conformal vector has weight one. Thus the special fibre contains eleven nonzero nonconformal generators in degree one. The nilpotence premise is nonvacuous even after reduction, not just before choosing the lattice.

The normal-power implication also passes. If \(s_{-1}^{q_s}\mathbf1=0\) and \(P_s=p^{a_s}\ge q_s\), then \(s_{-1}^{P_s}\mathbf1=0\). The commuting-mode split-field identity gives a series with distinct exponents and coefficients \(s_m^{P_s}\), so all those coefficients vanish. This works over \(A/pA\), including ramified nonreduced cases. The rank and Hilbert-series statements subsequently use the residue field \(k\); the report does not confuse these rings.

The full modular quotient is consistently formed using every mode \(u_{-r}v\), \(r\ge2\). The cited degeneration theorem supplies finiteness over the conformal class and nilpotence of the nonconformal classes. Neither special-fibre simplicity nor a perfect reduced pairing is assumed.

## Critical coefficient and comparison scope

At \(n=1\), the required divisor would be \(12\), while the preserved critical rank is \(11\). It is odd and congruent to two modulo three. Its nonzero coefficient of \(q\) also proves that the unnormalized Hilbert series belongs to neither \(k[[q^2]]\) at two nor \(k[[q^3]]\) at three. These are valid countertests of the proposed local inference, including generic strong rationality, but not of the fixed holomorphic conjecture.

The complementary restricted Virasoro summary matches the separately proved exact PBW basis, divided Möbius ideal stability, Hilbert ratio, full quotient \(k[t]/(t^p)\), and surviving degree-two dimension one. The report correctly makes no rank-preserving strongly rational lift claim for that quotient. The ordinary universal example likewise retains its stated failure of generic \(C_2\)-cofiniteness.

The final limitation is accurate: additional information using holomorphy or its global consequences remains necessary for this route. The report does not exclude a Frobenius argument incorporating such information, nor claim that these local structural properties exhaust all multiplication data.
