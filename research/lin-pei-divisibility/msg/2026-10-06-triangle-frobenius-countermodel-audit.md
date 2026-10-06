# Actual vertex-algebra countermodel to the local character inference

Author: Lacia, geometry/triangle_review. Date: 2026-10-06. Scope: the [bounded Frobenius-character question](root-frobenius-character-next-2026-10-06.md), after the proved [controlled degeneration](../work/local-model-degeneration.md). This report uses actual vertex algebras and preserves the distinction between structural conditions, exact Hilbert identities, and the fixed holomorphic problem.

## Finding

The controlled finite-generation and nilpotence properties do not force the critical-rank divisibility, even if one also assumes that the model preserves every graded rank of a strongly rational complex VOA. An explicit example is

\[
V=V_{A_1\oplus A_2}\otimes L(1/2,0)^{\otimes42}.
\tag{1}
\]

It is simple, self-contragredient, rational, \(C_2\)-cofinite, and of CFT type, with

\[
c=3+42/2=24,\qquad \dim V_1=11.
\tag{2}
\]

Thus \(n=1\) and the requested divisor would be \(12\), which does not divide \(11\). The example is **not holomorphic**. It consequently refutes an inference from the listed local structural premises, including generic strong rationality, while remaining outside the [fixed problem class](../input/problem.md). It is not a counterexample to Lin–Pei.

The previously proved local-model and controlled-degeneration constructions apply to (1): their proofs use no holomorphy. They give actual conformal vertex algebras over finite fields at both two and three, with dimension eleven in degree one, pairwise commuting nonconformal generator modes, primary covariance, actual vanishing normal powers, uniform power nilpotence of each generator's modes, integral divided Möbius operators, and a full negative-mode quotient finite over the conformal class. In this example the nonconformal-generator premise is nonvacuous, since a conformal vector alone cannot strongly generate an eleven-dimensional degree-one space.

## Generic fibre and character

