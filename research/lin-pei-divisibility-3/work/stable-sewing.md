# Stable sewing and its arithmetic boundary

The full Lin–Pei proposition remains unresolved. This branch distinguishes three levels of all-genus information: genuine Teichmüller vacuum sections, their abstract group-like coalgebra, and topological sewing contractions. The first level may contain an arithmetic realizability obstruction. The latter two do not imply such an obstruction by themselves.

The new arguments below give a finite-genus obstruction to mixing known vacuum systems, a finite determination theorem for the total elliptic boundary test, and a precise conditional integral-coalgebra route. The companion [coherent factorization model](coherent-factorization-model.md) gives an explicit all-genus positive Frobenius model with an integral product lattice, integer genus-two amplitude, and half-integral genus-three amplitude. These are author derivations awaiting independent review; no VOA counterexample or general arithmetic proof is claimed.

## Geometric input

For \(k=12n\), put

\[
C_k=\varprojlim_g H^0(\overline{\mathcal M}_g,\lambda_g^k).
\]

The transition is restriction to the nonseparating boundary. Separating restriction supplies a coproduct. Carpi–Codogni construct, for every target VOA, a normalized stable section \(G_V=(F_{V,g})_g\in C_k\) satisfying

\[
\Delta G_V=G_V\otimes G_V,
\qquad
F_{V,1}=\Delta_{\rm ell}^{\,n}Z_V.
\tag{1}
\]

