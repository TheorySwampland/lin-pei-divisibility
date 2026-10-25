# Native spectral module

Research date: 2026-10-25. The [entry](../ENTRY.md) and latest checkpoint were read. The actual finite left-binomial-module theorem produces a bounded-dimensional representation witnessing every point of the native coordinate spectrum. No centrality of the coordinate algebra is needed. In particular, an infinite spectrum forces infinitely many inequivalent special-fiber modules with uniformly bounded lowest spaces; it cannot hide solely in representations whose lowest dimensions tend to infinity.

The construction also embeds the actual special native algebra into a product of bounded matrix algebras and bounds its Jacobson radical. The companion [minimal coordinate countermodel](minimal-coordinate-countermodel.md) realizes the infinite branch for an allowed minimal hull of an actual holomorphic target. Thus generic holomorphicity cannot supply a universal finite-module-count conclusion for these models.

## Setup

Keep the selected coordinate hull \(H\), completed coefficient DVR \(R\), and residue field \(k\) of characteristic \(p\), as in the native spectrum theorem. At three let \(Z\) be the actual associative native level-zero algebra, and put \(A=Z/\pi Z\). At two, every statement about \(A\) below is conditional on an associative native algebra with the accepted state presentation and binomial-module spanning property. The purely algebraic argument works in either characteristic once that input is supplied.

The [binomial theorem](coordinate-binomial-zhu.md) and [native spectrum theorem](coordinate-native-spectrum.md) give an actual subalgebra

\[
C=\operatorname{im}(B_R/\pi B_R\longrightarrow A)
  =\operatorname{LC}(S_V,k)\subseteq A,
\qquad
A=\sum_{i=1}^{d}C u_i,
\qquad d=\prod_iL_i.
\tag{1}
\]

Here \(S_V\subseteq\mathbb Z_p\) is closed, contains zero, and \(B_R=\bigoplus_{m\ge0}R\binom Xm\). The generators \(u_i\) are the bounded nonconformal monomial classes. The inclusion in (1) is the actual image after reduction, so it has no unproved saturation premise. Neither centrality nor finite presentation over \(C\) is assumed.

For \(\lambda\in S_V\), write \(k_\lambda\) for the one-dimensional \(C\)-module obtained by evaluation at \(\lambda\).

## A bounded witness for each point

The locally constant function algebra is von Neumann regular: for \(f\in C\), the function that is \(f^{-1}\) on its support and zero elsewhere satisfies \(f=f^2g\). In particular \(C\) is absolutely flat. More concretely, localization at the maximal ideal of functions vanishing at \(\lambda\) is \(k_\lambda=k\), and localization is exact.

Define

\[
P_\lambda=k_\lambda\otimes_C A.
\tag{2}
\]

Right multiplication in \(A\) commutes with its left \(C\)-action, so (2) is a well-defined right \(A\)-module. This is a module fiber, not a quotient algebra; no two-sidedness of the left specialization ideal is asserted. Exactness applied to \(C\hookrightarrow A\) shows that

\[
k_\lambda\hookrightarrow P_\lambda,
\qquad 1\longmapsto v_\lambda=1\otimes1.
\tag{3}
\]

Thus \(v_\lambda\ne0\), and (1) gives

\[
1\le\dim_kP_\lambda\le d,
\qquad
v_\lambda c=c(\lambda)v_\lambda,
\qquad
v_\lambda A=P_\lambda.
\tag{4}
\]

Choose a simple right quotient \(E_\lambda\) of this finite-dimensional module. Its cyclic generator remains nonzero in every nonzero quotient, so \(E_\lambda\) contains a nonzero vector with \(C\)-character \(\lambda\). Dualizing over \(k\) gives a simple left module

\[
M_\lambda=\operatorname{Hom}_k(E_\lambda,k),
\qquad (a\varphi)(v)=\varphi(va),
\qquad 1\le\dim_kM_\lambda\le d.
\tag{5}
\]

The character \(\lambda\) also occurs on \(M_\lambda\). To see this without an algebraic-closure assumption, the image of \(C\) on any finite-dimensional vector space is a finite product of copies of \(k\): choose finitely many locally constant functions spanning that image, refine their finite partitions, and use the resulting orthogonal idempotents. Hence the representation is a direct sum of evaluation characters, and vector-space duality preserves their multiplicities.

Consequently every actual spectral point occurs in a simple left native module of dimension at most \(d\). Its binomial actions retain all digits:

\[
\left.[q_m]\right|_{(M_\lambda)_\lambda}
=\binom\lambda m\bmod\pi,
\qquad m\ge0,
\tag{6}
\]

on the nonzero \(C\)-weight space of character \(\lambda\). The whole simple module may have other coordinate characters, since \(C\) has not been proved central.

## Finite representation criterion

Let \(\mathcal I_{\le d}(A)\) be the set of isomorphism classes of simple left \(A\)-modules with \(k\)-dimension at most \(d\). Each such module has at most \(d\) distinct \(C\)-characters. Equation (5) shows that these finite character sets cover \(S_V\). Therefore

