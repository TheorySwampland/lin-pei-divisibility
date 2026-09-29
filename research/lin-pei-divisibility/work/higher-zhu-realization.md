# Finite-grade skew zero modes

The full [entry](../ENTRY.md), [fixed problem](../input/problem.md), [intrinsic second-moment criterion](intrinsic-second-moment.md), and Markdown skill were read. This note separates a finite-dimensional realization theorem from the primary and modular conditions needed by that criterion. It does not prove Lin–Pei divisibility.

The subsequent [mixed bracket theorem](mixed-bracket-moment.md) identifies transpose parity with square-bracket parity and extends the clean recursion to that larger homogeneous class. It preserves the limitations below: the arithmetic belongs to combined operators, and the required multiplier matrix is additional data.

## Result

Let \(V\) satisfy the problem's hypotheses, with \(c=24n\), and fix \(N\ge0\). Write \(B\) for its normalized invariant symmetric bilinear form, and

\[
Q_k=\ker L(1)\cap V_k.
\]

For any tuple of \(B\)-skew endomorphisms \(X_s\in\mathfrak{so}(V_s,B)\), \(0\le s\le N\), there are finitely many odd positive weights \(k\) and states \(q_k\in Q_k\) such that

\[
\boxed{\left.\sum_{k\ {\rm odd}}o(q_k)\right|_{V_s}=X_s
\qquad(0\le s\le N).}
\tag{1}
\]

Each summand is skew on every grade. The tuple can be chosen to have integral characteristic polynomials on all grades through \(N\); thus finite-grade arithmetic skew operators exist if a finite sum of quasiprimary fields of unrestricted weights is allowed.

Replacing “quasiprimary” by “Virasoro-primary” makes this arbitrary-matrix assertion false. Every odd-primary zero mode kills the conformal vector \(\omega\), while an arbitrary skew operator on \(V_2\) need not do so.

The sum in (1) can be homogenized to any sufficiently large weight \(K\equiv1\pmod6\), with its zero mode unchanged on every grade, by taking \(L(-1)\)-descendants. This construction loses quasiprimary and primary status. No fixed-weight quasiprimary surjectivity theorem, primary realization theorem on the complementary subspace, or integral modular normalization is supplied here.

## Exact higher Zhu input

The simultaneous zero-mode action gives

\[
\rho_N:A_N(V)\xrightarrow{\ \sim\ }
\bigoplus_{\substack{0\le s\le N\\V_s\ne0}}
\operatorname{End}_{\mathbb C}(V_s),\qquad
[v]\longmapsto\bigl(o(v)|_{V_s}\bigr)_s.
\tag{2}
\]

Here \(o(v)\) is extended linearly over the ordinary homogeneous components of \(v\). The primary-source inputs are:

* [Dong–Li–Mason, *Vertex operator algebras and associative algebras*, Theorem 3.2 and Proposition 3.4](https://arxiv.org/html/q-alg/9612010v2#S3): zero modes give the action, and the nonzero grades of an irreducible module are pairwise inequivalent simple \(A_N(V)\)-modules. Theorem 4.10(a) gives finite-dimensional semisimplicity for rational \(V\).
* [Dong–Jiang, *Bimodules associated to vertex operator algebras*, introduction and proof of Theorem 4.16](https://arxiv.org/html/math/0601626v2#S4): the rational decomposition is explicitly \(\bigoplus_i\bigoplus_{s=0}^N\operatorname{End}_{\mathbb C}(W^i(s))\). Holomorphicity leaves only \(W^i=V\).
* [Barron–Vander Werf–Yang, *Higher level Zhu algebras and modules for vertex operator algebras*, Remark 3.6, Theorem 3.7 and Remark 3.8](https://arxiv.org/html/1710.04767#S3): the categorical correspondence must exclude modules whose relevant graded component vanishes. In (2), a zero grade contributes no matrix block; for example, \(V_1=0\) gives \(A_1(V)=\mathbb C\).

The surjectivity used below already follows from the simple, inequivalent graded modules and finite-dimensional density. It does not require overlooking the vanishing-grade correction. It produces a single finite, possibly inhomogeneous representative \(v\in V\), rather than an infinite formal sum of states. It does not produce a common representative for infinitely many independently prescribed grades.

## Transpose and odd quasiprimary representative

[Dong–Li–Mason, Theorem 2.3(ii)](https://arxiv.org/html/q-alg/9612010v2#S2) supplies the anti-involution

\[
\phi(v)=e^{L(1)}(-1)^{L(0)}v
\tag{3}
\]

on \(A_N(V)\). It is involutive because \((-1)^{L(0)}L(1)(-1)^{L(0)}=-L(1)\). The invariant-form identity in [Carpi–Kawahigashi–Longo–Weiner, Section 4.3, equations (76), (79), (80), and Proposition 4.6](https://arxiv.org/html/1503.01260v4#S4.SS3) gives, by coefficient extraction,

\[
o(v)^*=o(\phi(v)).
\tag{4}
\]

This is bilinear transpose, with no complex conjugation and no unitarity hypothesis. Since \(L(0)^*=L(0)\), different grades are orthogonal and \(B|_{V_s}\) is nondegenerate. Thus (3) acts as transpose in every block of (2).

Choose \(v\) representing the desired skew tuple. Then \((v-\phi(v))/2\) already represents it and has a globally skew zero mode. To obtain the stronger form (1), use the following elementary \(\mathfrak{sl}_2\) decomposition:

\[
V=\mathbb C\mathbf1\ \oplus\
\bigoplus_{k>0}\bigoplus_{j\ge0}L(-1)^jQ_k.
\tag{5}
\]

This is an algebraic direct sum. Self-contragredience implies \(L(1)V_1=0\), since its pairing with the vacuum equals the pairing of \(V_1\) with \(L(-1)\mathbf1=0\). For \(q\in Q_k\), \(k>0\),

\[
L(1)L(-1)^j q=j(2k+j-1)L(-1)^{j-1}q.
\tag{6}
\]

Induction on the grade proves (5): on each previously decomposed positive-weight string, \(L(1)L(-1)\) has nonzero eigenvalue \((j+1)(2k+j)\). Hence \(V_m=Q_m\oplus L(-1)V_{m-1}\) for \(m\ge2\), with \(V_1=Q_1\). This proof uses the positive integral grading and the strong CFT-type condition, rather than a positive definite form.

The derivative identity gives

\[
o(L(-1)^j q)=(-1)^j(k)_j\,o(q),\qquad
(k)_j=k(k+1)\cdots(k+j-1).
\tag{7}
\]

Thus the zero mode of any finite vector is a finite linear combination of zero modes of the vacuum and homogeneous quasiprimary states. For \(q\in Q_k\), (4) becomes

\[
o(q)^*=(-1)^k o(q).
\tag{8}
\]

Antisymmetrizing this finite decomposition removes the vacuum and all even-weight terms. Absorb the remaining scalar coefficients into the odd \(q_k\). This proves (1), including simultaneous realization on all grades through \(N\).

## What arithmetic this supplies

Choose an orthonormal basis for the complex symmetric form on each \(V_s\), independently for \(s\le N\). Any integer skew-symmetric matrix in these bases has integral characteristic polynomial. Applying (1) realizes such a tuple. For example, direct sums of

\[
\begin{pmatrix}0&1\\-1&0\end{pmatrix}
\quad\text{and a possible zero block}
\]

give nonzero examples wherever \(\dim V_s\ge2\), and their squared traces are even integers. No integral invariant form, rational form of the whole VOA, or canonical choice of basis is asserted.

There are three precise limits:

* The **sum** \(A=\sum o(q_k)\) has the prescribed arithmetic on the selected grades. The individual \(o(q_k)\) need not have integral characteristic polynomials. Expanding \(A^2\) also introduces mixed products \(o(q_k)o(q_l)\).
* The construction depends on \(N\) and the chosen tuple. It gives neither arithmetic above \(N\) nor a natural family of operators compatible with all VOA automorphisms.
* Integer skew matrices exist in both even and odd dimensions, with a zero block in odd dimension. Their existence alone imposes no parity condition on \(\dim V_s\).

Thus finite-grade arithmetic can be arranged in this enlarged field class. This does not establish the simultaneous primary, modular, and arithmetic hypotheses of the intrinsic second-moment criterion.

In fact, on any selected grade of dimension at least two, any prescribed even integer can be its squared trace. Use a two-dimensional block \(\left(\begin{smallmatrix}0&t\\-t&0\end{smallmatrix}\right)\) with \(t^2=-m\), \(m\in\mathbb Z\), and zero on the complement. Its characteristic polynomial is \(x^{d-2}(x^2-m)\) and its squared trace is \(2m\). Simultaneous realization then handles the finite set of grades independently. This freedom reinforces that the missing constraint is the modular normalization, not an inability to interpolate even traces in this enlarged class.

## A primary obstruction already at grade two

Let \(a\) be an ordinary Virasoro-primary vector of odd weight \(k>0\). The standard primary commutator is

\[
[L(m),a_j]=((m+1)(k-1)-j)a_{m+j}.
\tag{9}
\]

Since \(o(a)\mathbf1=0\) and \(\omega=L(-2)\mathbf1\), it follows that

\[
o(a)\omega
=[a_{k-1},L(-2)]\mathbf1
=2(k-1)a_{k-3}\mathbf1=0.
\tag{10}
\]

For \(k=1\), the prefactor is zero. For odd \(k\ge3\), the mode index is nonnegative and the vacuum axiom gives zero. Hence every finite sum of odd-primary zero modes kills \(\omega\).

In contrast, \(B(\omega,\omega)=c/2=12n\ne0\). If \(\dim V_2>1\), choose \(0\ne b\in V_2\cap\omega^\perp\). The operator

\[
X(x)=B(\omega,x)b-B(b,x)\omega
\tag{11}
\]

is skew and satisfies \(X(\omega)=12n\,b\ne0\). It cannot be a sum of odd-primary zero modes. Actual examples with \(\dim V_2>1\) include the lattice VOA \(V_{E_8^3}\) and Moonshine.

This obstruction holds even when arbitrarily many primary weights are permitted. It does not contradict the nonzero weight-seven primary action on \(\omega^\perp\) used in [the Moonshine contraction-span calculation](contraction-span.md). That calculation needs nonzero action and a separate kernel vector, not arbitrary-matrix primary realization.

## Homogeneous weight is easier than primary weight

For the finite sum in (1), choose \(K\equiv1\pmod6\) greater than every occurring \(k\). Define

\[
b_K=\sum_{k\ {\rm odd}}
\frac{L(-1)^{K-k}q_k}{(k)_{K-k}}\in V_K.
\tag{12}
\]

The differences \(K-k\) are even, so (7) gives the exact global identity

\[
o(b_K)=\sum_{k\ {\rm odd}}o(q_k).
\tag{13}
\]

Consequently any finite skew tuple has a homogeneous representative of arbitrarily large weight \(1\pmod6\), retaining its chosen finite-grade characteristic polynomials. But if the sum is nonzero and \(K>\max k\), (5) and (6) show \(L(1)b_K\ne0\): its different positive-weight strings cannot cancel. The displayed representative is therefore not quasiprimary.

Projecting it to \(Q_K\) is not a repair. In the direct sum (5), (12) lies entirely in \(L(-1)V_{K-1}\), so that projection is zero, although its zero mode need not be zero. Ordinary derivatives have nonzero zero modes, as (7) makes explicit.

This distinguishes two statements: prescribed homogeneous weight is attainable; prescribed quasiprimary or primary weight is not supplied by this construction. No assertion of impossibility for fixed-weight quasiprimary realization is made.

The homogeneous weight can moreover be chosen uniformly for all tuples at a fixed cutoff \(N\). Choose preimages of a finite basis of \(\bigoplus_{s\le N}\mathfrak{so}(V_s,B)\), and bound all quasiprimary weights occurring in these finitely many decompositions. Every larger \(K\equiv1\pmod6\) then works simultaneously for the whole tuple space by (12). This is an existence bound, with no effective universal value and no guarantee that \(K=7\) works.

## Why the modular contraction remains separate

The clean recursion in the intrinsic criterion uses ordinary Virasoro-primary states \(a_i\) of weights \(k_i\):

\[
T_{a_i}-\frac1{12}E_2Z(a_i[1]a_i)\in M_{2k_i}^!,
\qquad
\sum_i C_iZ(a_i[1]a_i)=2nZ_V.
\tag{14}
\]

The first assertion uses square-bracket homogeneity and scalar modular weights. An arbitrary ordinary quasiprimary vector need not have the same square-bracket weight, and the derivative representative (12) does not satisfy even the quasiprimary hypothesis. Applying the primary formula to (12) solely because \(K\equiv1\pmod6\) would therefore be invalid. A finite mixed-weight sum also has mixed contractions and modular weights.

The quotient \(A_N(V)\) remembers the selected zero-mode matrices and their products there. It does not determine the full contraction trace \(Z(a[1]a)\), its modular weight, or the existence of multipliers holomorphic on the upper half-plane with integral Fourier coefficients. Representatives with the same class can have different higher-grade and contraction data. Choosing a preimage to match finitely many matrices leaves those global requirements uncontrolled.

Even a separate complex primary-span theorem would not preserve the prescribed arithmetic automatically: complex rescaling changes zero modes linearly and contraction traces quadratically. The exact contraction identity and integral Fourier multipliers must be solved together with the finite-grade arithmetic. The [contraction-span note](contraction-span.md) gives independent obstructions and an actual complex normalization; none is inferred here from higher Zhu surjectivity.

## Review

The source audit independently checked the exact rational block decomposition, the vanishing-grade correction, the zero-mode action, and the bilinear transpose normalization in the primary sources. A separate mathematical reviewer checked the quasiprimary decomposition, simultaneous skew interpolation, primary obstruction, and derivative homogenization. That review passed and also supplied the uniform finite-basis weight bound. It emphasized that the arithmetic belongs to the combined operator, not automatically to each quasiprimary summand. No pre-existing research file was changed by this investigation.
