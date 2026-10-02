# Genus-three coefficient bound

Status: an independently proved coefficient bound for genus-three scalar Siegel modular forms of weight 36, valid at every prime. The diagonal box \(t_{ii}\leq6\) certifies Fourier integrality. The proposed smaller box \(t_{ii}\leq4\) remains unverified in this audit. This note supplies a finite arithmetic test; it does not establish Fourier integrality of a VOA partition function or the divisibility in the [fixed problem](../input/problem.md).

## Source audit

[Kikuta–Takemori, Theorem 2.1, page 3](https://arxiv.org/pdf/1508.01610#page=3) proves the genus-two bound \(\lfloor k/10\rfloor\) for even weight \(k\), at every prime ideal and with algebraic Fourier coefficients. Its prime-2 case is available for the argument below.

Theorem I of the [published Richter–Westerholt-Raum paper](https://link.springer.com/content/pdf/10.1007/s40993-015-0008-4.pdf) states a bound that specializes to box 5 here: \((4/3)^3\cdot36/16=16/3\), and the diagonal indices are integers. The proposed box 4 is an attempted improvement obtained by inserting the sharper Kikuta–Takemori genus-two input into its recursion. The independent box-6 proof below does not rely on the published box-5 statement or its proof. Two issues arise in auditing that proof and the proposed improvement.

* Equation (2), page 3, defines the order as the largest integer \(l\) for which the entire box \(t_{ii}\leq l\) vanishes. A first nonzero box at 5 therefore has order 4. The last induction step of Proposition 2, page 7, instead uses an order at least \(m\) after excluding indices below \(m\); the definition gives only \(m-1\).
* Lemma 3, pages 5–6, amplifies vanishing through a norm product. Box order does not have the required general multiplicative inequality, even for modular forms, as the example below shows.

The corresponding arXiv labels are equations (1.1), Lemma 2.3, and Proposition 3.1. The cited antecedent, [Bruinier–Westerholt-Raum, Section 1.4 and Proposition 1.4, pages 6–7](https://arxiv.org/pdf/1409.4996#page=6), uses a different, additive boundary order based on represented quadratic values. It does not justify the box-order step. A bounded search located no published corrigendum resolving it. This is a proof-audit concern, not a counterexample to the published Sturm theorem.

For a concrete norm countertest, take the integral Igusa generator
\[
Y_{12}=\frac{X_4^3-X_6^2}{1728}+144X_{12},
\qquad \Phi(Y_{12})=\Delta.
\]
The normalization is fixed in [genus-two arithmetic](genus-two-arithmetic.md#conditional-theorem), following [Kikuta, Section 2.4 and Theorem 2.2, page 6](https://arxiv.org/pdf/1903.12036#page=6). Its part of total diagonal degree one is \(q_1+q_2\): the Siegel operator gives the two axis coefficients, and positive semidefiniteness excludes off-diagonal entries there.

Work modulo 2 and put \(h=Y_{12}^4\). Frobenius shows that every diagonal exponent of \(h\) is divisible by 4, and \(q_1^4\) occurs, so the printed box order is exactly 3. Let \(\rho\) be the regular permutation representation of \(\mathrm{Sp}_4(\mathbb F_2)\), inflated to \(\mathrm{Sp}_4(\mathbb Z)\). It and its dual are integral, and its kernel has index 720. The vector form \(h\mathbf1\) is invariant under \(\rho\). For a coordinate covector, every norm factor equals \(h\), so the norm is
\[
h^{720}=Y_{12}^{2880}.
\]
Its part of total diagonal degree 2880 is
\[
(q_1^{64}+q_2^{64})^{45}.
\]
Since \(\binom{45}{13}\) is odd, the coefficient indexed by \(\operatorname{diag}(832,2048)\) is odd. Thus
\[
\operatorname{ord}_2(h^{720})\leq2047
<720\cdot3=720\operatorname{ord}_2(h).
\tag{1}
\]
This disproves the general norm amplification for the printed order. The test form does not satisfy Lemma 3's high-vanishing hypothesis, so (1) does not refute that lemma's conclusion. Changing to the first nonzero box threshold repairs the rounding convention but still fails multiplicative amplification in this example.

## Trace lemma

Let \(G\) be a genus-two vector-valued modular form of weight 36 for a finite permutation representation of \(\mathrm{Sp}_4(\mathbb Z)\), with Fourier coefficients integral at a prime ideal \(\mathfrak p\) of a number field. Suppose every coefficient nonzero modulo \(\mathfrak p\) has index \(T\) satisfying
\[
\operatorname{tr}(T)>\frac{36}{5}.
\tag{2}
\]
Then \(G\equiv0\pmod{\mathfrak p}\).

**Proof.** Suppose otherwise. Write \(d\) for the index of the representation kernel. After a finite residue-field extension, choose a covector \(v\) avoiding the finitely many proper linear subspaces for which one of the coset contractions vanishes as a Fourier series. Lift its entries to an unramified coefficient extension. Every factor in
\[
H=\prod_{\gamma\in\ker\rho\backslash\mathrm{Sp}_4(\mathbb Z)}
\bigl(\langle v,G\rangle\vert_{36}\gamma\bigr)
\]
is nonzero modulo the extended prime. The Fourier-series ring is a domain, so \(H\) is nonzero. It is a scalar full-group form of weight \(36d\), with integral coefficients at that prime.

Each factor is an integral linear combination of the components of \(G\). Consequently (2) makes every nonzero product term have trace greater than \(36d/5\). Cancellation cannot create a term of smaller trace. But Kikuta–Takemori supplies a nonzero coefficient of \(H\) with
\[
t_{11},t_{22}\leq\left\lfloor\frac{36d}{10}\right\rfloor,
\qquad
\operatorname{tr}(T)\leq2\left\lfloor\frac{36d}{10}\right\rfloor
\leq\frac{36d}{5},
\]
a contradiction. Their algebraic-coefficient formulation covers the coefficient extension. This argument uses addition of trace under multiplication, without multiplying box orders. ∎

## Coefficient theorem

Let \(F\in M_{36}(\mathrm{Sp}_6(\mathbb Z))\) have Fourier coefficients integral at any prime ideal \(\mathfrak p\) of a number field. If
\[
a_F(S)\equiv0\pmod{\mathfrak p}
\quad\text{whenever}\quad
0\leq s_{11},s_{22},s_{33}\leq6,
\tag{3}
\]
then \(F\equiv0\pmod{\mathfrak p}\).

**Proof.** Assume \(F\not\equiv0\), and choose the least nonnegative Fourier–Jacobi index \(m\) with \(\phi_m\not\equiv0\). Coordinate permutations and the even weight imply that every nonzero full Fourier coefficient has each diagonal entry at least \(m\). If \(m=0\), positive semidefiniteness makes \(\phi_0\) independent of the Jacobi variable. It is a scalar genus-two form vanishing on box 6, and Kikuta–Takemori's weight-36 bound, which is 3, excludes it. Hence \(m\geq1\).

Write a nonzero coefficient of \(\phi_m\) as \(c(T,R)\), corresponding to
\[
S=\begin{pmatrix}T&R/2\\ R^{\mathsf T}/2&m\end{pmatrix},
\qquad R\in\mathbb Z^2.
\]
An integral Jacobi translation changes \((T,R)\) to \((T',R')\) with the same coefficient, with \(|r'_i|\leq m\), and with
\[
D=T-\frac{RR^{\mathsf T}}{4m}
=T'-\frac{R'R'^{\mathsf T}}{4m}.
\tag{4}
\]
The reduced coefficient still belongs to \(\phi_m\), so \(t'_{11},t'_{22}\geq m\). If \(m\leq6\), (3) also forces \(\max(t'_{11},t'_{22})\geq7\). Therefore
\[
\operatorname{tr}(D)\geq
\begin{cases}
7+m-\dfrac m2=7+\dfrac m2\geq\dfrac{15}{2},&1\leq m\leq6,\\[4pt]
2m-\dfrac m2=\dfrac{3m}{2}\geq\dfrac{21}{2},&m\geq7.
\end{cases}
\tag{5}
\]
Both lower bounds exceed \(36/5\).

For any positive integer \(N\) prime to the residue characteristic, evaluate \(\phi_m\) at the Jacobi torsion points indexed by \(\alpha,\beta\in (N^{-1}\mathbb Z^2/N\mathbb Z^2)\), with the usual slash factor. These evaluations form a modular form \(\phi_m[N]\) of weight 36 for a finite permutation representation. The transformation and Fourier formulas are [Richter–Westerholt-Raum, Lemma 1 and equation (9), pages 4–5](https://link.springer.com/content/pdf/10.1007/s40993-015-0008-4.pdf#page=4). They follow directly from the Jacobi transformation law; no box-order assertion is used here.

With column-vector notation, every evaluated Fourier exponent coming from \((T,R)\) is
\[
D+\frac1m\left(m\alpha+\frac R2\right)
\left(m\alpha+\frac R2\right)^{\mathsf T}.
\tag{6}
\]
The second term is positive semidefinite. Equations (5)–(6) make every coefficient nonzero modulo the prime have trace greater than \(36/5\). The phases have order dividing \(N^2\), so the evaluations retain integral coefficients over a finite unramified extension. The trace lemma gives \(\phi_m[N]\equiv0\) for every such \(N\). A prime dividing \(m\) causes no difficulty: the divisions in (4)–(6) concern rational Fourier indices, not coefficients.

It remains to recover \(\phi_m\) from these evaluations. Fix \(T\). Holomorphy, \(4mT-RR^{\mathsf T}\geq0\), bounds \(|r_i|\leq2\sqrt{mt_{ii}}\), so only finitely many \(R\) occur. Choose \(N\) prime to the residue characteristic and larger than twice every occurring \(|r_i|\). The components with \(\alpha=0\), \(\beta=b/N\), give
\[
S_b(T)=\sum_R c(T,R)\zeta_N^{b\cdot R}\equiv0,
\qquad b\in(\mathbb Z/N\mathbb Z)^2.
\]
The occurring \(R\)'s are distinct modulo \(N\). Finite Fourier inversion, with \(N\) a unit, yields
\[
c(T,R_0)=\frac1{N^2}\sum_b
\zeta_N^{-b\cdot R_0}S_b(T)\equiv0.
\]
Thus \(\phi_m\equiv0\), contradicting its choice. ∎

## Integrality certificate

For \(F\in M_{36}(\mathrm{Sp}_6(\mathbb Z))_{\mathbb Q}\) and any rational prime \(p\), the theorem implies
\[
F\text{ has all coefficients in }\mathbb Z_{(p)}
\iff
a_F(S)\in\mathbb Z_{(p)}
\text{ for every }S\text{ in box }6.
\tag{7}
\]
Indeed, rational Siegel modular forms have bounded denominators. If the right side holds but the left side fails, multiply by the smallest positive power of \(p\) making every coefficient \(p\)-integral. The resulting form is nonzero modulo \(p\), while its box-6 coefficients vanish, contradicting the theorem. Applying (7) at all primes certifies the full integral Fourier lattice.

The rational-structure and bounded-denominator inputs are the standard Siegel modular-form facts attributed to Faltings–Chai in [Richter–Westerholt-Raum, Remark (5), page 2, and the proof of Corollary I, page 7](https://link.springer.com/content/pdf/10.1007/s40993-015-0008-4.pdf#page=2). They are separate from the disputed norm step. They also remove the rationality assumption when all box-6 coefficients are integers: choose a rational basis; restriction to this finite box is injective over \(\mathbb Q\) by the theorem and denominator clearing, hence over \(\mathbb C\). Integral restricted coefficients then determine rational basis coordinates, after which (7) applies.

This certificate assumes an actual scalar Siegel modular form and exact coefficients throughout the specified box. It does not turn a proper sublattice generated by candidate forms into the full integral lattice, and it does not provide the missing VOA Fourier-integrality premise discussed in [geometric integrality](geometric-integrality.md).

## Weight-12 corollary

At weight 12, the same method proves the all-prime genus-three criterion
\[
a_F(S)\equiv0\pmod{\mathfrak p}
\text{ for }0\leq s_{11},s_{22},s_{33}\leq1
\quad\Longrightarrow\quad F\equiv0\pmod{\mathfrak p},
\]
for forms with coefficients integral at \(\mathfrak p\). In the trace lemma, replace 36 by 12: a scalar norm of weight \(12d\) has a nonzero coefficient of trace at most \(2\lfloor12d/10\rfloor\leq12d/5\). Thus the vector-valued trace threshold is \(12/5\).

Choose the least nonzero Fourier–Jacobi index \(m\) as before. The case \(m=0\) is excluded by Kikuta–Takemori's scalar weight-12 box-1 bound. For \(m=1\), the reduced index \(T'\) has both diagonals at least 1 and one at least 2, so
\[
\operatorname{tr}(D)\geq3-\frac12=\frac52>\frac{12}{5}.
\]
For \(m\geq2\), one has \(\operatorname{tr}(D)\geq3m/2\geq3>12/5\). The same torsion evaluation and finite Fourier inversion finish the proof. The denominator argument then shows that box 1 certifies Fourier integrality of rational weight-12 forms.

This supplies the coefficient criterion used in [Nagaoka–Takemori, Section 4.1, Proposition 1](https://arxiv.org/html/1504.06715#S4.SS1), independently of the disputed box-order amplification. Their displayed integral coefficients cover the three positive-definite box-1 equivalence classes, while the lower-rank coefficients follow from the integral Siegel-operator images. Consequently their integrality of \(X_{12}^{(3)},Y_{12}^{(3)},H_{12}\), and the primitive basis used in [genus-three arithmetic](genus-three-arithmetic.md#weight-12-arithmetic-image), retain an independent coefficient-bound justification.

## Functional certificate

A divisibility certificate for one linear functional can require less information. Let \(f_1,\ldots,f_r\) span \(M_{36}(\mathrm{Sp}_6(\mathbb Z))_{\mathbb Q}\), let \(A_{S,j}=a_{f_j}(S)\) use any finite set of Fourier indices, and put \(\lambda_j=L(f_j)\) for a rational linear functional \(L\). An exact row identity
\[
\frac{\lambda}{16}=wA,
\qquad w\in\mathbb Z_{(2)}^{\{S\}},
\tag{8}
\]
proves \(L(F)\in16\mathbb Z_{(2)}\) for every form \(F\) with integral Fourier coefficients: write \(F=\sum_jx_jf_j\), then \(L(F)/16=wAx\), a \(2\)-integral combination of its selected coefficients. If \(L(F)\) is an integer, it is divisible by 16. This argument needs the stated rational spanning property and exact identity (8), but no Sturm bound or saturation computation. No particular identity (8) is asserted here.

## Review

Independent review passed the complete note, including the source page references, modular norm countertest, trace lemma, both estimates in (5), coefficient-extension hypotheses, finite Fourier inversion, integrality corollary, rationality removal, and functional certificate. A further independent review passed the weight-12 box-1 argument and its use in the integral-basis dependency. An exact integer calculation checked the exponents and oddness of \(\binom{45}{13}\) in (1). Local links, math delimiters, and whitespace passed verification. No existing research note or canonical file was changed for this artifact.
