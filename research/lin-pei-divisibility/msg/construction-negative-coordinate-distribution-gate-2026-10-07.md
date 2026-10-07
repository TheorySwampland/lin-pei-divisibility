# Negative coordinate distribution gate

Status: author verification and independent complete root review **PASS**, including the strengthened saturation argument. The argument supplies an integral pairing and coordinate distributions on a grade-wise finite orbit lattice. The subsequent [genus-zero hull theorem](../work/genus-zero-coordinate-hull.md) closes the multiplication gap identified here by bounding its entire vertex-algebra hull. Finite generation remains separate, and the [cofiniteness boundary](../work/coordinate-hull-cofiniteness-boundary.md) disproves an automatic inference from the listed model properties. This is not a proof of the [fixed divisibility target](../input/problem.md).

## Calculation

Fix the coordinate convention

\[
U(z+\epsilon z^{m+1})=1-\epsilon L_m,
\qquad \epsilon^2=0.
\]

The Laurent family \(f_a(z)=z+a/z\) is interpreted over a ring with nilpotent \(a\), or formally in \(a\). Its logarithm as a substitution operator is

\[
\log f_a=
\left(a z^{-1}+\frac{a^2}{2}z^{-3}
+\frac{a^3}{2}z^{-5}\right)\partial_z+O(a^4).
\tag{1}
\]

Thus, in characteristic zero, with \(A=L_{-2}\), \(B=L_{-4}\), and \(C=L_{-6}\),

\[
U(f_a)=\exp\left(-aA-\frac{a^2}{2}B
-\frac{a^3}{2}C+O(a^4)\right)
=\sum_{j\ge0}a^j Q_j.
\tag{2}
\]

Putting larger negative modes to the left gives

\[
\begin{aligned}
Q_0&=1, & Q_1&=-A,\\
Q_2&=\frac{A^2-B}{2}, &
Q_3&=-\frac{A^3}{6}+\frac{BA}{2}.
\end{aligned}
\tag{3}
\]

These are the distributions of the integral Laurent family, not the pure powers \((-L_{-2})^j/j!\). The \(C\)-term in \(Q_3\) cancels because \([A,B]=2C\).

Let

\[
v=Q_2\mathbf1=\frac{L_{-2}^2\mathbf1-L_{-4}\mathbf1}{2}.
\tag{4}
\]

Direct Virasoro commutation gives

\[
L_1v=-L_{-3}\mathbf1,
\qquad L_2v=(c/2+1)\omega,
\qquad L_3v=0,
\qquad L_4v=-c\mathbf1.
\tag{5}
\]

In particular, no denominator obstruction appears in these contractions at \(c=24n\). The normalized invariant norm is

\[
B(v,v)=\frac{c(c+6)}8=18n(4n+1),
\tag{6}
\]

also integral. These calculations do not prove closure under all modes of \(v\) or under higher distributions.

## Source