Their Questions 10.5 leave finite dimensionality of \(C_k\), stabilization in genus, and a group-like basis open; Conjecture 10.6 asks whether every group-like stable section comes from a holomorphic VOA. Thus neither arbitrary-character extension nor a stable geometric classification is available. See [Carpi–Codogni, arXiv:2605.26972v1, Theorem 1.1 and §10](https://arxiv.org/html/2605.26972v1#S10).

The distinction is material: an all-genus extension of \(j^n+6\) as actual global sections satisfying (1) has not been constructed. An abstract coalgebra or a CohFT below must not be described as such an extension.

## Separating rigidity of finite mixing

Here is an elementary strengthening of the usual linear independence of group-like elements, with a finite detection bound.

**Proposition.** Let \(G_1,\ldots,G_r\) be distinct normalized stable section systems of the same weight. Suppose their genus-\(h\) sections are pairwise distinct. Let

\[
H_g=\sum_{i=1}^r c_iF_{i,g},
\qquad
\sum_i c_i=1.
\tag{2}
\]

If \(H\) satisfies separating factorization for degenerations of genus \(mh\) into \(m\) genus-\(h\) components, for every \(1\le m\le r\), then precisely one coefficient in (2) equals one and all others vanish.

**Proof.** Discard zero coefficients. Put \(x_i=F_{i,h}\) and \(x=H_h\). Iterated factorization gives

\[
\sum_i c_i x_i^{\otimes m}=x^{\otimes m}
\qquad(1\le m\le r).
\tag{3}
\]

Choose a linear functional \(\ell\) which takes distinct values on the distinct vectors in \(\{x_1,\ldots,x_r,x\}\). This is possible outside finitely many proper hyperplanes in the dual space. With \(t_i=\ell(x_i)\) and \(t=\ell(x)\), equation (3), together with normalization for \(m=0\), says

\[
\sum_i c_it_i^m=t^m
\qquad(0\le m\le r).
\]

The difference of these two finite atomic measures has at most \(r+1\) distinct support points. The Vandermonde matrix for the first \(r+1\) moments is invertible on that support. Hence the measures agree, so \(x=x_j\) and \(c_i=\delta_{ij}\). ∎

For any finite collection of distinct stable systems, an \(h\) as in the proposition exists: choose a genus distinguishing each pair and take the largest one. Nonseparating compatibility ensures that a distinction persists at every larger genus. When the elliptic characters are already distinct, \(h=1\) suffices.

This rules out a natural attempted countermodel. Let \(G_0\) and \(G_1\) be the actual systems of the \(E_8^3\) lattice VOA and the moonshine VOA, whose normalized elliptic forms are

\[
f_0=A,\qquad f_1=A-744B,
\qquad A=E_4^3,\quad B=\Delta_{\rm ell}.
\]

The mixture

\[
H_g=\frac{125}{124}F_{0,g}-\frac1{124}F_{1,g}
\tag{4}
\]

has \(H_1=A+6B\), hence formal character \(j+6\). Nevertheless its genus-two separating restriction obeys

\[
W(H_2)-(A+6B)\otimes(A+6B)
=-4500B\otimes B\ne0.
\tag{5}
\]

Equation (5) follows from the elementary covariance formula

\[
\sum_i c_if_i\otimes f_i-
\Bigl(\sum_i c_if_i\Bigr)^{\otimes2}
=c_0c_1(f_0-f_1)^{\otimes2}.
\]

An independently chosen genus-two correction can repair (5), as the earlier genus-two calculation shows. The proposition says that repairing every genus cannot stay in a finite linear span of distinct genuine systems. New coherent global data would be required. This is a realizability constraint, but it does not itself establish a congruence.

## Finite determination of the total elliptic boundary test

There is a useful limited finiteness theorem which does not assume that \(C_k\) is finite dimensional.

Let

\[
E=H^0(\overline{\mathcal M}_{1,1},\lambda^k)
=M_k(\mathrm{SL}_2(\mathbb Z))_{\mathbb C}.
\]

For \(g\ge2\), let

\[
T_g:H^0(\overline{\mathcal M}_g,\lambda_g^k)
\longrightarrow E^{\otimes g}
\]

be restriction to a curve with \(g\) elliptic components and a rational connecting tree. One may take the usual direct gluing for \(g=2\), and attach \(g\) elliptic tails to a stable rational spine for \(g\ge3\). The Hodge line is the product of the elliptic Hodge lines. Since the rational moduli factor is proper and connected, a global section has no additional dependence on that factor. Write \(U_g=\operatorname{im}T_g\).

A normalized elliptic form \(f\) passes the *independent total-boundary test* if

\[
f^{\otimes g}\in U_g\quad\hbox{for every }g.
\tag{6}
\]

This allows the extending section to be chosen separately in each genus. It therefore retains less information than an actual stable group-like system.

**Proposition.** For fixed \(k\), there is a finite integer \(G(k)\) such that (6) is equivalent to its conditions for \(g\le G(k)\).

**Proof.** Choose coordinates on the finite-dimensional affine space of normalized \(f\in E\). Every linear functional annihilating \(U_g\), evaluated on \(f^{\otimes g}\), is a polynomial of degree at most \(g\) in these coordinates. Let \(I_g\) be the ideal generated by these polynomials. The ideal

\[
I=\sum_{g\ge1}I_g
\]

in the finite-variable polynomial ring is finitely generated. Its finitely many generators involve only finitely many of the \(I_g\), so \(I=\sum_{g\le G}I_g\) for some \(G\). The common zero sets agree. ∎

No effective \(G(k)\) follows from this argument. It also provides no coherent choice of the extending sections and no actual OPE tensor.

On the affine line

\[
f_t=A^n+tB^n,\qquad Z_t=j^n+t,
\tag{7}
\]

the entire independent total-boundary condition therefore either holds for every \(t\in\mathbb C\), or permits only finitely many \(t\). Indeed, a nonzero ideal of \(\mathbb C[t]\) has a finite zero set. Consequently this particular geometric test cannot pick out an infinite congruence class while retaining infinitely many points on (7). If it excludes \(t=6\), it does so through an algebraic classification constraint, rather than by defining an infinite arithmetic progression. The actual VOA set at fixed central charge may well be finite, so this observation does not exclude a successful global geometric proof.

## Finite coalgebra and an arithmetic order

Finite dimensionality would make group-like sections discrete, but it would not by itself supply the desired denominator cancellation. The exact additional algebraic input can be stated without requiring integral Fourier coefficients.

Assume, conditionally, that a finite-dimensional rational coalgebra \(C\) contains the stable sections under consideration and that genus-one restriction is rational. Put \(\mathscr A=C^*\), with the convolution product. A normalized group-like \(G\in C\otimes\mathbb C\) defines a unital algebra homomorphism

\[
\varphi_G:\mathscr A\longrightarrow\mathbb C,
\qquad \varphi_G(a)=a(G).
\tag{8}
\]

Define the linear functional

\[
a_n(x)=\frac n{12}\operatorname{CT}
\left(\Delta_{\rm ell}^{-n}\operatorname{res}_1(x)\right).
\tag{9}
\]

For a VOA section, \(\varphi_{G_V}(a_n)=n\dim V_n/12\).

**Conditional criterion.** If \(a_n\) belongs to a subring \(\mathscr A_0\subset\mathscr A\) which contains \(1\) and is a finitely generated \(\mathbb Z\)-module, then every eligible \(G_V\) in \(C\) satisfies Lin–Pei.

**Proof.** Multiplication by \(a_n\) on the finite free abelian group \(\mathscr A_0\) has an integral matrix. Its monic characteristic polynomial annihilates \(a_n\) by Cayley–Hamilton. Applying (8) shows that the rational number \(n\dim V_n/12\) is an algebraic integer, hence an integer. ∎

The essential input is the inclusion of (9) in such an order. A rational finite-dimensional algebra always has orders, but they need not contain (9). Neither ordinary integral OPE coefficients nor an arbitrary integral lattice in \(C\) establishes this inclusion. The criterion concerns an order in the *dual stable coalgebra*, not the perfect critical-state lattice already ruled out elsewhere.

Here is an explicit abstract countermodel to omitting that input. For an odd \(n\), let \(C=\mathbb Qe\), with

\[
\Delta e=e\otimes e,\qquad\varepsilon(e)=1,
\qquad\operatorname{res}_1(e)=A^n+6B^n.
\tag{10}
\]

Then \(C\) is one dimensional and has the integral coalgebra lattice \(\mathbb Ze\). Its normalized group-like point has integral elliptic character \(j^n+6\), but \(a_n(e)\notin\mathbb Z\), since its constant coefficient is \(6\pmod{24}\). The abstract algebraic data are perfectly consistent; (9) simply does not belong to an order. This is not a system of global Teichmüller forms. It shows exactly why finite-dimensional group-like algebra, even with an integral coalgebra lattice and integral genus-one series, cannot alone prove the congruence.

## Topological sewing retains a denominator

The [companion construction](coherent-factorization-model.md) strengthens this last limitation from an abstract coalgebra to an actual finite product with coherent sewing on every surface. Its positive semisimple Frobenius algebra has idempotent weights

\[
\left(\frac1{20},\frac1{20},\frac1{20},\frac1{20},
\frac2{15},\frac23\right),
\]

whose sum is one. Its closed amplitudes are

\[
Z_g=\sum_i\lambda_i^{1-g},\qquad
Z_0=1,\quad Z_1=6,\quad Z_2=89,\quad
Z_3=\frac{3317}{2}.
\tag{11}
\]

The note supplies a normalized integral positive Gram form and a multiplication-closed lattice. Thus neither positivity, finite dimensionality, an integral product lattice, nor all-genus associativity and sewing removes the half-integer in (11).

This model has no VOA grading, conformal vector, Virasoro Ward identity, or holomorphic modular character. Its \(Z_3\) is not the selected VOA Fourier moment \(\mathcal I_n\). It only disproves the inference from the listed topological properties to general contraction integrality. The companion rank-one Hodge CohFT also shows that the actual coinvariant class is \(\exp(12n\lambda)\) in every genus, so this Hodge-class shadow and its tautological identities depend on \(n\), while forgetting \(D\).

The model's handle has several eigenvalues. If a normalized Frobenius handle were instead scalar, \(h=t1\), then its torus trace would force \(t=\dim A\in\mathbb Z\). This also rules out a tempting direct identification: if multiplication by this handle were literally the actual critical operator \(A_n=(nD/12)I\) on the same space \(V_n\), then \(nD/12=D\), forcing \(n=12\) whenever \(D>0\). Thus a universally normalized Frobenius handle on \(V_n\) is too strong. Allowing sphere normalization \(\varepsilon(1)=s\) gives \(t=D/s\); matching the critical operator requires \(s=12/n\), returning the original denominator through the normalization.

## Remaining global question

The promising geometric question is still whether the actual group-like section \(G_V\), together with the finite-dimensional graded OPE tensors which sew it, forces integrality of the selected cubic. The present work gives no all-genus Teichmüller extension of a violating character and no theorem that such an extension is impossible.

A concrete positive route would be an order in a finite stable dual algebra containing (9), or a monic integral relation for (9) derived from the actual global geometry. A concrete negative route would require genuine compatible global sections and all required graded tensor identities for a violating character. An arbitrary complex genus-three lift, the formal coalgebra (10), and the fully coherent topological model (11) do not reach that second standard.
