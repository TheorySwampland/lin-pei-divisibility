# Frobenius character gate after controlled degeneration

Author: Lacia, geometry. Date: 2026-10-06. This answers [the new finite-generation question](root-frobenius-character-next-2026-10-06.md). The results below use actual vertex multiplication. No canonical research file is changed, and no frozen divided-trace, BRST, tensor-Tate, or family inventory is rerun.

## Verdict

The proposed uniform mode-nilpotence lemma is true. It gives an explicit truncated-mode Hilbert bound. The local hypotheses do not force the critical coefficient congruence, even after adding generic strong rationality and preservation of every graded dimension: an actual nonholomorphic strongly rational VOA of charge 24 has critical dimension 11 and admits all these controlled degeneration properties.

An additional use of scalar holomorphic modularity does give a growth inequality. It does not turn the spanning bound into a coefficient congruence. The precise open step is a relation or module-structure theorem that uses the fixed holomorphic origin.

## Uniform mode nilpotence and spanning

Work over \(B=A/pA\), including the ramified case in which this ring is nonreduced. The [controlled model](../work/local-model-degeneration.md) has a finite set \(S\) of nonconformal primary strong generators, of weights \(h_s>0\), with pairwise regular products and zero normal powers

\[
s_{-1}^{\ell_s}\mathbf1=0.
\]

Choose \(Q_s=p^{a_s}\ge\max(2,\ell_s)\). Further application of the same mode gives \(s_{-1}^{Q_s}\mathbf1=0\). All modes of \(s\) commute, so normal ordering and characteristic-prime Frobenius give

\[
0=Y(s_{-1}^{Q_s}\mathbf1,z)
=\sum_{m\in\mathbb Z}s_m^{Q_s}z^{-Q_s(m+1)}.
\]

Thus \(s_m^{Q_s}=0\) for **every** integer mode index, including creation modes. On a fixed vector, high-index modes kill and commute past every other factor; fixing a field coefficient then bounds all remaining indices on both sides. This justifies the finite-coefficient Frobenius calculation without reducedness, scalar-field assumptions, or division by factorials.

Primary covariance reorders every strong word into Virasoro creation modes followed by commuting nonconformal creation modes. The latter exponents can be restricted to \(0,\ldots,Q_s-1\). Consequently the unchanged integer Hilbert series satisfies

\[
\boxed{
H_V(t)\preceq
F(t)=
\prod_{k\ge2}(1-t^k)^{-1}
\prod_{s\in S}\prod_{r\ge1}
\frac{1-t^{Q_s(h_s+r-1)}}{1-t^{h_s+r-1}}.
}
\tag{1}
\]

Here \(\preceq\) means coefficientwise domination as nonnegative integers. The [complete ring and PBW proof](duality-uniform-mode-pbw-2026-10-06.md) makes no monomial-independence claim.

The full \(\mathcal C_2\) quotient is an ordinary finitely generated commutative algebra, so over the finite residue field it is finite over its Frobenius image. It need not be free. The corresponding universal jet algebra has infinitely many ordinary generators even when it has finitely many Hasse differential generators; its digit basis over the Frobenius image already has infinite rank. In a nonreduced algebra, the further substitution \(H_{R^p}(t)=H_R(t^p)\) is also unjustified because Frobenius can have a kernel. These distinct gaps are proved in the [differential algebra audit](frobenius-spanning-algebra-audit-2026-10-06.md); its algebra examples are explicitly not claimed to be conformal vertex algebras. Equation (1) survives a quotient, while a free decomposition does not follow from it.

## Actual countermodel with generic strong rationality

Let \(I=L(1/2,0)\) be the Ising vacuum VOA and set

\[
V=V_{A_1\oplus A_2}\otimes I^{\otimes42}.
\tag{2}
\]

The [primary-source audit](2026-10-06-triangle-lattice-ising-source-audit.md) proves that it is simple, self-contragredient, rational, \(C_2\)-cofinite, and of CFT type. Its central charge and first two dimensions are

\[
c=3+42/2=24,
\qquad d_1=3+2+6=11,
\qquad d_2=45+42=87.
\tag{3}
\]

The degree-one count is three Heisenberg states and eight roots; Ising contributes no degree-one state. The degree-two lattice count is \(9+3\cdot8+12=45\).

The proofs of the local model and controlled degeneration use no holomorphy. All their inputs hold for (2), including generic \(C_2\)-cofiniteness and the normalized nondegenerate pairing. They therefore give models at both primes preserving every graded dimension and satisfying all the primary, regular-product, vanished-power, uniform-mode, divided Möbius, and full-quotient conditions above. The nonconformal generators are nonvacuous: the eleven-dimensional degree-one space remains present.

