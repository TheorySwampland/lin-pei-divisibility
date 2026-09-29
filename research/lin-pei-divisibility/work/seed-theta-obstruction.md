# An indecomposable seed with the odd constant parity

The full [entry](../ENTRY.md), current [status](status.md), and [square-parity criterion](lattice-square-parity.md) were read. The Markdown skill is applied. This note separates an actual lattice obstruction to a proposed stronger theta theorem from the still unresolved action-dependent orbifold question.

## Result

There is an actual positive-definite even unimodular indecomposable lattice \(L\) of rank \(120=24\cdot5\) such that

\[
\frac{\theta_L}{\Delta^5}=P_L(j),
\qquad
P_L(0)=36558611902824\equiv24\pmod{48}.
\tag{1}
\]

Consequently neither rank at least \(48\), odd \(n\ge3\), nor indecomposability can by itself upgrade the universal lattice divisibility \(24\mid P_L(0)\) to \(48\mid P_L(0)\). This is not a counterexample to Lin–Pei divisibility: the lattice VOA itself satisfies the reviewed lattice theorem. The direct root argument below excludes the specific residual action in the square-parity criterion; a separate normal-form corollary then proves twelve-divisibility for every type-zero order-four automorphism of this lattice VOA, including presentations with full fixed-lattice content one or two.

## Actual lattice

Put \(M=121\), and use the usual Euclidean form on

\[
A_{120}=\{x\in\mathbb Z^{121}:\textstyle\sum_i x_i=0\}.
\]

Define

\[
\lambda=\sum_{i=1}^{11}e_i-\frac1{11}\sum_{i=1}^{121}e_i,
\qquad
L=A_{120}+\mathbb Z\lambda.
\tag{2}
\]