[Borcherds, *The fake Monster formal group*, §5, Lemma 5.6 and Theorem 5.7](https://arxiv.org/abs/math/9805123) constructs a smooth integral Hopf form \(U^+(\mathrm{Vir})\). Its action on an even self-dual lattice VOA is obtained by first proving the positive-coordinate action and then taking adjoints on the self-dual integral lattice. That proof does not establish the same action on an arbitrary strongly rational holomorphic VOA model with an integral but nonperfect pairing. The actual [conformal-line example](../work/one-dimensional-weight-two-voa.md) rules out automatically supplying such a perfect pairing at two and three.

[Osipov, *Formal Bott–Thurston cocycle and part of a formal Riemann–Roch theorem*, §§2–4](https://arxiv.org/abs/2211.15932) defines the formal Bott cocycle over arbitrary commutative rings. Proposition 3.1 gives integral coordinate factorization, and Proposition 4.1 gives the Lie cocycle used below. These results allow an additional saturation argument. The comparison with the twelfth power of the determinant extension is established over \(\mathbb Q\)-algebras; no integral determinant comparison is used here.

## Saturation

There is a useful boundedness observation. If \(M\) is the [positive-coordinate model](../work/local-coordinate-model.md), adjoint negative distributions are positive-coordinate distributions. Explicitly, for \(\iota(z)=1/z\), the convention above gives \(U(f)^\dagger=U(\iota\circ f^{-1}\circ\iota)\) on the negative subgroup with its splitting. For \(f_a\), the new coordinate is \(z+az^3+2a^2z^5+5a^3z^7+\cdots\), whose coefficients are integral. In general, substitution inverse and inversion turn an integral negative-coordinate family into an integral positive-coordinate family. Consequently any such negative distribution \(Q\) satisfies

\[
B(QM,M)=B(M,Q^\dagger M)\subseteq A.
\tag{7}
\]

Let \(N\) be the \(A\)-span of all negative orbit coefficients of \(M\), including nilpotent translations. Here “saturation” means this closure under orbit coefficients; it does not assert that the inclusion in \(M^\vee\) is saturated as a lattice inclusion. Thus \(M\subseteq N\subseteq M^\vee\). The span is graded, and every \(N_d\) is a finite free lattice of the original rank: it is an \(A\)-submodule of the finite free dual lattice and contains \(M_d\). The pairing on \(N\) is integral as well, by the following factorization argument.

Use Osipov's groups \(G_{-,1}\) and \(G_{+,1}\). Their coordinates respectively have the forms \(z+a_0+\sum_{i<0}a_i z^i\), with finitely many negative terms and all \(a_i\) nilpotent, and \(a_1z+a_2z^2+\cdots\), with \(a_1\) invertible. The latter is exactly the origin-fixing positive group already acting on \(M\). Proposition 3.1, equation (3.6), gives unique functorial factorization over every commutative ring. Write \(\theta(g)=\iota\circ g^{-1}\circ\iota\). For negative families \(g,h\), factor

\[
\theta(g)h=h'p',
\qquad h'\in G_{-,1},\quad p'\in G_{+,1}.
\tag{8}
\]

Products here are in the automorphism group of the Laurent-series ring, as in Osipov; its coordinate-substitution order is reversed. The formal Bott cocycle \(\beta\) is identically one on each of these two pure subgroups. Indeed, its Contou–Carrère symbol pairs two positive power-series units on the positive subgroup and two units with constant term one and only negative powers on the negative subgroup.

The central extension \(\beta^n\) has exactly the required normalization. For \(e_m=z^{m+1}\partial_z\), Osipov's Proposition 4.1 gives

\[
\operatorname{Lie}(\beta^n)(e_m,e_r)
=2n(m^3-m)\delta_{r,-m}.
\tag{9}
\]

Sending \(e_m\) to \(-L_m\) identifies this with the scalar central term of the Virasoro representation at \(c=24n\). No central shift of \(L_0\) occurs. On a nilpotent parameter ideal over a characteristic-zero algebra, logarithm and exponential identify the formal group and its Lie algebra. Therefore this central extension acts by the canonical Virasoro operators, and the splittings of both pure subgroups agree with the canonical positive and negative coordinate actions. This uses formal characteristic-zero integration with specified Lie action and splittings, not an integral determinant comparison.

Make this argument after base change \(R\to R\otimes_A K\), where \(K=\operatorname{Frac}(A)\), from a universal truncated parameter ring \(R\) over \(A\): take independent coefficients for \(g\) and \(h\), with powers of each parameter set to zero. The ring \(R\) is finite free over \(A\), so it embeds in \(R\otimes_A K\). Factorization (8) and the cocycle are already defined over \(R\). The operator identity over \(R\otimes_A K\) is

\[
U(\theta(g))U(h)=\mu\,U(h')U(p'),
\qquad
\mu=\frac{\beta(\theta(g),h)^n}{\beta(h',p')^n}
\in R^\times.
\tag{10}
\]

For \(u,v\in M\), adjointness and (10) now give

\[
\begin{aligned}
B(U(g)u,U(h)v)
&=\mu B(u,U(h')U(p')v)\\
&=\mu B(U(\theta(h'))u,U(p')v)\in R.
\end{aligned}
\tag{11}
\]

Both arguments of the last pairing belong to \(M\otimes_A R\), because \(\theta(h')\) and \(p'\) are positive coordinates. Extracting the two independent sets of parameter coefficients proves \(B(N,N)\subseteq A\). Every fixed coefficient is tested in some such truncated ring, so there is no assertion based only on integral-valued points.

The same argument gives stability under the coordinate distributions. Negative stability follows from the group law on the split negative subgroup. For positive stability, replace \(\theta(g)\) in (8)–(10) by a positive family with independent nilpotent parameters, and apply the factorization to its product with a negative family. The positive factor preserves \(M\); the negative factor and the integral scalar have coefficients in \(N\). Coefficient extraction proves stability under every positive distribution. On a fixed finite weight filtration the characteristic-zero positive action is polynomial in finitely many unipotent jets, so testing all nilpotent truncations proves its integral polynomial coaction. The scaling subgroup acts by integral weight characters. Consequently \(N\) retains the positive coordinate coaction and all negative coordinate distributions, with their central extension, and has an integral invariant pairing. Perfectness is neither assumed nor obtained.

## Multiplication boundary

The preceding proof does not show that \(N\) is closed under vertex products. Its containment in \(M^\vee\) is insufficient: \(M^\vee\) is an \(M\)-module and need not be a vertex subalgebra.

Negative coordinate covariance does not resolve that gap by treating \(U(f)\) as a vertex algebra automorphism. Its conjugation formula changes fields using local positive-coordinate operators and Laurent coordinate coefficients; meanwhile \(U(f)\mathbf1\ne\mathbf1\). It does not identify \(U(f)u\) with an ordinary automorphic transform of the vertex state \(u\).

Even a grade-wise finite Virasoro-module lattice, or separate induced lattices for highest-weight Virasoro summands, leaves the multiplication between those lattices to be controlled. No theorem establishing that control for the full problem class has been supplied here.

## Reduction boundary

Conditionally, if a mode-closed flat model is stable under \(Q_2\) and \(Q_3\), (3) yields

\[
L_{-2}^2=L_{-4}\pmod2,
\qquad L_{-2}^3=0\pmod3
\tag{12}
\]

as operators on its reduction. For the full quotient

\[
\mathcal C_2(M_k)=\operatorname{span}_k
\{u_{-r}w:r\ge2\},
\tag{13}
\]

these imply \([\omega]^2=0\) at two and \([\omega]^3=0\) at three. This is a statement about the full span (13), not an identification with the span of only \((-2)\)-products in positive characteristic.

The added state (4) is itself a possible new strong generator. Its reduction need not be a polynomial in the old generators: the identity \(2v=L_{-2}^2\mathbf1-L_{-4}\mathbf1\) cannot be solved for \(v\) modulo two. Repeated saturation by all negative distributions can introduce further divided states. A finite strong generating set for that saturated model, or a finite-dimensional quotient (13), has not been proved. Nilpotence of the original conformal generator therefore does not prove cofiniteness.

Within this note, closure under all state modes and finite strong generation are separate missing steps. The subsequent [genus-zero hull theorem](../work/genus-zero-coordinate-hull.md) resolves the first by bounding all multipoint correlations and the full mode hull. The second remains open for that minimal hull; the [actual model boundary](../work/coordinate-hull-cofiniteness-boundary.md) shows that the listed coordinate and pairing properties alone do not imply it. No critical-rank congruence follows from the present calculation.

## Review

The author read back the original assessment, and a bounded algebra check independently confirmed the low distribution coefficients and contractions. The root independently read that complete note and checked its formulas, source scopes, and conditional reductions. The root then proposed the factorization refinement and independently verified its pairing mechanism before the amendment. The author supplied and read back the complete saturation argument. The root read the whole amended proof and checked the integral subgroup factorization, central-charge normalization, specified characteristic-zero splittings, universal coefficient extraction, finite-lattice bound, and positive coaction. Both reviews **PASS**. No mode-closed VOA structure or cofinite reduction is inferred from the orbit lattice alone.