\[
\boxed{
|S_V|<\infty
\quad\Longleftrightarrow\quad
|\mathcal I_{\le d}(A)|<\infty.}
\tag{7}
\]

For the reverse implication, the finite cover just described gives

\[
|S_V|\le d\,|\mathcal I_{\le d}(A)|.
\tag{8}
\]

For the forward implication, (1) makes \(A\) finite-dimensional, and a finite-dimensional algebra has only finitely many simple modules up to isomorphism. This proof does not assert that every simple module of an infinite-dimensional \(A\) is finite-dimensional.

At three, the native presentation commutes with reduction and its induction functor realizes each \(M_\lambda\) as the degree-zero space of a graded-simple admissible \(H/\pi H\)-module. Explicitly, induce \(M_\lambda\) from the native degree-zero quotient of the mode algebra and divide by the maximal graded submodule having zero degree-zero part. The result is generated by its unchanged lowest space, and every nonzero graded submodule meets that space; simplicity of \(M_\lambda\) then gives graded simplicity. These are the native induction and reduced induction constructions in [Griffin, §4.1–4.2](https://arxiv.org/html/2607.05584v3#S4.SS1).

Distinct lowest \(A\)-modules give distinct graded admissible modules. Thus (7) is equivalently finiteness of the isomorphism classes of graded-simple admissible special-fiber modules with nonzero lowest space of dimension at most \(d\). The term “graded-simple” is retained: no assertion about arbitrary nonhomogeneous submodules in characteristic \(p\) is required. At two this VOA realization additionally requires the corresponding native identification and induction theorem.

Combining (7) with the accepted completion theorem gives

\[
\boxed{
\widehat Z\text{ finite over }R
\quad\Longleftrightarrow\quad
\text{finitely many such bounded-lowest-space special-fiber modules}.}
\tag{9}
\]

## A faithful bounded matrix family

The modules \(P_\lambda\), before taking simple quotients, jointly detect every element of \(A\). Indeed a nonzero element of any \(C\)-module has a nonzero localization at some maximal ideal: place its proper annihilator inside a maximal ideal. All maximal ideals of \(C=\operatorname{LC}(S_V,k)\) are evaluations at points of the compact space \(S_V\).

If right multiplication by \(a\in A\) is zero on every \(P_\lambda\), then \(1\otimes a=v_\lambda a=0\) at every point, so \(a=0\). Hence there is a faithful algebra map

\[
\boxed{
A^{\mathrm{op}}\hookrightarrow
\prod_{\lambda\in S_V}\operatorname{End}_k(P_\lambda),
\qquad \dim_kP_\lambda\le d.}
\tag{10}
\]

In particular \(A\) satisfies a uniform polynomial identity. An elementary bound, sufficient here without a sharper matrix-identity theorem, is the standard alternating polynomial in \(d^2+1\) variables: it vanishes on each endomorphism algebra, whose vector-space dimension is at most \(d^2\), and therefore on \(A\) through (10).

Let \(J(A)\) be the Jacobson radical. Every \(P_\lambda\) has composition length at most \(d\), and \(J(A)\) annihilates each simple composition factor. Therefore \(P_\lambda J(A)^d=0\) for every \(\lambda\). Faithfulness of the family proves the uniform actual bound

\[
\boxed{J(A)^d=0.}
\tag{11}
\]

This concerns the Jacobson radical, not every nilpotent element of \(A\). Noncentral matrix nilpotents are not silently placed in the radical. The infinite-dimensional branch therefore survives these bounded representation and radical constraints.

## Remaining specialization step

The modules in (5) are obtained directly from the actual reduced native algebra, so they respect all nonconformal native relations. They are annihilated by \(\pi\) when viewed as integral modules. Generic holomorphicity therefore does not see them after scalar extension to \(K\); it does not identify them with the vacuum module or make them vanish.

Likewise, the nonnegative integer grading of an induced module records the relative degree of a mode. It does not turn the full binomial character \(\lambda\in\mathbb Z_p\) into a bounded ordinary integer lowest weight. Supplying such an extra coordinate-compatible grading, or a lift to characteristic zero, would require a further theorem.

For a model whose finiteness is sought, the sufficient representation target is precise: exclude infinitely many graded-simple special-fiber modules whose lowest dimensions are all at most the fixed number \(d\). A finite count already suffices, without proving special-fiber semisimplicity or assuming a finite presentation over the non-Noetherian binomial algebra.

The [minimal coordinate countermodel](minimal-coordinate-countermodel.md) shows why this cannot be required of every allowed selected hull. Its actual native algebra has a quotient \(\operatorname{LC}(\mathbb Z_p,k)\), carrying each \(q_m\) to \(\binom Xm\). Evaluations therefore supply one-dimensional lowest modules for every \(\lambda\in\mathbb Z_p\), with an actual strongly rational holomorphic generic fiber. These are concrete instances of (5) with dimension one. The obstruction concerns the selected integral model; it neither excludes a different model with finite reduction nor contradicts the Lin–Pei conclusion.
