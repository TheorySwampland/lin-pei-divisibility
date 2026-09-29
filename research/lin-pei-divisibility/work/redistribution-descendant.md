# Descendant obstruction to redistribution

Status: exact global obstructions rule out changing the bracket weight of a nonzero zero mode or multiplying an anomalous zero mode by a nonconstant polynomial in energy while retaining a finite zero-mode representative. The global zero-mode kernel is bracket-graded. These results do not obstruct finite-grade higher-Zhu interpolation and do not decide whether arbitrary new states and modular multiplier syzygies can redistribute the finite scalar contributions in the mixed matrix criterion.

This note concerns the actual VOA class in [the fixed problem](../input/problem.md), with central charge \(24n\). It follows the [mixed bracket moment](mixed-bracket-moment.md). No integral form, unitarity, or TMF construction is assumed.

## Quadratic trace space

Write

\[
E=L_0-n,\qquad D=q\frac{d}{dq},\qquad
\mathcal R=M_*^!(\mathrm{SL}_2(\mathbb Z))
=\mathbb C[E_4,E_6,\Delta^{-1}].
\]

Here \(\mathcal R\) is the graded ring of scalar modular forms holomorphic on the upper half-plane and meromorphic only at the cusp. Let \(a\in V_{[k]}\), with \(k\geq1\), and put

\[
Q=o(a),\quad T=\operatorname{Tr}_V Q^2q^E,\quad
A=Z(a[1]a),\quad w=2k.
\]

Zhu's two-zero-mode recursion gives

\[
T=F+\frac1{12}E_2A,
\qquad F\in M_w^!,\quad A\in M_{w-2}^!.
\tag{1}
\]

More generally, for any two finite states \(b,c\in V\), their bracket-homogeneous decompositions and the same recursion give

\[
\operatorname{Tr}_V o(b)o(c)q^E\in
\mathcal R+E_2\mathcal R.
\tag{2}
\]

