# Rank-seventy-two even defect one

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this result, and the Markdown style skill is applied. This note closes the rank-seventy-two case of the [ordinary even-defect-one residue](order-eight-even-fourth-residue.md), using an actual rank-forty even unimodular overlattice of the scaled dual.

## Result

Let \(L,\nu,g\) satisfy the hypotheses of the [ordinary-lattice residue theorem](order-eight-even-fourth-residue.md), with \(n=3\). Thus \(L\) has rank 72, the actual automorphism \(g\) has order eight and type zero, the fixed and negative lattices have full bilinear content eight, the second glue excess is zero, the fourth-twisted defect is one, and \(L^\nu/\sqrt8\) is even. Then

\[
\boxed{12\mid\dim\left(V_L^{\operatorname{orb}(g)}\right)_3.}
\]

The equations \(8\mid r\), \(0<r\le3n\), and \(m=n-r/4\) force \(r=8,m=1\). Retain the actual lattices \(P=P_F\), \(J=A+2A^*\), \(Q=L^{\nu^4}\) and their finite coupling from the [finite-coupling derivation](../msg/2026-10-06-even-fourth-finite-coupling.md). The completed even companion has the same critical residue, so the [dual-theta identity](../msg/2026-10-06-arithmetic-even-dual-theta-gate.md) reduces the claim to (3) below.

Only the decomposition of \(J/2J\) is used. No decomposition of the positive definite lattice \(J\) is assumed.

## Actual neighbor

