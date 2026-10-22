# Translation Cartier quotient

Status: a vertex-algebra construction from translation Tate cohomology in characteristic $p$, with an explicit singular OPE correction at two. The accepted DVR coordinate model makes this available for every target VOA at $p=2,3$. The [companion collision complex](cyclic-collision-complex.md) constructs integral cyclic chain maps and divided Euler moments. Neither construction yet supplies a vanishing class or finite trace proving Lin–Pei. Sources accessed on 2026-10-22.

## Arithmetic model

For every VOA in the [specified complex class](../input/01-lin-pei-divisibility.md) and each prescribed residue characteristic $p=2,3$, the accepted [genus-zero coordinate-hull theorem](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md#statement) supplies a graded mode-closed model $V_A$ over a DVR $A$, inside a characteristic-zero form whose complex extension is the given VOA. Every graded piece is finite free of the original dimension; the model contains the vacuum and conformal vector and is stable under divided translations and all coordinate distributions.

Use this $V_A$ for the integral construction, and its residue vertex algebra $V_\kappa=V_A\otimes_A\kappa$ when passing to characteristic $p$. Thus these constructions are available for every target VOA through the supplied DVR model. They require neither a perfect invariant pairing nor $C_2$-cofiniteness, simplicity, or rationality of the reduction. The coordinate-hull theorem is used in its stated scope; none of these extra reduction properties is inferred.

For the algebraic formulas, write $V_R$ over a commutative base ring $R$; the intended instances are $R=A$ and $R=\kappa$. No perfection assumption on the residue field is needed. When a diagonal comparison $a\mapsto a^{\otimes p}$ is used, it is Frobenius-semilinear and should be written as a linear map from $F_\kappa^*V_\kappa=\kappa\otimes_{\kappa,F_\kappa}V_\kappa$, rather than identified with $V_\kappa$ by taking scalar roots. One may also extend the residue field; this does not change the finite graded ranks.

Write

\[
D^{(m)}a=a_{(-m-1)}\mathbf1,\qquad T=D^{(1)},\qquad
E(z)=\sum_{m\geq0}z^mD^{(m)}.
\]

The vertex identities give

\[
D^{(a)}D^{(b)}=\binom{a+b}{a}D^{(a+b)},\qquad
E(z)E(w)=E(z+w),
\tag{1}
\]

together with skew symmetry and translation covariance

\[
Y(a,z)b=E(z)Y(b,-z)a,\qquad
E(z)Y(a,w)E(-z)=Y(a,w+z).
\tag{2}
\]

The last expression uses the usual formal expansion, or the corresponding identity after clearing poles. Jiao–Li–Mu, [arXiv:1711.00985v2, Section 2, equations (2.4), (2.8)–(2.11)](https://arxiv.org/html/1711.00985v2#S2), records this divided-power formalism. That paper's standing characteristic assumption is $p>2$; the characteristic-two statements below follow directly from the displayed integral identities.

## Translation Cartier quotient

Here work over a field $k$ of characteristic $p$, with a vertex algebra carrying the iterative divided translations (1). Then

\[
T^p=p!D^{(p)}=0.
\]

Define

\[
H_T(V)=\ker(T:V\to V)\big/T^{p-1}V.
\tag{3}
\]

For $p=2$, this is ordinary cohomology of the square-zero operator $T$. For general $p$, it is the degree-zero Tate quotient for the $p$-nilpotent translation operator.

The kernel of $T$ is closed under every vertex product. Its subspace $T^{p-1}V$ is an ideal in that kernel: if $Ta=0$, then the derivation rule gives

\[
a_{(m)}T^{p-1}b=T^{p-1}(a_{(m)}b),
\qquad
(T^{p-1}b)_{(m)}a=T^{p-1}(b_{(m)}a).
\tag{4}
\]

All divided translations preserve the kernel and image because they commute with $T$. Hence (3) first inherits the original vertex products and divided translations, with ordinary translation equal to zero. The derivative identity then implies that its fields have only mode indices congruent to $-1$ modulo $p$.

There is consequently a second vertex algebra structure on the same quotient, defined by

\[
[a]_{(m)}^{\mathrm{Car}}[b]
=[a_{(p(m+1)-1)}b],
\qquad
D_{\mathrm{Car}}^{(r)}=[D^{(pr)}].
\tag{5}
\]

Its field is obtained by changing the variable from $z^p$ to a new variable $w$. Vacuum and truncation follow directly. For clarity, the Jacobi assertion can be checked in modes without invoking a characteristic-zero coordinate change.

In the original Borcherds identity use indices

\[
M=pm,\qquad N=p(n+1)-1,\qquad R=p(r+1)-1.
\]

The left side and the first term on the right retain only summation indices $i=pj$; the second term on the right retains only $i=pj+p-1$. The required binomial reductions are

\[
\binom{pm}{pj}\equiv\binom mj,\qquad
\binom{pr+p-1}{pj}\equiv
\binom{pr+p-1}{pj+p-1}\equiv\binom rj
\pmod p.
\tag{6}
\]

These identities also hold for negative upper indices by expanding $(1+t)^{pm}=((1+t)^p)^m$ as a formal power series. The remaining indices and signs give exactly the Borcherds identity for (5). Finally, (1) and (6) give the iterative divided-translation law for $D_{\mathrm{Car}}^{(r)}$. Thus (5) is a vertex algebra, with ordinary translation $[D^{(p)}]$.

This construction does not assert that (3) is supported in weights divisible by $p$. Dividing the inherited grading by $p$ gives the mode-degree convention for (5), potentially with fractional weights. Nor is a conformal vector for the new structure supplied automatically.

## A singular OPE correction

In characteristic two, a normal square need not be translation-closed. The exact identity is

\[
T(v_{(-1)}v)
=\sum_{j\geq0}D^{(2j+2)}(v_{(2j)}v).
\tag{7}
\]

Indeed, writing $v=v_{(-1)}\mathbf1$, the left side equals $[v_{(-2)},v_{(-1)}]\mathbf1$. In the commutator formula $\binom{-2}{i}=(-1)^i(i+1)$ vanishes modulo two unless $i$ is even, giving (7). The sum is finite by truncation.

For a conformal vector $\omega$, only its $i=0$ even nonnegative self-product contributes: $\omega_{(0)}\omega=T\omega$. Thus

\[
T(\omega_{(-1)}\omega)=D^{(3)}\omega,
\qquad
T\bigl(\omega_{(-1)}\omega+D^{(2)}\omega\bigr)=0.
\tag{8}
\]

Here $D^{(2)}T=3D^{(3)}$ and $TD^{(2)}=3D^{(3)}$, which equal $D^{(3)}$ in characteristic two. This is an explicit corrected collision state, derived solely from the conformal OPE.

The [full two-point collision](cyclic-collision-complex.md#full-collision-map) already packages these corrections: $Y(v,z)v$ is closed for $E(z)-1$ modulo two. Since

\[
z^{-1}(E(z)-1)=T+zD^{(2)}+z^2D^{(3)}+\cdots,
\tag{9}
\]

it gives an actual square-zero deformation of the translation differential. Its leading quotient is (3) at $p=2$, and the first induced divided translation is the ordinary translation of (5). No convergence or degeneration claim for an associated spectral sequence is made.

Passing first to the modular commutative quotient would erase this construction. The relevant quotient uses

\[
C_2^{\mathrm{mod}}(V)
=\operatorname{span}\{a_{(-2-j)}b:j\geq0\},
\]

and therefore kills every $D^{(r)}a$ for $r>0$. This is the distinction in [Jiao–Li–Mu, equations (2.22)–(2.23), Proposition 2.13](https://arxiv.org/html/1711.00985v2#S2). Frobenius multiplication exists in that quotient, but the translation Cartier differential must be constructed before taking it.

## Remaining realization

The quotient (3), reindexed vertex products (5), and corrected collision state (8) are concrete operations involving the non-vacuum OPE. They fit the characteristic-two leading differential of the [integral collision construction](cyclic-collision-complex.md). They do not identify a quotient of rank $\dim V_n$, supply a conformal vector for the successor vertex algebra, or prove that the diagonal sewing classes cancel.

An application to Lin–Pei still needs a finite coefficient-sensitive trace comparison retaining $n\dim V_n$ and the required relative cancellation. The accepted coordinate-hull theorem already supplies the integral model for every target VOA. Ordinary translation, its Cartier successor, and the full collision map are therefore available operations on that model and its reduction; the required cancellation and index statement remain unproved.