The sum in (2) can involve different modular weights, but its polynomial degree in \(E_2\) is at most one. This is [Dong–Mason, equation (3.7)](https://arxiv.org/html/math/0201318), combined with modularity of bracket-homogeneous one-point functions. For the intended skew construction, take \(k\) odd; the [bracket parity identity](mixed-bracket-moment.md) then makes \(Q\) skew-adjoint. The obstructions below only require (1)–(2).

The scalar modular character here is trivial: holomorphicity makes the modular representation one-dimensional, and \(c=24n\) gives \(\rho(T)=1\). The group relations then give \(\rho(S)=1\), so every one-point function used has the trivial full-group character.

## Localization preserves uniqueness

Kaneko–Zagier, [*A generalized Jacobi theta function and quasimodular forms*, Proposition 1(b)](https://www2.math.kyushu-u.ac.jp/~mkaneko/papers/genjacobi.pdf), proves uniqueness of the expression of a holomorphic quasimodular form as a polynomial in the weight-two Eisenstein series with modular coefficients. Their \(G_2\) equals \(-E_2/24\). The ring is graded by modular weight.

The same uniqueness holds over \(\mathcal R\): multiply any proposed finite relation by a sufficiently high power of \(\Delta\) to clear the cusp poles of every modular coefficient, and apply their proposition. Consequently

\[
\mathcal R[E_2]
\]

is a polynomial ring in \(E_2\) over \(\mathcal R\), and its modular-weight decomposition is a direct sum. Localization also preserves this grading. In particular, different homogeneous weights cannot represent the same nonzero function, and a nonzero quadratic coefficient of \(E_2\) cannot be hidden inside the space (2).

## A homogeneous representative cannot change weight

**Proposition.** Suppose \(a\in V_{[k]}\) and \(b\in V_{[\ell]}\) have the same ordinary zero mode \(Q\). If \(\operatorname{Tr}_VQ^2q^E\neq0\), then \(k=\ell\).

**Proof.** Applying (1) to each representative makes the same nonzero function homogeneous quasimodular of weights \(2k\) and \(2\ell\). The direct grading just proved forces these weights to coincide. ∎

In particular, \(A\neq0\) implies \(T\neq0\) by polynomial uniqueness, so an anomalous zero mode cannot be moved to a different homogeneous bracket weight while retaining that operator on all of \(V\). This argument alone does not handle a vanishing squared trace; higher-Zhu density removes that exception below.

This concerns bracket weight. The ordinary-weight homogenization by \(L(-1)\)-descendants in [the higher-Zhu note](higher-zhu-realization.md) remains valid; its resulting state need not have a single bracket weight.

Bracket derivatives do not provide an exception. For every finite state \(u\),

\[
o(L[-1]u)=0,
\tag{3}
\]

because \(L[-1]=L(-1)+L(0)\) and \(o(L(-1)u)=-h\,o(u)\) for an ordinary homogeneous state of weight \(h\). If a bracket-homogeneous state \(d\) has identically zero zero mode, then for every bracket-homogeneous \(b\), (2) and uniqueness imply

\[
Z(d[1]b)=0.
\tag{4}
\]

Thus adding a zero-mode-zero representative of the same bracket weight changes neither the quadratic trace nor its anomaly. In particular, rows built from bracket derivatives contribute no scalar trace profile to the matrix criterion.

## The global kernel is bracket-graded

**Proposition.** The kernel

\[
\mathcal K=\{d\in V:o(d)|_{V_s}=0\text{ for every }s\geq0\}
\]

is bracket-graded:

\[
\mathcal K=\bigoplus_{r\geq0}(\mathcal K\cap V_{[r]}).
\tag{4a}
\]

Consequently, two bracket-homogeneous states of different weights cannot represent the same nonzero global zero mode, even if its squared trace vanishes.

**Proof.** Take \(d=\sum_r d_r\in\mathcal K\), a finite sum with \(d_r\in V_{[r]}\). For every bracket-homogeneous \(a\in V_{[k]}\),

\[
0=\operatorname{Tr}_V o(d)o(a)q^E
=\sum_r\operatorname{Tr}_V o(d_r)o(a)q^E.
\]

The summands are homogeneous quasimodular functions of the distinct weights \(r+k\). The direct grading separates them, so each vanishes. Taking Fourier coefficients and then extending linearly over all finite \(a\in V\) gives

\[
\operatorname{Tr}_{V_s}\bigl(o(d_r)o(a)\bigr)=0
\qquad\text{for every }a\in V\text{ and every }s.
\tag{4b}
\]

For a nonzero grade \(V_s\), higher-Zhu density makes the zero-mode action \(V\to\operatorname{End}_{\mathbb C}(V_s)\) surjective. This follows from [Dong–Li–Mason, Theorem 3.2, Proposition 3.4, and Theorem 4.10(a)](https://arxiv.org/html/q-alg/9612010v2#S3), as detailed in [the finite-grade realization note](higher-zhu-realization.md). Therefore (4b) pairs \(o(d_r)|_{V_s}\) to zero with every endomorphism of \(V_s\). The matrix trace pairing is nondegenerate, forcing \(o(d_r)|_{V_s}=0\). Zero grades require no argument. This proves (4a).

If \(o(a)=o(b)\) for homogeneous bracket weights \(k\neq\ell\), apply (4a) to \(a-b\). Both zero modes must vanish. ∎

Thus the global zero-mode image inherits a direct bracket-weight decomposition. This conclusion uses tests on every grade; the kernel of restriction to finitely many grades need not satisfy the same conclusion. Already \(o(\omega)|_{V_0}=0\), but the bracket components \(\omega=\widetilde\omega+n\mathbf1\) have nonzero, opposite scalar actions \(-n\) and \(n\) on \(V_0\). The global result also leaves the ordinary derivative homogenization discussed above intact.

## A polynomial grade factor has excessive depth

Use the Serre derivative

\[
\partial_r H=DH-\frac r{12}E_2H,
\qquad H\in M_r^!.
\]

The differentiation statements preceding Proposition 1 in Kaneko–Zagier give, after normalization,

\[
DE_2=\frac{E_2^2-E_4}{12},\qquad
DH=\partial_rH+\frac r{12}E_2H.
\]

Differentiating (1) therefore yields the exact identity

\[
DT=
\left(\partial_wF-\frac{E_4A}{144}\right)
+E_2\left(\frac w{12}F+\frac1{12}\partial_{w-2}A\right)
+\frac{w-1}{144}E_2^2A.
\tag{5}
\]

For \(d\geq0\), induction gives

\[
D^dT=
\frac{(w-1)_d}{12^{d+1}}A E_2^{d+1}
+\text{terms of \(E_2\)-degree at most \(d\)},
\tag{6}
\]

where \((w-1)_d=(w-1)w\cdots(w+d-2)\), with \((w-1)_0=1\). To check the induction, the leading coefficient in (6) is a constant multiple of the fixed weight-\(w-2\) modular form \(A\). Differentiating it and \(E_2^{d+1}\) adds the factor \((w+d-1)/12\).

**Proposition.** Assume \(A\neq0\). For every nonconstant polynomial \(P\in\mathbb C[x]\), there is no finite state \(b\in V\) satisfying the global operator identity

\[
o(b)=P(E)Q.
\tag{7}
\]

**Proof.** All ordinary zero modes preserve grade and commute with \(E\). If (7) held, then

\[
\operatorname{Tr}_V o(b)Qq^E=P(D)T.
\]

By (2), the left-hand side has \(E_2\)-degree at most one. If \(d=\deg P\geq1\), (6) gives the nonzero coefficient

\[
\operatorname{lc}(P)\,
\frac{(w-1)_d}{12^{d+1}}A
\tag{8}
\]

of \(E_2^{d+1}\) on the right-hand side. It is nonzero because \(w=2k\geq2\). Lower derivatives have smaller \(E_2\)-degree and cannot cancel it. This contradicts uniqueness in \(\mathcal R[E_2]\). ∎

The conclusion rules out a particularly direct redistribution proposal: a universal descendant operation cannot realize the grade factor \((s-n)Q|_{V_s}\), or a nonconstant polynomial in that factor, on every grade of an anomalous zero mode. The obstruction already applies to a nonzero-norm weight-one current in an actual lattice VOA, where \(A\) is a nonzero scalar multiple of the character. It is not confined to hypothetical current-free examples.

## A Serre derivative is a trace identity

There is a genuine one-point descendant identity. For a bracket-homogeneous state \(u\) of weight \(r\), [Dong–Mason, *Monstrous Moonshine of higher weight*, equation (2.1)](https://arxiv.org/pdf/math/9803116v1), records

\[
Z(L[-2]u)=\partial_rZ(u)
+\sum_{m\geq2}\mathcal E_{2m}\,Z(L[2m-2]u),
\tag{9}
\]

where \(\mathcal E_{2m}\) are their normalized genuine Eisenstein series. Thus Serre derivatives of one-point traces can be expressed using descendant one-point traces and modular multipliers.

Equation (9) is not an identity \(o(L[-2]u)=E\,o(u)\). It does not assert that the derivative of a contraction trace is another quadratic contraction with a prescribed pair of zero modes. Formula (5) exhibits the extra obstruction for differentiating a two-zero-mode trace: a new quadratic \(E_2\) term appears. Removing that term requires additional correction terms and proof that the resulting expression belongs to the permitted modular-multiplier matrix construction. The one-point Ward identity alone supplies neither that representation nor adjustable finite scalar profiles.

## Scope for finite redistribution

Every operator identity excluded above is required on all grades. Higher-Zhu surjectivity can still produce a finite state whose zero mode agrees with \(P(E)Q\) on any specified finite range; the resulting operator must depart from that polynomial action somewhere outside the range. Therefore these propositions do not contradict the existing finite-grade interpolation result.

Nor do they prove that general anomaly-zero matrix corrections fail to redistribute finite per-grade scalar contributions. Such a correction may use genuinely new zero modes, independent contractions, and modular multipliers without satisfying either forbidden global operator identity. What has been excluded is a proposed universal bypass through weight-changing representatives or polynomial energy multiplication. Establishing arbitrary finite redistribution still requires a compatibility theorem for the new global contraction identities and the specified finite traces.

## Review

One independent focused review checked the quadratic trace-depth bound, the localization and grading argument, the homogeneous-weight obstruction with nonzero squared trace, the polynomial obstruction, the rising-factor coefficient, and the finite-versus-global scope. It also verified the Kaneko–Zagier proposition and both Dong–Mason normalizations against the primary sources. No substantive error was found. Its clarifications about the trivial scalar modular character and the distinction from ordinary-weight homogenization have been incorporated. The same reviewer subsequently checked and accepted the strengthened bracket-graded kernel proposition, its higher-Zhu density input, and the finite-kernel vacuum counterexample.