Nevertheless the critical coefficient is \(d_1=11\), which is odd and nonzero modulo three. Thus neither the required divisibility nor \(H_V(t)\bmod p\in k[[t^p]]\) follows from these premises. The [complete countermodel report](2026-10-06-triangle-frobenius-countermodel-audit.md) and its independent reviews preserve every hypothesis and scope check.

The example is not holomorphic: the half-root coset of \(A_1\) gives a nonvacuum module with weights in \(1/4+\mathbb Z_{\ge0}\). Its scalar modular failure is also visible directly:

\[
Z_V(q)=q^{-1}+11+87q+\cdots
\]

cannot be a scalar \(\mathrm{SL}_2(\mathbb Z)\)-invariant weight-zero function with that single cusp pole, since such a function is \(J+\text{constant}\) and has coefficient \(196884\) at \(q\). This is a countermodel to the proposed local inference, not to Lin–Pei.

## Arbitrary critical residues in an actual vertex extension

The [square-zero construction](nodal-square-zero-vertex-countermodel-2026-10-06.md) supplies a complementary structural test. The universal charge-\(24n\) vacuum Virasoro vertex algebra has a genuine split vertex extension by \(b\) copies of its weight-\(h\) Verma module. It is strongly generated by \(\omega\) and those highest-weight states. Its finite free integral strong-word lattice contains the divided descendants and preserves all divided Möbius operators.

Every mode of a state in the square-zero ideal maps into that ideal and annihilates it. All pairwise compositions of these modes therefore vanish integrally. Its full quotient has reduced algebra \(k[t]\), and its exact Hilbert series is

\[
H_E(t)=
\prod_{m\ge2}(1-t^m)^{-1}
+b t^h\prod_{m\ge1}(1-t^m)^{-1}.
\]

At \(h=n\),

\[
\dim E_n=\operatorname{part}(n)-\operatorname{part}(n-1)+b.
\tag{4}
\]

Varying \(b\ge1\) gives every residue modulo \(p\), with nonzero nilpotent generators throughout. This is an actual vertex-algebra construction, not a formal Virasoro-module substitution. Its generic algebra is not strongly rational; (2) supplies the separate stronger generic-origin test.

There is also an actual [restricted Virasoro quotient](2026-10-06-triangle-restricted-virasoro-hilbert-audit.md) with a finite-dimensional full quotient, all divided Möbius operators, and the exact Frobenius ratio

\[
H_p(t)=\frac{H_{\mathrm{vac}}(t)}{H_{\mathrm{vac}}(t^p)}.
\]

At the charge-48 specialization \(n=2\), its degree-two dimension is one, failing the required divisor six. Thus even that particular exact restricted-PBW ratio supplies no critical divisibility. Its nonconformal-generator conditions are vacuous and no strongly rational generic lift is asserted; it is a supplementary comparison only.

## Growth with the additional modular input

For the fixed holomorphic class, scalar \(S\)-invariance gives

\[
\lim_{\varepsilon\downarrow0}
\varepsilon\log H_V(e^{-\varepsilon})=4\pi^2n.
\]

The corresponding limit for the product in (1) is

\[
\frac{\pi^2}{6}
\left(1+\sum_{s\in S}(1-Q_s^{-1})\right).
\]

Coefficientwise domination therefore proves the explicit additional consequence

\[
\boxed{24n\le1+\sum_{s\in S}(1-Q_s^{-1}).}
\tag{5}
\]

In particular this truncated primary presentation has at least \(24n\) nonconformal generators. The [full proof](duality-uniform-mode-pbw-2026-10-06.md#growth-with-explicit-scalar-modularity) uses the elementary Euler-product limit and states the extra global input explicitly. This growth constraint does not determine a critical coefficient modulo either prime.

The next arithmetic step would have to control the actual relations or graded module structure using holomorphy or scalar modular information. Uniform nilpotence, finite strong generation, and a conformal-axis quotient provide no such control by themselves. No obstruction to every possible construction using the additional global information is claimed.

## Review

The component countermodels and source audits passed independent complete reads. The uniform-mode, spanning, and growth proof passed its [final independent gate](frobenius-uniform-mode-pbw-review-2026-10-06.md). This complete assembly then passed the [research lead's review](root-frobenius-character-review-2026-10-06.md) and an [independent final saved-file read](nodal-frobenius-character-gate-review-2026-10-06.md), including the two scope clarifications. The note is frozen; only this review-status paragraph changed after the final mathematical gate.
