# Theta congruence source audit

This bounded primary-source audit answers the [seed assignment](order-nine-seed-assignment-2026-10-06.md), using the frozen [shell criterion](../work/order-nine-balanced-shell.md). It does not reopen predecessor certificates. No verified theorem in the sources below supplies the missing factor three. The inaccessible Dummigan source remains unverified; this is not a claim that the literature contains no such theorem.

## Target

Retain the actual even unimodular lattice of rank $24n$, the balanced order-nine action, its local module

\[
L\otimes\mathbb Z_3\cong\mathbb Z_3[C_9]^r\oplus\mathbb Z_3[\zeta_9]^{t-r},
\qquad K=L^\nu=J(9),\qquad F=L^{\nu^3}=B(3),
\]

and the remaining hypotheses of the balanced theorem, including $3\nmid n$. The established target is

\[
\frac{P_L(0)}9\equiv
\sum_{b=0}^{\lfloor(n-1)/3\rfloor}
\frac{N_{n-3b}}9\,p_{8n}(b)\equiv0\pmod3.
\]

Orbit counting already gives $(\Theta_L-\Theta_F)/9\in\mathbb Z[[q]]$. A theorem yielding only a congruence modulo three, or merely the integrality of these quotients, does not establish their required weighted cancellation.

## Automorphism theorem

