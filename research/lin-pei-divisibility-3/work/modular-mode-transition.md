# Integral mode transition identities and the vacuum pairing

Allowing arbitrary creation and annihilation words does not remove the original invariant-form denominator from a vacuum-factorized identity. For the coordinate-stable integral seed used in this unit, the image of all such words at grade \(n\) is exactly the matrix module determined by the original Gram matrix. Its identity denominator is the inverse-Gram conductor. This gives an actual obstruction to integral strong mode-transition identities, while leaving selected scalar traces as a strictly weaker possible route.

The result does not prove integrality of \(n^2(\dim V_n)^3/144\). It explains precisely why the positive-characteristic smoothing theorem cannot supply that integrality merely by reducing a characteristic-zero rational VOA.

## Source scope

[Griffin, *Conformal blocks for modular vertex algebras*, arXiv:2609.38376v1](https://arxiv.org/html/2609.38376v1), September 29, 2026, constructs coinvariants over an algebraically closed field with a supplied \(\operatorname{Aut}\mathcal O\)-action. Sections 2.3 and 9.2 express smoothing through strong identities in the mode transition algebra. Section 6.4 supplies logarithmic divided differential data on the **vertex algebra sheaf**. The introduction separately leaves the positive-characteristic flatness of **coinvariants** for further work, requiring a twisted logarithmic differential structure there. The paper does not construct a mixed-characteristic integral model of an arbitrary complex VOA.

[Damiolini–Gibney–Krashen, arXiv:2307.03767v2](https://arxiv.org/html/2307.03767v2), Example 3.3.2, Definition/Lemma 3.3.1 and Theorem 5.0.3, provide the characteristic-zero strong-identity and smoothing framework. The relevant identities intertwine every mode with the successive grade identities. These statements retain the coefficient ring of the mode transition algebra; they do not erase denominators when that ring is changed.

The argument below concerns actual actions of mode words and does not assume that the full integral universal mode algebra is finite or semisimple.

## Integral seed and actual adjoint

Let \(R\) be a DVR of characteristic zero, with fraction field \(K\), uniformizer \(\pi\), and residue field \(k\). Let
\[
S=\bigoplus_{r\ge0}S_r\subset V_K
\]
be a graded seed with finite free pieces, \(S_0=R\mathbf1\), closure under all modes, and integral normalized invariant bilinear form \(B\). Assume \(L_1^{[j]}=L_1^j/j!\) preserves \(S\). This is part of the original coordinate-stability premise in [critical-order.md](critical-order.md).

For homogeneous \(u\in S_h\), invariant adjunction gives
\[
(u_m)^\dagger
=(-1)^h\sum_{j\ge0}
(L_1^{[j]}u)_{\,2h-m-j-2}.
\tag{1}
\]
Every summand preserves the original seed with its indicated degree. The sum is finite. Consequently, the adjoint of every finite integral mode word is another finite integral linear combination of mode words.

Fix \(P=S_n\), of positive rank \(D\). A creation word of total degree \(n\) gives a map
\[
C:R\mathbf1\longrightarrow P,\qquad C(\mathbf1)\in P.
\]
Conversely, each \(u\in P\) is created by the literal mode \(u_{-1}\mathbf1=u\).

If \(A\) is an annihilation word of total degree \(-n\), then for \(v\in P\),
\[
A(v)=B(\mathbf1,A(v))\mathbf1
=B(A^\dagger\mathbf1,v)\mathbf1,
\qquad A^\dagger\mathbf1\in P.
\tag{2}
\]
Conversely, the functional \(B(u,-)\), for any \(u\in P\), is the actual finite annihilation map
\[
A_u
:=\left.(u_{-1})^\dagger\right|_{P}
=\left.(-1)^n\sum_{j\ge0}
(L_1^{[j]}u)_{\,2n-j-1}\right|_{P}.
\tag{3}
\]
Thus the creator module is \(P\), and the annihilator module is exactly
\[
\beta(P)\subset P^*,\qquad
\beta(u)=B(u,-),\qquad P^*=\operatorname{Hom}_R(P,R).
\tag{4}
\]
Intermediate grades and additional mode factors do not enlarge (4). Equation (2) collapses the whole return word to the single state \(A^\dagger\mathbf1\) in the original grade-\(n\) lattice.

The same statement applies to energy-completed mode expressions when their action on the fixed finite grade is defined through the usual discrete module action. A finite basis of \(P\) allows that action to be represented by finitely many mode words. No additional \(p\)-adic completion or enlarged coefficient lattice is being introduced.

## Exact identity denominator

Let \(\mathcal J_n(S)\) be the \(R\)-span in \(\operatorname{End}_R(P)\) of actual mode paths that factor through the vacuum:
\[
\mathcal J_n(S)
=\operatorname{span}_R\{C_uA_v:u,v\in P\}.
\]
Equations (2)–(4) give
\[
\boxed{\mathcal J_n(S)=P\otimes_R\beta(P)
\subset P\otimes_RP^*=\operatorname{End}_R(P).}
\tag{5}
\]
This is an algebra, possibly without identity, because
\[
(C_uA_v)(C_xA_y)=B(v,x)C_uA_y.
\tag{6}
\]

Choose a basis of \(P\), with Gram matrix \(G\). Then (5) becomes
\[
\mathcal J_n(S)=\operatorname{Mat}_D(R)\,G.
\tag{7}
\]
The precise finite quotient is
\[
\boxed{
\operatorname{End}_R(P)/\mathcal J_n(S)
\simeq P\otimes_R\bigl(P^*/\beta(P)\bigr).
}
\tag{8}
\]
In particular, if
\[
\delta_n=\min\{s\ge0:\pi^sG^{-1}\in\operatorname{Mat}_D(R)\},
\]
then
\[
\boxed{
\min\{s\ge0:\pi^sI_P\in\mathcal J_n(S)\}=\delta_n.
}
\tag{9}
\]
Indeed \(\pi^sI=XG\) is equivalent to \(X=\pi^sG^{-1}\). The upper bound in (9) is realized by actual paths from (3), with coefficients \(\pi^{\delta_n}G^{-1}\).

As a consequence, \(\mathcal J_n(S)\) has an identity exactly when \(B|_P\) is perfect. Any algebra identity in \(\mathcal J_n(S)\) must act as \(I_P\), since after extending scalars it becomes the identity of \(\operatorname{End}_K(P_K)\). Hence this conclusion does not depend on choosing a preferred presentation of the putative identity.

## Consequence for a strong transition identity

The degree-\(n\) mode transition algebra is built from the vacuum factorizations
\[
\mathfrak A_{n,-n}
=\mathsf A_{n,0}\otimes_{\mathsf A_0}\mathsf A_{0,n}.
\tag{10}
\]
Whenever this construction is made over the original \(R\)-mode algebra, its image on \(S_n\) is contained in \(\mathcal J_n(S)\): the right factor first maps to \(S_0=R\mathbf1\), and the left factor creates a grade-\(n\) state. Extra zeroth-Zhu-algebra elements act on the physical vacuum by scalars in \(R\), so they do not enlarge the image.

A strong identity \(\mathfrak I_n\) with vacuum normalization \(\mathfrak I_0=1\) must act on every creator as
\[
\mathfrak I_n C_u=C_u\mathfrak I_0=C_u.
\]
Since \(C_u\mathbf1=u\) for every \(u\in S_n\), its image is \(I_P\). Therefore
\[
\boxed{
\text{an integral strong identity at grade \(n\)}
\ \Longrightarrow\
\delta_n=0.
}
\tag{11}
\]
The converse is asserted only for the **physical image** \(\mathcal J_n(S)\), not for the universal mode transition algebra or for all the strong compatibility equations.

Equation (11) applies to the actual obstruction in [critical-order.md](critical-order.md). There, for \(m=p^a\), the eligible VOA \(V^{(m)}\) has critical grade \(n=m+1\), satisfies \(24\mid\dim V^{(m)}_n\), and every seed with the stated coordinate stability has
\[
\delta_n\ge v_\pi(p)\max\{0,a-v_p(60)\}.
\]
For positive right-hand side, no such seed can carry an integral strong mode-transition identity whose physical vacuum image is the identity at that grade. The least scalar clearing for that image is unbounded. This is a deduction from the existing symbolic obstruction, not another family check.

## Failure of rational reduction

There is also an intrinsic special-fiber obstruction. Let \(\overline S=S/\pi S\), equipped with the reduced form \(\overline B\). If \(\delta_n>0\), the grade-\(n\) Gram matrix is singular modulo \(\pi\), so
\[
\operatorname{rad}(\overline B)\cap\overline S_n\ne0.
\]
Adjunction (1) makes the radical stable under every mode: for \(r\) in the radical and arbitrary \(a,b\),
\[
\overline B(a_mr,b)
=\overline B(r,a_m^\dagger b)=0.
\]
It is a proper graded vertex ideal, since
\(\overline B(\mathbf1,\mathbf1)=1\). Thus \(\overline S\) is not simple.

In fact this reduction cannot be quasi-rational in Griffin’s sense. Here is a grading argument that does not assume module endomorphisms preserve degree. If \(e\) is an idempotent endomorphism of the regular \(\overline S\)-module, put \(w=e\mathbf1\). Since \(e\) commutes with every mode,
\[
e(v)=v_{-1}w,\qquad w_{-1}w=w.
\]
Write the degree-zero component of \(w\) as \(a\mathbf1\); then \(a^2=a\), hence \(a=0\) or \(1\). If \(a=0\) and \(w\ne0\), its lowest nonzero degree is some \(r>0\). The lowest possible degree of \(w_{-1}w\) is \(2r\), contradicting \(w_{-1}w=w\). Hence \(e=0\). If \(a=1\), apply the same argument to \(1-e\) to obtain \(e=1\).

The regular module is therefore indecomposable. If all admissible modules were semisimple, the regular module would be simple, contrary to its nonzero proper radical. Thus
\[
\boxed{
\delta_n>0
\ \Longrightarrow\
\overline S\text{ is neither simple nor quasi-rational}.
}
\tag{12}
\]
This persists after extending the residue field to an algebraic closure. Consequently, characteristic-zero strong rationality cannot be transferred to these special fibers, and a rationality-based use of the modular smoothing theorem is unavailable for these seeds.

## What remains possible for a selected trace

The trace of a vacuum path is nevertheless integral:
\[
\operatorname{Tr}_P(C_uA_v)=B(v,u)\in R.
\]
More precisely,
\[
\boxed{\operatorname{Tr}_P\mathcal J_n(S)=B(P,P)\subset R.}
\tag{13}
\]
The trace ideal in (13) is controlled by the *smallest* Gram elementary-divisor valuation, whereas (9) is controlled by the largest. It may equal \(R\) even when \(\delta_n\) is large. Thus the failure of a physical strong identity does not rule out an integral selected scalar.

Replacing the right physical module \(\beta(P)\) by the full \(P^*\) makes \(P\otimes_RP^*=\operatorname{End}_R(P)\) unital, but changes the coefficient module. Its new functionals need not be vacuum annihilations by original integral states. The complementary [mode Morita trace analysis](mode-morita-trace.md) keeps that distinction when studying the turn from an operator to its trace state.

The unresolved task is an actual mode identity whose **complete contracted trace** is
\[
\frac{n^2(\dim V_n)^3}{144}
\]
and is integral without first requiring a strong physical identity. The strong-unity and positive-characteristic smoothing results do not currently provide that selected identity.