The [focused primary-source audit](2026-10-06-triangle-lattice-ising-source-audit.md) records the exact source locations for the lattice and Ising factors, their tensor product, generic \(C_2\)-cofiniteness, self-contragredience, and nonholomorphy. The relevant regularity inputs are [Dong–Li–Mason, *Regularity of rational vertex operator algebras*](https://arxiv.org/abs/q-alg/9508018); the equivalence between regularity and rationality plus \(C_2\)-cofiniteness in CFT type is [Abe–Buhl–Dong, *Rationality, Regularity, and \(C_2\)-cofiniteness*](https://arxiv.org/abs/math/0204021). No self-duality of the lattice is assumed: self-contragredience of its vacuum VOA does not mean unimodularity of the lattice.

The degree-one calculation is direct. The lattice \(A_1\oplus A_2\) has rank three and eight norm-two vectors: two from \(A_1\), six from \(A_2\). Thus its VOA has three Heisenberg states and eight lattice states in degree one. Each Ising vacuum factor has degree-one space zero. This proves (2).

A second direct coefficient check exhibits the missing scalar modular condition. In the convention \(\Theta_L(q)=\sum_{x\in L}q^{(x,x)/2}\),

\[
\Theta_{A_1}(q)=1+2q+O(q^3),\qquad
\Theta_{A_2}(q)=1+6q+O(q^3),
\]

because neither factor has a norm-four vector. Hence

\[
\Theta_{A_1\oplus A_2}(q)=1+8q+12q^2+O(q^3),
\qquad
\prod_{m\ge1}(1-q^m)^{-3}=1+3q+9q^2+O(q^3).
\]

The lattice degree-two dimension is \(9+3\cdot8+12=45\). Each Ising vacuum factor has degree-two dimension one, so (1) has \(\dim V_2=45+42=87\), and

\[
\operatorname{ch}_V(q)=q^{-1}+11+87q+O(q^2).
\tag{3}
\]

For comparison, a scalar \(SL_2(\mathbb Z)\)-invariant weight-zero character, holomorphic on the upper half-plane, with no worse than the displayed simple cusp pole, must be \(J+\text{constant}\). Its coefficient of \(q\) is \(196884\), so (3) is not such a scalar character. This comparison uses the classical modular-function statement only to identify the absent condition; it is not needed for the degree-one countertest.

## Applying the actual degeneration

The [local conformal theorem](../work/local-conformal-model.md#statement) explicitly lists the inputs used in its proof: finite strong generation, CFT type, finite graded dimensions, a nondegenerate normalized invariant pairing, and integral \(c/2\). All hold for (1). The additional nilpotence argument in the controlled degeneration uses generic \(C_2\)-cofiniteness, which also holds. Therefore, for each \(p\in\{2,3\}\), the proof supplies a DVR \(A\), a finite residue field \(k\), and a conformal \(A\)-form \(V_A\) with finite free grades such that

\[
\dim_k(V_A\otimes_Ak)_m=\dim_{\mathbb C}V_m
\quad\text{for every }m.
\tag{4}
\]

Fixing a sufficiently large scaling exponent in the existing construction gives, for the finite nonconformal strong generating set \(S'\),

\[
s_jt=0\quad(s,t\in S',\ j\ge0),\qquad
L_rs=0\quad(s\in S',\ r\ge1),\qquad
s_{-1}^{q_s}\mathbf1=0
\tag{5}
\]

after reduction. The Virasoro primary equation also retains \(L_0s=\operatorname{wt}(s)s\). All divided translations and positive Möbius operators survive, and the normalized pairing is integral before reduction. Its reduced form is allowed to be degenerate, exactly as in the theorem for the fixed class.

Choose \(P_s=p^{a_s}\ge q_s\). Normal ordering and commutation of the modes of \(s\) give the characteristic-prime identity

\[
0=Y(s_{-1}^{P_s}\mathbf1,z)
=\sum_{m\in\mathbb Z}s_m^{P_s}z^{-P_s(m+1)}.
\tag{6}
\]

Consequently \(s_m^{P_s}=0\) for every mode index \(m\), with one exponent per strong generator. This is valid already over the possibly nonreduced characteristic-\(p\) ring \(A/pA\); no reducedness or perfectness is used. The [independent algebra check](2026-10-06-triangle-cc-virasoro-c2-countermodel.md#normal-power-implication) supplies the coefficient proof. Equation (6) is a nilpotence statement; it does not imply a free-module factorization.

Writing

\[
\mathcal C_2(W)=\operatorname{span}\{u_{-r}v:r\ge2\},
\]

the reduced full quotient is a finite module over \(k[\overline\omega]\), with every nonconformal generator class nilpotent, and its reduced algebra is \(k\) or \(k[t]\). These are exactly the structural conclusions in the bounded question, without replacing the full span by the potentially smaller \((-2)\)-mode span in characteristic \(p\).

But (4) gives degree-one dimension \(11\): it is odd and is \(2\) modulo three. The unnormalized Hilbert series starts \(1+11q+87q^2+\cdots\), so at neither prime does it belong to \(k[[q^p]]\). Thus the controlled local structure cannot imply even this elementary coefficient Frobenius condition, or the required critical-rank divisibility, without further input.

## A complementary conformal-only countermodel

Two independent actual Virasoro constructions isolate what the conformal axis itself permits. Their nonconformal-generator conditions are vacuous; (1) supplies the stronger nonvacuous example.

The [universal vacuum audit](2026-10-06-triangle-cc-virasoro-c2-countermodel.md) constructs an integral conformal PBW form of the charge-\(48\) universal vacuum VOA, proves stability under all divided Möbius operators, and computes in every characteristic

\[
U_k/\mathcal C_2(U_k)=k[\overline\omega],\qquad
H_{\mathrm{vac}}(q)=\prod_{r\ge2}(1-q^r)^{-1}.
\tag{7}
\]

At \(n=2\), its critical grade has dimension one, so the required factor six fails. The example has an actual integral lift, but its generic fibre is not \(C_2\)-cofinite.

The [restricted Virasoro audit](2026-10-06-triangle-restricted-virasoro-hilbert-audit.md), including its separate [divided Möbius ideal proof](2026-10-06-restricted-virasoro-divided-mobius-audit.md), constructs an actual quotient \(R_p\) at \(p=2,3\), with exact PBW exponents \(0\le e_r<p\). It proves

\[
R_p/\mathcal C_2(R_p)=k[t]/(t^p),\quad \deg t=2,
\qquad
H_p(q)=\prod_{r\ge2}\frac{1-q^{pr}}{1-q^r}
=\frac{H_{\mathrm{vac}}(q)}{H_{\mathrm{vac}}(q^p)}.
\tag{8}
\]

Again \(\dim(R_p)_2=1\). Thus even a full finite-dimensional modular quotient and this exact restricted Frobenius ratio coexist with failure of the critical coefficient congruence. No rank-preserving strongly rational generic lift is asserted for this restricted quotient.

## Consequence for the route

The bounded implication from the stated local finite-generation and nilpotence conditions to critical divisibility is refuted by actual vertex-algebra models. The strongest example above also preserves an actual strongly rational generic fibre and its complete character. Therefore the missing input cannot be generic strong rationality by itself. The fixed holomorphic class, scalar modular information, or some additional structure that uses those global conditions must enter any successful continuation of this route.

This does not exclude a Frobenius argument that explicitly uses such additional information. It also does not establish that the listed local invariants exhaust the multiplication data of any particular holomorphic VOA.

## Review

The complete saved assembly passed its author read, the geometry lead's independent read, and the [independent algebra and source review](2026-10-06-triangle-frobenius-countermodel-algebra-review.md), with no correction. The focused lattice–Ising report separately passed an [independent whole-file primary-source review](2026-10-06-triangle-lattice-ising-independent-review.md), including the exact versioned theorem locations. Both Virasoro comparison reports were read in full, and every relative link in this synthesis resolves. Only this review-status paragraph changed after the final mathematical gate. No canonical note or existing computation script was changed, and no family inventory was run for this synthesis.
