# The algebraic extremal charge-48 case

Status: a primary-source audit finds no unconditional existence or nonexistence theorem for a strongly rational holomorphic complex VOA with \(c=48\), \(V_1=0\), and \(\dim V_2=1\). The available algebraic consequences include vanishing low-weight primary traces, vacuum-valued quadratic Casimirs through weight eleven, and generation by the weight-three primary space. These necessary conditions are compatible with the extremal character. They do not exclude such a VOA or establish Lin–Pei. Independent review passed.

This note uses [the fixed VOA hypotheses](../input/problem.md), with no full VOA unitarity, positive real form, integral form, or prescribed automorphism group. It concerns the exceptional \(d=1\) case left visible in [the kernel-rank theorem](kernel-primary-trace.md), not the already separate question of complex multiplier normalization.

## The source status

[Gemünden–Keller, *Non-Abelian Orbifolds of Lattice Vertex Operator Algebras*, §1](https://arxiv.org/html/1909.09626), published in 2021, explicitly retain existence of extremal VOAs at charge 48 and higher as an open question. Their preceding [cyclic-orbifold construction, Theorem 1.1](https://arxiv.org/html/1802.10581), produces an actual charge-48 example with \(V_1=0\) and \(\dim V_2=48\), not one. The targeted search found no subsequent unconditional resolution. This is an audited literature status, not a proof that no relevant theorem could exist elsewhere.

At charge 48 the specified gap is precisely extremality: every nonvacuum primary has weight at least three. Scalar character modularity fixes

\[
f=J^2-393767
=q^{-2}+1+42987520q+O(q^2).
\tag{1}
\]

The vacuum Virasoro module has one state at weight three. Hence, writing \(P_3\) for ordinary weight-three primaries,

\[
p:=\dim P_3=42987519
=3^2\cdot19^2\cdot101\cdot131.
\tag{2}
\]

These two dimensions must be distinguished when comparing source tables.

## The design consequence

[Höhn, *Conformal Designs based on Vertex Operator Algebras*, Theorem 3.1](https://arxiv.org/html/math/0701626) proves that every homogeneous subspace of an extremal VOA at charge divisible by 24 is a conformal 11-design. Its proof uses primary one-point modularity, not positivity. In the present case this says

\[
Z_V(v)=0\qquad(v\in P_r,\ 1\le r\le11).
\tag{3}
\]

For completeness, \(o(v)\) has zero trace on the vacuum and on the vacuum-descendant space \(V_2=\mathbb C\omega\); \(V_1=0\). Thus \(Z_V(v)\) is a cusp form of weight \(r\), and \(Z_V(v)/\Delta\in M_{r-12}=0\). Descendant trace recursion gives the corresponding design statement. The same argument also kills primary traces at weights 13, 14, and 15, as the source observes, but it leaves the possible weight-twelve trace proportional to \(\Delta\).

The classification statements in Höhn's Theorems 4.1–4.2 have additional positive-real-form and small-minimal-weight hypotheses. They do not turn (3) into a nonexistence theorem for a first-primary-weight-three VOA.

## The lowest-primary Casimir

Choose dual bases \(u_i,u^i\) of \(P_3\) for the normalized invariant complex bilinear form. Nondegeneracy follows from the reviewed [algebraic Virasoro decomposition](virasoro-arithmetic.md#a-global-virasoro-lattice). Define ordinary quadratic Casimirs

\[
\lambda^{(r)}=\sum_i (u_i)_{5-r}u^i\in V_r.
\tag{4}
\]

Set \(\lambda^{(s)}=0\) for \(s<0\). The conventions and Virasoro recursion are those of [Tuite–Van, §3.1](https://arxiv.org/html/1401.5229):

\[
\lambda^{(0)}=-p\mathbf1,\qquad
L(m)\lambda^{(r)}=(r+2m-3)\lambda^{(r-m)}
\quad(m>0).
\tag{5}
\]

**Necessary condition.** Every \(\lambda^{(r)}\) with \(0\le r\le11\) belongs to the vacuum Virasoro module.

**Proof.** Let \(v\in P_r\). Invariance and skew symmetry, followed by pairing derivative terms with the primary dual basis, give

\[
\langle\lambda^{(r)},v\rangle
=(-1)^{r+3}
\operatorname{Tr}_{P_3}\bigl(\Pi_{P_3}o(v)|_{P_3}\bigr).
\tag{6}
\]

The compression trace on the right equals \(\operatorname{Tr}_{V_3}o(v)\): the extra one-dimensional vacuum-descendant summand has zero diagonal matrix coefficient for a nonvacuum primary insertion. This trace vanishes by (3).

Induct on \(r\). Equation (5) and the induction hypothesis put every positive Virasoro mode of \(\lambda^{(r)}\) into the vacuum module. The orthogonal nonvacuum component is therefore primary. The algebraic Virasoro decomposition and nonsingular descendant forms at \(c=48\) justify this step without positivity. Equation (6) and nondegeneracy on \(P_r\) kill that component. The base \(r=0\) is (5). ∎

In particular, \(\lambda^{(8)}\) is vacuum-valued, so the hypothetical VOA is exceptional of lowest primary weight three in the precise terminology of Tuite–Van. No assumption that the VOA is of automorphism class \(\mathcal S^{11}\) has been made. Trace-design conditions do not in general identify all automorphism-invariant states.

## The differential equation and generation

For an exceptional VOA of lowest primary weight three, [Tuite–Van, Proposition 4.2 and §6](https://arxiv.org/html/1401.5229) give a fourth-order modular differential equation. Put

\[
\mathcal D^0f=f,\qquad
\mathcal D^{r+1}f=
\left(D_q-\frac r6E_2\right)\mathcal D^rf,
\]

using Eisenstein series normalized to constant coefficient one. At \(c=48\), the equation is

\[
27737\mathcal D^4f
-\frac{3275071}{36}E_4\mathcal D^2f
+\frac{27049703}{216}E_6\mathcal Df
-56448E_4^2f=0.
\tag{7}
\]

Its indicial polynomial factors exactly as

\[
(x+2)
\bigl(27737x^3-83211x^2+83923x-28224\bigr).
\tag{8}
\]

The cubic has no rational root. For example, modulo 11 it is a nonzero scalar multiple of \(x^3-3x^2-3x+4\), which has no root in \(\mathbb F_{11}\). Hence there is no additional root \(x=m-2\) for any positive integer \(m\). The leading coefficient in (7) is nonzero, so Tuite–Van Proposition 4.4 applies: **the hypothetical VOA is generated by \(P_3\)**, and its vacuum character is the unique normalized series solution.

This is compatible with (1). The companion exact check verifies (7) as a rational-function identity using Ramanujan's differential equations. The source's rational formula for \(p\) evaluates to (2), and its table lists the charge-48 candidate as conjectural. The admissible differential equation is a necessary condition, not a construction of an associative VOA or a contradiction.

## Why the cited exclusion does not close the case

* [Lin–Pei, §4 and Conjecture 1](https://arxiv.org/html/2112.10724), exclude the extremal character using the proposed TMF association; the corresponding general VOA divisibility statement is explicitly conjectural. Here its consequence is \(6\mid1\). Using that exclusion to settle this case would assume the conjecture under investigation.
* [Keller–Mathys–Zadeh, §5.4](https://arxiv.org/html/1705.05862), work with unitary meromorphic CFTs and positivity of three-point coefficients. They explicitly report that the charge-48 extremal partition function satisfies their obtained inequalities. Their \(N_2=0\) counts weight-two primaries, so it corresponds to \(\dim V_2=1\) here.
* [Gaberdiel–Keller–Volpato, Theorem 2](https://arxiv.org/html/1002.3371), show compatibility of computable genus-two invariants with a modular form under their chiral-algebra and one-point hypotheses. This is weaker than constructing the unknown primary OPE and does not exclude the present character.
* [Höhn, Theorem 11 and Conjecture 10](https://arxiv.org/html/0801.1822), exclude a prescribed Monster action and graded Monster-module structure, conditional on the stated involution-orbifold input. Those added symmetry hypotheses are not available for an arbitrary VOA in the fixed class.

The available algebraic trace and Casimir constraints therefore sharpen what an extremal charge-48 VOA would have to satisfy while leaving its existence unresolved. Neither full VOA positivity nor an integral characteristic polynomial is supplied by those constraints.

## Verification

Run `uv run research/lin-pei-divisibility/work/extremal_charge48_check.py`. It verifies the primary dimension, the normalized differential equation and indicial factorization, the finite-field irreducibility certificate, and exact satisfaction by the extremal character. It does not test or assert VOA existence.

## Review

An independent primary-source status audit checked the direct existence statement, the TMF conjectural scope, the genus-two positivity limitation, and the extra Monster hypotheses. A separate focused reviewer rederived the adjoint/skew-symmetry sign in (6), the vanishing vacuum-descendant diagonal trace, and the induction using the Virasoro-stable orthogonal complement. The reviewer directly checked Tuite–Van Proposition 4.4 and every hypothesis of its application here, then ran the exact check. Both reviews passed without correction.