The [rank-sixteen classification](../msg/2026-10-06-rank16-swap-review.md) gives \(P=E_8\perp E_8\), with the involution exchanging the factors. For completeness, the two even unimodular rank-sixteen lattices are \(E_8^2\) and \(D_{16}^+\), by [Chenevier–Lannes, Chapter II, Corollary 3.6](https://arxiv.org/pdf/1409.7616#page=46). Here \(P^\sigma\cong\sqrt2E_8\) has no root and rank eight. A rank-eight involution of the \(D_{16}\) root system is a signed coordinate permutation and necessarily fixes a root. An involution of \(E_8\) with no fixed root is \(-1\): a generic vector in its negative eigenspace is regular, so the negative of the involution fixes a Weyl chamber and hence every simple root, since the \(E_8\) diagram has no symmetry. Therefore an involution preserving the two \(E_8\) factors would have fixed rank zero. It must exchange them and is conjugate to the ordinary swap.

The actual finite coupling therefore gives

\[
J/2J=H\perp E_1\perp E_2,
\]

where all three summands have plus type and dimension eight, and \(\iota\) exchanges \(E_1,E_2\) while preserving \(H\). Write \(N=1+\bar\iota\).

The map \(1+\iota\) on \(J\) has determinant \(2^{12}\), and its elementary divisors are one or two because \((1+\iota)(1-\iota)=2\). Thus \(N\) has rank twelve on \(J/2J\). Its rank on \(E_1\perp E_2\) is eight, so its rank on \(H\) is four. Moreover

\[
q(Nv)=q(v)+q(\bar\iota v)+b(v,\bar\iota v)=0,
\]

using \(B(y,\iota y)=0\). Consequently

\[
\Lambda=NH\subset H
\]

is a maximal totally singular four-dimensional subspace, fixed pointwise by \(\bar\iota\).

Retain the actual isometry \(f:P/2P\to E_1\perp E_2\). Define

\[
T=\frac1{\sqrt2}\left\{(x,y)\in P\perp J:
\bar y=f(\bar x)+h,\ h\in\Lambda\right\}.
\tag{1}
\]

The code in the braces modulo \(2(P\perp J)\) is \(\operatorname{graph}(f)\perp\Lambda\). It is totally singular of dimension \(16+4=20\) in a forty-dimensional nondegenerate quadratic space. Hence (1) is an actual positive definite even unimodular lattice of rank forty. The action \(\sigma\perp\iota\) preserves it.

The sublattice corresponding to \(h=0\) is exactly

\[
R=\sqrt2Q^*.
\tag{2}
\]

Thus \(T\setminus R\) consists of the vectors in (1) with \(h\ne0\). The target from the [dual-theta identity](../msg/2026-10-06-arithmetic-even-dual-theta-gate.md) is

\[
\#R_4\equiv |J_2|\pmod{16}.
\tag{3}
\]

Indeed at \(m=1\) the constant terms of \(\Theta_{Q^*}\) and \(\Theta_J\) cancel, so the dual coefficient is exactly \(\#R_4-|J_2|\).

## Rank-forty shell

Every even unimodular rank-forty lattice has

\[
\Theta_T=E_4^5+cE_4^2\Delta,\qquad c=|T_2|-1200.
\]

The integer \(c\) is even by antipodal root pairing. Since

\[
[q^2]E_4^5=586800\equiv0\pmod{16},
\qquad
[q^2]E_4^2\Delta=456\equiv8\pmod{16},
\]

one obtains

\[
\#T_4\equiv0\pmod{16}.
\tag{4}
\]

It remains to count the norm-four vectors in \(T\setminus R\). Their representatives satisfy \(x^2+y^2=8\).

## Pure contribution

Write \(j_b(t)=\#\{y\in b+2J:y^2=2t\}\). For \(x=0\), the residue of \(y\) lies in \(\Lambda\setminus\{0\}\) and \(y^2=8\). The [Niemeier coset identity](niemeier-coset-parity.md) gives, for every nonzero singular class \(h\),

\[
j_h(4)=R_h+48-24j_h(2),
\qquad
R_h=\sum_{\rho\in J_2}(-1)^{b(h,\bar\rho)}.
\]

The term \(24j_h(2)\) is divisible by 48, because \(j_h(2)\) is even. There are fifteen nonzero elements of \(\Lambda\). For each root, summing its character over these fifteen elements gives either fifteen or minus one, both congruent to minus one modulo sixteen. Therefore

\[
\sum_{0\ne h\in\Lambda}j_h(4)\equiv-|J_2|\pmod{16}.
\tag{5}
\]

The constant contribution \(15\cdot48=720\) is divisible by sixteen.

## Mixed contribution

Put \(U=E_8/2E_8\). The low coset counts in \(E_8\) are two norm-two vectors on each anisotropic class, sixteen norm-four vectors on each nonzero singular class, and fifty-six norm-six vectors on each anisotropic class. One can derive these without an inventory from the same coset modularity used in the [Niemeier note](../work/niemeier-coset-parity.md): with its weight-two forms \(B=q+4q^3+\cdots\) and \(C=1+24q^2+\cdots\), a rank-eight anisotropic coset theta series is \(2CB\), while a nonzero singular one is \(16B^2\). The coefficients two and sixteen are fixed by the opposite-cusp constant \(2^{-8}\), since \(CB\) and \(B^2\) have opposite-cusp constants \(2^{-9}\) and \(2^{-12}\). In particular \(2[q^3](CB)=2(4+24)=56\). The zero class is \(\Theta_{E_8}(4\tau)\) and has no nonzero vector of these norms. Thus, for \(P=E_8^2\):

* Norm two has coefficient two on \((a,0)\) or \((0,a)\) with \(q(a)=1\).
* Norm four has coefficient sixteen on the single nonzero singular classes and coefficient four on pairs of anisotropic classes.
* Norm six has coefficient fifty-six on the single anisotropic classes and coefficient thirty-two on a pair consisting of one anisotropic and one nonzero singular class.

All other classes have zero coefficient at the indicated norm.

For \(x^2=y^2=4\), the coefficient-sixteen terms vanish modulo sixteen. For the coefficient-four terms, both projections in \(E_1,E_2\) are anisotropic. The permitted set of nonzero \(y\), including \(h\in\Lambda\setminus\{0\}\), is \(\iota\)-stable, so it is a union of four-element \(\iota\)-orbits. Its contribution is therefore divisible by sixteen.

For \(x^2=6,y^2=2\), the coefficient-thirty-two terms vanish. Each coefficient-fifty-six term is multiplied by an even root count in its exponent-two coset. Hence this contribution is also divisible by sixteen.

For \(x^2=2,y^2=6\), the action of \(\iota\) exchanges the two possible single-anisotropic projections. Their counts agree. The contribution is therefore \(4G\), where

\[
G=\sum_{\substack{a\in E_1,\ q(a)=1\\0\ne h\in\Lambda}}
j_{h+a}(3).
\tag{6}
\]

There are \(120\cdot15\) classes in this sum, all anisotropic. Their norm-six identity gives

\[
G=2(120)(15)-4\sum j_{h+a}(1)
+\frac18\sum_{\rho\in J_2}
\left(\sum_{\substack{a\in E_1\\q(a)=1}}(-1)^{b(a,\bar\rho)}\right)
\left(\sum_{0\ne h\in\Lambda}(-1)^{b(h,\bar\rho)}\right).
\tag{7}
\]

The first two terms vanish modulo four. For a plus-type quadratic space of dimension eight, its anisotropic Fourier sum is 120 at zero and \(-8(-1)^{q(v)}\) at a nonzero argument \(v\). Therefore its quotient by eight satisfies

\[
\frac18\sum_{q(a)=1}(-1)^{b(a,v)}
\equiv-(-1)^{q(v)}\pmod4;
\]

at zero this uses \(120/8=15\equiv-1\pmod4\). The second parenthesis in (7) is fifteen or minus one, hence minus one modulo four. Consequently the last term in (7) is congruent modulo four to

\[
\sum_{\rho\in J_2}(-1)^{q_{E_1}(\operatorname{pr}_{E_1}\bar\rho)}
=|J_2|-2\#\{\rho\in J_2:q_{E_1}(\operatorname{pr}_{E_1}\bar\rho)=1\}.
\]

The root number is \(24h_J\), and the second set is antipodally paired. The displayed integer is thus divisible by four. This proves \(4\mid G\), so the last mixed contribution is divisible by sixteen.

There is no \(x^2=8,y=0\) contribution: \(y=0\) forces both \(f(\bar x)=0\) and \(h=0\) in the orthogonal decomposition, contrary to membership in \(T\setminus R\).

## Divisibility

Equations (5)–(7) show

\[
\#(T\setminus R)_4\equiv-|J_2|\pmod{16}.
\]

Combining with (4) gives (3). The actual dual-theta gate therefore makes the ordinary-lattice residue zero modulo sixteen. Its factor three is already known from ordinary lattice divisibility. The canonical tower in the residue theorem gives \(12\mid\dim(V_L^{\operatorname{orb}(g)})_3\), proving the result.

Every lattice and action used in (1) is constructed from the original actual coupling. No rank-seventy-two shell inventory or hypothetical global splitting of \(J\) is used. The argument establishes this rank-seventy-two case; it does not prove the unrestricted higher-rank residue.

## Review

The [initial complete derivation](../msg/2026-10-06-arithmetic-rank40-neighbor-cancellation.md) received independent full-proof PASS from the [dyadic reviewer](../msg/2026-10-06-dyadic-rank40-cancellation-review.md), [square-projection reviewer](../msg/2026-10-06-square-rank40-neighbor-review.md), and [research supervisor](../msg/root-rank40-cancellation-review-2026-10-06.md), including the finite Lagrangian, actual overlattice, low \(E_8\) coset coefficients, and all four norm-four contributions. The rank-sixteen classification was separately derived and independently reviewed. The author reopened its primary source and checked the complete argument. The author, dyadic cross-reader, and square-projection cross-reader then freshly read and passed this entire saved work-level note, including the specialization, compressed classification, and rank-eight coset modular derivation. Final saved-file review: **PASS**.