[Schulze-Pillot, *Some congruences for Siegel theta series*, Theorem 3.1, printed p. 3](https://arxiv.org/pdf/1412.7473#page=3), starts with an even unimodular positive definite lattice and an automorphism of odd **prime** order $p$. If the fixed rank is $m_0$, the degree-$m_0$ Siegel theta series is annihilated modulo $p$ by the determinant-weighted theta operator, unless the lattice has a proper orthogonal summand of rank $m_0$. The proof counts orbits of tuples and uses divisibility of the fixed-lattice determinant. Applying this to $\nu^3$ only yields modulus three, in a higher-degree theta statement. It supplies neither modulus $27$ nor a statement about the divided elliptic shell coefficients.

[Skoruppa, *Reduction mod $\ell$ of theta series of level $\ell^n$*, Theorem 1, PDF p. 7](https://arxiv.org/pdf/0807.4694#page=7), proves $\theta_M\equiv\theta_{M^\sigma}\pmod\ell$ for an even integral lattice and an automorphism of $\ell$-power order. Its orbit proof works for $\ell=3$, but the conclusion remains modulo $\ell$. The paper's separate Main Theorem, PDF pp. 1–2, assumes $\ell\ge5$: an even lattice of $\ell$-power level has theta series congruent modulo $\ell$ to a level-one form of weight $e(M)/2$, where $e(M)$ is the sum of the elementary divisors of a Gram matrix. Thus this main lowering theorem cannot be invoked at three. Neither result treats division of a difference by nine.

## Weight theorem

[Serre, *Formes modulaires et fonctions zêta $p$-adiques*, §1.3, Theorem 1, printed p. 198](https://math.uchicago.edu/~fcale/Files/SerreP-adic.pdf#page=8), gives the following implication for rational level-one forms, $p\ge3$, and a nonzero first form:

\[
v_p(f-g)\ge v_p(f)+m
\quad\Longrightarrow\quad
k_f\equiv k_g\pmod{(p-1)p^{m-1}}.
\]

Theorem $1'$ on printed p. 203 gives the corresponding statement for nonzero $p$-adic forms and their weights. For normalized theta series, a congruence modulo nine consequently constrains the weights modulo six. This implication cannot be reversed to upgrade coefficient precision.

An elementary illustration is $\Theta_{E_8^3}=E_4^3\equiv1\pmod9$, whereas $[q]E_4^3=720$ is not divisible by $27$. This is an illustration of the limitation of a general weight argument, **not** a counterexample under the full balanced hypotheses.

## Level approximation

[Böcherer–Nagaoka, *On $p$-adic properties of Siegel modular forms*, Corollary 3.10 and Theorem 3.11, printed p. 10](https://arxiv.org/pdf/1305.0604#page=10), apply for odd $p$ to rational scalar forms of trivial character on $\Gamma_0(p^m)$. For $m\ge2$, a weight-$k$ form admits an approximation modulo $p^i$ at level $p^{m-1}$ with weight

\[
k+k(p^i-1)p^{i-1}.
\]

Thus a qualifying level-nine theta series has a level-three approximation modulo $27$ of weight $235k$. Theorem 3.11 establishes $p$-adic modularity by continued level reduction. These are existence and approximation statements. They do not identify the approximating form with the theta series of the required companion or fixed lattice, force a vanishing coefficient, or bound the filtration of a theta difference divided by nine.

## Singular form structure

The [author-hosted version of Böcherer–Kikuta, *Structure theorem for mod $p^m$ singular Siegel modular forms*, dated July 31, 2025](https://kikuta.yohamanzokuja.com/boecherer-kikuta_MZ_R.pdf#page=9), still states Theorem 3.2 with $p>r_0+1$, even singular rank $r_0$, and degree $d+r_0$ with $d\ge r_0$. A form **already assumed** singular modulo $p^m$ is expressed modulo the same power as a linear combination of rank-$r_0$ theta series. At $p=3$, the bound excludes every positive even $r_0$. Extending that bound is explicitly Conjecture 3.4, not a theorem in this version.

Theorem 2.3, printed p. 6, does allow any odd prime: singularity modulo $p^m$ of rank $r_0$ implies $(p-1)p^{m-1}\mid2k-r_0$. It assumes the coefficient divisibility whose consequences it studies; it does not manufacture one additional power of $p$. Neither theorem establishes singularity modulo $27$ or a filtration drop for the present divided difference.

## Construction result

[Hentschel–Nebe, *Hermitian modular forms congruent to 1 modulo $p$*, Theorem 3.3, printed p. 4](https://www.math.rwth-aachen.de/~Gabriele.Nebe/papers/Hermmod3.pdf#page=4), assumes an imaginary quadratic field of discriminant $-\ell$ and a prime $p\equiv1\pmod4$ with $p\nmid\ell$. It constructs Hermitian theta series of weight $p-1$ congruent to one modulo $p$, in arbitrary genus. It excludes $p=3$, constructs a new lattice, and only yields the prime modulus.

Dummigan's 1999 chapter and the [Dummigan–Tiep article](https://doi.org/10.1006/jnth.1998.2234) were located bibliographically, but their full texts were not accessible in this bounded search. No theorem from those inaccessible texts is being asserted or ruled out. Nozaki's [author paper, Theorem 2.1, PDF p. 3](https://catalog.lib.kyushu-u.ac.jp/opac_download_md/14752/note.pdf#page=3), quotes a special case of Dummigan–Tiep Theorem 3.2: construction of an even unimodular lattice with theta congruent to one modulo $p$. That quoted existence statement does not control a given balanced lattice or a congruence modulo $p^3$.

## Companion criterion

The proposed companion formulation pinpoints the missing theorem. If an actual companion $L_a$ of the same rank has the same cube-fixed theta series, orbit counting gives

\[
H=\frac{\Theta_L-\Theta_{L_a}}9\in M_{12n}(\mathrm{SL}_2(\mathbb Z))\cap\mathbb Z[[q]].
\]

Write the integral triangular expansion

\[
H=\sum_{b=0}^n h_b E_4^{3(n-b)}\Delta^b.
\]

Then $h_n=(P_L(0)-P_{L_a}(0))/9$. The required transfer modulo $27$ is exactly $h_n\equiv0\pmod3$. A strict drop of the classical level-one filtration of $H\bmod3$ below $12n$ would suffice: the reduction of a lower-weight integral form has $\Delta$-degree below $n$, using $E_4\equiv E_6\equiv1\pmod3$ and the triangular integral basis. None of the verified sources above provides this drop from a $C_9$ action or shared local data.

The formal perturbation already recorded in the seed assignment changes $\Theta_L$ by $72\Delta^n$, hence changes $H$ by $8\Delta^n$. It illustrates the exact coefficient left uncontrolled by the existing scalar and orbit constraints. It is not an actual-lattice construction.

The bounded search therefore leaves a precise requirement: a theorem about the reduction modulo three of this divided theta difference, or an equivalent constraint on the weighted shell count. General theta congruence, level approximation, and weight compatibility do not fill that requirement.
