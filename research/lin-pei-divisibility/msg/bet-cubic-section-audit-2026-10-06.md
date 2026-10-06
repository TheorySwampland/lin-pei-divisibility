# BET cubical section audit

Date: 2026-10-06. Primary-source audit by Lacia.

BET proves a specific determinant/Euler section comparison with the AHS cubical section. Applying that comparison to an independently constructed anomaly trivialization requires an additional section-level identification.

## Positive theorem

* [Theorem 7.11](https://arxiv.org/html/1908.02868#S7.Thmthm11) identifies the AHS cubical section with the twisted Euler class of $V_3=(L_1-1)(L_2-1)(L_3-1)$ and proves modular descent. The uniqueness hypothesis is the prescribed completed AHS characteristic class in [Definition 7.10](https://arxiv.org/html/1908.02868#S7.Thmthm10).
* [Proposition 6.10](https://arxiv.org/html/1908.02868#S6.Thmthm10) compares both the level-one Looijenga lines and their specified Euler sections with vacuum supercharacters, using explicit formulas.
* [Definition 7.6](https://arxiv.org/html/1908.02868#S7.Thmthm6) includes a near-zero trivialization when defining twisted completion.

## Normalization

[Section 6.2, Example 6.1](https://arxiv.org/html/1908.02868#S6.Thmthm1) uses the spinor difference $\mathbb S^+\ominus\mathbb S^-$, with

$$
\chi_R(q,y)=(y^{1/2}-y^{-1/2})\prod_{n>0}(1-q^ny)(1-q^ny^{-1}).
$$

The zero-mode spinors and integer oscillator modes give its Ramond interpretation. [Equation (54)](https://arxiv.org/html/1908.02868#S6.E54) normalizes this character as

$$
\sigma(\tau,z)=\frac{\chi_R(q,y)}{\prod_{n>0}(1-q^n)^2}
=q^{1/12}\eta(\tau)^{-2}\chi_R(q,y).
$$

Thus a raw trace comparison must account for the eta denominator and the chosen energy convention.

## Determinant comparison

In the companion, [Lemma 7.2](https://arxiv.org/html/1805.04146v2#S7.Thmthm2) constructs a holomorphic line isomorphism carrying the determinant section to $\sigma$; [Lemma 7.4](https://arxiv.org/html/1805.04146v2#S7.Thmthm4) gives its product version. The isomorphism uses the nonvanishing ratio in chosen frames, so this is not numerical equality in the original determinant frame. [Proposition 7.30](https://arxiv.org/html/1805.04146v2#S7.Thmthm30) and [Theorem 7.32](https://arxiv.org/html/1805.04146v2#S7.Thmthm32) identify the analytic determinant section with the twisted Euler class. These results supply a concrete analytic bridge; they do not identify an arbitrary Pfaffian trivialization or rotation trace.

## Remaining input

The following is the audit's inference, rather than an additional BET theorem. A fixed loop-group central extension does not determine a rotation trace. Tensoring a positive-energy representation with the one-dimensional rotation character of weight $k$ preserves its loop-group action and central extension, while

$$
\operatorname{Str}(q^{L_0+k}g)=q^k\operatorname{Str}(q^{L_0}g).
$$

This is an ambiguity before imposing full modular or cubical normalization, not a counterexample to Theorem 7.11. A compatible scalar normalization can also cancel in a rank-zero cubical construction.

To use BET for the proposed construction, identify its determinant/Pfaffian section with BET's normalized section, verify the prescribed full completed AHS germ, or show directly that it gives a nowhere-vanishing holomorphic section of the identified $\Theta^3(\mathcal O(-0))$ satisfying rigidity, symmetry, and the cubical cocycle condition. The latter invokes theorem-of-the-cube uniqueness. A topological line equivalence alone does not establish these properties; in particular, holomorphicity and rigid normalization need justification.