This is the standard root-lattice gluing construction denoted \(A_{120}[11]\); see [Conway, *The Sensual (Quadratic) Form*, printed pp. 54–56](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/conwaysens.pdf#page=66). The coordinate description, determinant \(121\), cyclic discriminant group, and minimal vectors in its cosets are also recorded in [Elkies, *Rational Lattices and their Theta Functions*, 30 September and 2 October 2019, pp. 5–6](https://people.math.harvard.edu/~elkies/M272.19/sep30.pdf#page=5). The following checks establish this specialization directly.

For \(a\in A_{120}\), one has \((a,\lambda)=\sum_{i=1}^{11}a_i\in\mathbb Z\), and \((\lambda,\lambda)=10\). Thus \(L\) is integral and even. The class of \(\lambda\) modulo \(A_{120}\) has exact order eleven, so

\[
\det L=\frac{\det A_{120}}{[L:A_{120}]^2}=\frac{121}{11^2}=1.
\]

In the coset \(\ell\lambda+A_{120}\), \(1\le\ell\le10\), the least norm is

\[
\frac{(11\ell)(121-11\ell)}{121}=\ell(11-\ell)\ge10.
\tag{3}
\]

Hence the roots of \(L\) are exactly those of \(A_{120}\). They form a connected full-rank root system. If \(L\) split orthogonally into two nonzero lattices, each root of norm two would lie in one factor because both factors are even; connectedness would put all roots in one factor, contradicting their full rank. Thus \(L\) is indecomposable.

The same construction works with \(121\) replaced by \(m^2\), eleven by any odd \(m\), and generator of squared norm \(m-1\). For \(m\ge5\) the resulting lattice has precisely the full root system \(A_{m^2-1}\). The present claim only needs \(m=11\).

## Exact theta calculation

Use \(q=e^{2\pi i\tau}\), so the theta exponent is half the squared norm. Through exponent five, only the zero coset and the two cosets \(\pm\lambda+A_{120}\) contribute. Each nonzero contributing coset has \(\binom{121}{11}\) vectors of norm ten. Therefore

\[
[q^k]\theta_L=[q^k]\theta_{A_{120}}\quad(0\le k<5),
\]

\[
[q^5]\theta_L=[q^5]\theta_{A_{120}}+2\binom{121}{11}.
\tag{4}
\]

The zero-sum integer-coordinate count gives

\[
\begin{aligned}
\theta_{A_{120}}={}&1+14520q+50972460q^2+76868197560q^3\\
&+62990415312330q^4+31897502039761512q^5+O(q^6).
\end{aligned}
\]

Since \(2\binom{121}{11}=2553499930053072\), the final coefficient of \(\theta_L\) is \(34451001969814584\).

Every weight-sixty level-one modular form has a unique expansion in

\[
E_4^{15},\ E_4^{12}\Delta,\ E_4^9\Delta^2,\ E_4^6\Delta^3,\ E_4^3\Delta^4,\ \Delta^5.
\]

These basis elements have successive initial exponents zero through five and leading coefficient one. Exact triangular comparison therefore yields

\[
\begin{aligned}
P_L(j)={}&j^5+10920j^4+13704540j^3+480844440j^2\\
&-2608537026150j+36558611902824.
\end{aligned}
\tag{5}
\]

The integer calculation is reproduced in [seed_theta_check.py](seed_theta_check.py). A separate coordinate-by-coordinate dynamic program independently reproduced all six theta coefficients and every coefficient in (5).

## Why the residual action is excluded

This section concerns the hypotheses of the [square-parity criterion](lattice-square-parity.md): \(n\) odd, \(\nu\) of exact order four, the full fixed lattice \(K=L^\nu\) either zero or of pairing content four, all pairings on \(N=L\cap\ker(\nu+1)\) even, and an actual order-four type-zero shifted lift. The [independently reviewed seed exclusion](lattice-seed-exclusion.md) proves the broader obstruction for a preserved full-rank sum of \(A_{2k}\) components. Here is its direct specialization to (2).

Every isometry of \(L\) preserves its full root system \(A_{120}\). Its rational action is therefore \(\nu=\epsilon\sigma\), where \(\epsilon\in\{1,-1\}\) and \(\sigma\in S_{121}\); see [Elkies, p. 6](https://people.math.harvard.edu/~elkies/M272.19/sep30.pdf#page=6). Since \(\nu^4=1\), the cycles of \(\sigma\) have lengths one, two, or four. Let \(f,b,c\) be their respective numbers. In particular \(f+2b+4c=121\), so \(f\) is positive and odd.

If \(\epsilon=1\), two fixed coordinates give a norm-two vector in \(K\), which is impossible. Hence \(f=1\). If a two-cycle exists, its coordinate sum minus twice the fixed coordinate gives a norm-six vector in \(K\), again impossible. Thus \(b=0\).

If \(\epsilon=-1\), three fixed coordinates give two vectors in \(N\) whose inner product is odd, which is impossible. Hence again \(f=1\). A two-cycle would give a norm-two vector in \(K\), so again \(b=0\).

In either case the rational trace on the zero-sum hyperplane is

\[
\operatorname{Tr}(\nu)=\epsilon(f-1)=0.
\]

Writing the eigenvalue multiplicities as \((r,t,s,s)\), this says \(r=t\). But the reviewed characteristic-shift/type calculation in the square-parity note gives

\[
t-r\equiv8n\equiv8\pmod{16},
\]

a contradiction. This excludes every action with the required hypotheses on this seed, regardless of the chosen fixed-space shift. It uses the full fixed lattice condition, not a condition on a shift kernel.

## Every order-four automorphism

The stronger statement uses conjugacy inside the VOA automorphism group. For any positive-definite even unimodular lattice \(L\) of rank \(24n\), let \(W_{\mathrm{root}}\) denote its root Weyl group. Suppose

\[
O(L)/W_{\mathrm{root}}\ \text{has no element of order four}.
\tag{6}
\]

Then every actual order-four, type-zero automorphism \(g\) of \(V_L\), with its canonical holomorphic orbifold \(X\), satisfies

\[
\boxed{12\mid\dim X_n.}
\tag{7}
\]

Indeed, [Höhn–Möller, Proposition 2.10 and Theorem 2.13, pp. 10–12](https://arxiv.org/pdf/2010.00849v3#page=10) identify the outer group with \(O(L)/W_{\mathrm{root}}\) and conjugate every finite-order VOA automorphism to

\[
g'=\widehat\mu\,e^{2\pi i h_0},
\qquad
\mu\in H_\Delta,\quad
h\in(L^\mu)\otimes\mathbb Q,
\]

where the simple-root-system stabilizer \(H_\Delta\subset O(L)\) maps isomorphically onto the outer quotient. Thus this uses an actual subgroup of lattice isometries, not an arbitrary quotient lift. The action of \(g'\) on the Heisenberg Cartan subalgebra is precisely \(\mu\), so \(\mu^4=1\). Condition (6) and \(H_\Delta\cong O(L)/W_{\mathrm{root}}\) imply \(\mu^2=1\). The [reviewed order-four theorem for underlying lattice order at most two](lattice-order-four.md#underlying-lattice-isometry-of-order-at-most-two) now gives (7). Conjugacy preserves twisted conformal weights, type, and the character of the canonical orbifold. All possible standard-lift doubling and rational shifts are already included in that theorem.

For \(L=A_{120}[11]\), every coordinate permutation preserves \(L\): it sends \(\lambda\) to a vector congruent to \(\lambda\) modulo \(A_{120}\). Negation also preserves \(L\). Conversely every lattice isometry preserves the full root system \(A_{120}\), so

\[
O(L)=\{\pm1\}\times S_{121},
\qquad
W_{\mathrm{root}}=S_{121},
\qquad
O(L)/W_{\mathrm{root}}\cong C_2.
\tag{8}
\]

Hence (7) covers every order-four type-zero automorphism of this seed. An initial presentation using a lattice isometry \(\nu=\pm\sigma\) of order four need not be a representative in \(H_\Delta\); its permutation part can be removed by VOA conjugacy, with a corresponding change of shift. No fixed-lattice or shift-kernel pairing hypothesis is imposed in this corollary.

The same argument applies to \(A_{m^2-1}[m]\) for every odd \(m\ge5\) for which \(24\mid m^2-1\). Its full root system is \(A_{m^2-1}\), its outer quotient is \(C_2\), and every type-zero order-four orbifold satisfies (7). More generally, an outer quotient of exponent at most two is sufficient for (6).

## Primary-source scope

[Borcherds, *Automorphic forms on \(O_{s+2,2}(\mathbb R)\) and infinite products*, Theorem 12.1, printed p. 37](https://math.berkeley.edu/~reb/papers/on2/on2.pdf#page=37), proves that the constant Fourier coefficient of \(\theta_L/\Delta^n\) is divisible by twenty-four. Its Weyl-vector argument gives an integral pairing, without asserting that pairing is even. Combining this theorem with the reviewed congruence \(\operatorname{CT}P(j)\equiv P(0)\pmod{24}\) proves \(24\mid P_L(0)\). Equation (1) rules out the proposed general strengthening for \(P_L(0)\); it does not identify that polynomial constant with the Fourier constant.

[Hopkins, *Algebraic Topology and Modular Forms*, Theorem 5.10 and §5.4, printed pp. 297–299](https://arxiv.org/pdf/math/0212397#page=15), states \(24\mid P_L(0)\) directly and supplies an analytic proof. Proposition 5.12 also proves the existence of a nonequivariant topological modular form mapping to the lattice theta series. These are lattice results with no order-four isometry or type-zero hypothesis; they assert no factor-forty-eight conclusion and no equivariant refinement that would settle the residual action problem.

Whole-lattice Gaussian classification also misses the odd-\(n\), type-zero branch. The Gaussian structures in [Hentschel–Krieg–Nebe, *On the classification of even unimodular lattices with a complex structure*, introduction](https://www.math.rwth-aachen.de/~Gabriele.Nebe/papers/cla_unim_la_MHuAKuGN.pdf#page=2) require an isometry with minimal polynomial \(x^2+1\). For \(\nu^2=-1\) on all of \(L\), the multiplicities are \((r,t,s)=(0,0,12n)\). The lattice twisted-weight formula gives

\[
\rho=\frac{3s}{32}=\frac{9n}{8},
\qquad
16\rho\equiv2n\equiv2\pmod4.
\]

There is no fixed-space shift because \(K=0\). The standard lift has order four, since \((x,\nu^2x)=-(x,x)\) is even. Thus these whole-lattice Gaussian actions have type two when \(n\) is odd. A Gaussian moving complement in the target problem generally has nontrivial discriminant and cannot be substituted into a theorem for an entire unimodular Gaussian lattice.

Finally [Skoruppa, *Reduction mod \(\ell\) of theta series of level \(\ell^n\)*, Theorem 1](https://arxiv.org/pdf/0807.4694#page=7), obtains a theta congruence modulo the prime from an automorphism of prime-power order. Its orbit argument alone does not produce a congruence modulo sixteen for an order-four action.

These inspected results supply no extra parity theorem with the required type-zero hypotheses. This is a bounded source audit, not a proof that no such theorem exists. The remaining precise question is whether the actual type-zero action forces the seed's polynomial constant into \(48\mathbb Z\), despite the existence of indecomposable seeds with the opposite parity.

## Independent review

The source agent derived the lattice and supplied the occupation-number computation in [seed_theta_check.py](seed_theta_check.py). The supervising literature agent separately reproduced the rank-120 theta and polynomial coefficients by coordinate dynamic programming. A fresh reviewer and its independent reviewer passed the construction, indecomposability argument, exact coefficient calculation, specialized action exclusion, and Gaussian type calculation; the fresh reviewer also checked the character by Laurent-series elimination. The script passes all exact assertions for \(A_{24}[5]\), \(A_{48}[7]\), and \(A_{120}[11]\). No VOA counterexample or compatible residual order-four action is asserted.

The arithmetic reviewer and construction reviewer separately passed the stronger every-order-four-automorphism corollary. Both checked the actual subgroup \(H_\Delta\), the order argument on the Heisenberg space, the applicability of the completed shifted order-four theorem, the isometry group of \(A_{120}[11]\), and the stated odd-\(m\) family. The supervising root agent also read and passed this corollary against the previously audited normal-form source.
