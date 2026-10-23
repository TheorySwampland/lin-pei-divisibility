# A zero-weight section and the four-point degree

Research date: 2026-10-23. This author calculation continues batch 22 from `5238d08`; the [entry](../ENTRY.md) was reread in full. It sharpens the conditional strict-positivity theorem in [holomorphic charged sewing](holomorphic-charged-sewing.md). Generic generation by ground states, or ordinary semistability of the relevant physical coinvariant bundles, can replace unitarizable monodromy. Neither property follows merely from regular singularity, semisimple monodromy, parabolic degree zero or flat duality: an explicit rank-two countermodel below has all those geometric features and a nonconstant bounded section. The countermodel is not a VOA or a pseudounitary tensor-category realization.

## The physical bundle and its ground map

Keep the strongly rational CFT-type base \(U\), whose simple modules have nonnegative lowest weights. For four simple modules \(X_1,\ldots,X_4\) with lowest weight zero, put

\[
E=\mathbb V_{0,4}(U;X_1,X_2,X_3,X_4)
\quad\text{on}\quad
\overline{\mathcal M}_{0,4}\simeq\mathbb P^1.
\tag{1}
\]

Here \(E\) is the coinvariant bundle; conformal blocks form \(E^\vee\). The external ground states define a global morphism

\[
\gamma:W_0\otimes\mathscr O_{\mathbb P^1}\longrightarrow E,
\qquad W_0=\bigotimes_{i=1}^4(X_i)_0.
\tag{2}
\]

Weight-zero ground states have trivial formal-coordinate action, which is why the source is constant. The general construction of this map is given by [Damiolini–Gibney, Lemma 3.2.1](https://content.algebraicgeometry.nl/2023-3/2023-3-010.pdf). Surjectivity is a separate assertion.

If \(b_1,\ldots,b_r\) is a local horizontal frame of \(E^\vee\) and \(w\in W_0\), the vector of four-point functions is

\[
f_w(z)=\bigl(b_1(z)(\gamma(w)),\ldots,b_r(z)(\gamma(w))\bigr).
\tag{3}
\]

The \(b_j\) are horizontal. The global ground section \(\gamma(w)\) need not be horizontal. This distinction is the missing step in an argument that tries to deduce constancy directly from a flat connection.

## The degree criterion

For each of the three partitions \(I\mid I^c\) into two pairs and every simple \(U\)-module \(M\), define the nonnegative integer

\[
r_{I,M}
=\operatorname{rk}\mathbb V_{0,3}(U;X_I,M)
\operatorname{rk}\mathbb V_{0,3}(U;X_{I^c},M').
\tag{4}
\]

[Damiolini–Gibney–Tarasca, Corollary 2](https://arxiv.org/html/1910.01658) specializes, since the genus and external conformal weights are zero, to

\[
\boxed{\deg E=-\sum_{I,M}h_Mr_{I,M}\le0.}
\tag{5}
\]

The same physical factorization gives a semisimple logarithmic residue \(h_M\) on the \(M\)-channel. There is no genus-zero Hodge contribution or external-weight scalar term here. These are the physical sewing exponents, before replacing them by fractional representatives.

**Degree criterion.** If \(\deg E\ge0\), every function in (3) is constant in a flat frame.

Indeed, (5) then forces \(h_M=0\) whenever \(r_{I,M}>0\). All logarithmic residues vanish. The connection consequently extends without poles across all three boundary points. A flat bundle on \(\mathbb P^1\) is trivial as a flat bundle. Its global holomorphic sections are constant, proving the assertion.

Two useful sufficient conditions need no Hermitian metric:

* If (2) is generically surjective, one of its maximal exterior products is a nonzero section of \(\det E\). Hence \(\deg E\ge0\), and the degree criterion applies. It is enough to establish the full rank at one smooth four-point configuration; boundary surjectivity is unnecessary.
* If \(E\) is ordinarily semistable, negative degree implies \(H^0(E)=0\), so every ground section is zero. In degree zero, apply the degree criterion. Thus all ground functions are again constant, including the zero functions.

For rank one, any nonzero ground section already gives generic surjectivity. More generally, nefness of \(E\) or nonnegative degree of its determinant supplies the degree hypothesis, but is stronger than the specific rank condition needed in (2).

Applying either sufficient condition to every zero-weight external quadruple allows the coherent ground-state functor and representing-algebra argument of [the preceding theorem](holomorphic-charged-sewing.md#a-conditional-strict-positivity-theorem) to proceed unchanged. Thus it implies strict positivity of every nonvacuum simple \(U\)-module, and CFT type of every connected étale extension under consideration.

The contrapositive is an explicit geometric obstruction. A hypothetical non-CFT completion forces at least one such four-point bundle with a nonconstant ground function. For that bundle,

\[
\boxed{\deg E<0,\qquad H^0(E)\ne0.}
\tag{6}
\]

Writing \(E\simeq\bigoplus_j\mathscr O(a_j)\), there must be a summand with \(a_j\ge0\) and one with \(a_k\le-1\). In particular this physical bundle is unstable, and its ground map is not generically surjective. Equation (6) identifies the configuration that a new geometric theorem must exclude.

## Why the usual flat-bundle conclusions are insufficient

The physical boundary exponent is \(h_M\), not only \(\alpha_M=\{h_M\}\). If \(E_{\mathrm{Del}}\) denotes the logarithmic extension with residue representatives in \([0,1)\), the physical lattice in that channel is its modification by \(q^{\lfloor h_M\rfloor}\). Accordingly,

\[
\deg E=\deg E_{\mathrm{Del}}
-\sum_{I,M}\lfloor h_M\rfloor r_{I,M}.
\tag{7}
\]

Parabolic degree zero of a canonical extension does not give ordinary degree zero of (1). It also does not give ordinary or parabolic semistability against arbitrary holomorphic subbundles. Semisimple monodromy concerns flat subobjects; the ground-section image in (2) need not be flat. In the harmonic-bundle formulation, polystability concerns the Higgs bundle with its Higgs field, not automatically the physical holomorphic bundle in (1).

Duality does not resolve the sign. The actual dual bundle \(E^\vee\) has opposite degree and opposite connection residues. Replacing the external modules by their contragredients preserves their lowest weights and preserves the right-hand side of (5). It therefore does not identify the resulting physical sewing extension with \(E^\vee\). Such an identification would require a boundary correction. A perfect holomorphic self-pairing of \(E\) would force degree zero, but this is an extra assertion, not the ordinary conformal-block duality.

## A bounded irreducible countermodel

Consider the Gauss equation

\[
z(1-z)y''+\left(\frac23-\frac32z\right)y'-\frac1{18}y=0.
\tag{8}
\]

It has parameters \((a,b,c)=(1/6,1/3,2/3)\). Set

\[
\begin{aligned}
f_1(z)&={}_2F_1\left(\frac16,\frac13;\frac23;z\right),\\
f_2(z)&=z^{1/3}{}_2F_1\left(\frac12,\frac23;\frac43;z\right).
\end{aligned}
\tag{9}
\]

The local exponent pairs are

\[
\begin{array}{c|c}
0&(0,1/3)\\
1&(0,1/6)\\
\infty&(1/6,1/3).
\end{array}
\tag{10}
\]

These follow directly from the standard Gauss equation and Frobenius bases in [DLMF, §15.10(i)](https://dlmf.nist.gov/15.10). Every local branch of both components is bounded at every puncture, and both vanish at infinity. Nevertheless \(f_1'(0)=1/12\), so \(f=(f_1,f_2)\) is nonconstant.

The monodromy is irreducible, not merely a nonsemisimple exception. Around zero its two eigenvalues are distinct. At one, use the Frobenius basis with exponents \(0,1/6\). The connection coefficients of the two rows in (9) are

\[
\begin{pmatrix}
\dfrac{\Gamma(2/3)\Gamma(1/6)}{\Gamma(1/2)\Gamma(1/3)}
&\dfrac{\Gamma(2/3)\Gamma(-1/6)}{\Gamma(1/6)\Gamma(1/3)}\\[8pt]
\dfrac{\Gamma(4/3)\Gamma(1/6)}{\Gamma(5/6)\Gamma(2/3)}
&\dfrac{\Gamma(4/3)\Gamma(-1/6)}{\Gamma(1/2)\Gamma(2/3)}
\end{pmatrix}.
\tag{11}
\]

This is an invertible change of Frobenius basis, and every displayed entry is nonzero. Thus neither zero-monodromy eigenline is preserved by the monodromy at one. The representation is irreducible and hence semisimple. Its individual local monodromies are diagonalizable and of finite order.

Let \(E_{\mathrm{hyp}}\) be the evaluation-side logarithmic bundle: evaluation on the section \(s\) has coordinates \((f_1,f_2)\) in a horizontal block frame. Choose the extension whose residues are (10). All exponents already lie in \([0,1)\). The determinant residue formula gives

\[
\deg E_{\mathrm{hyp}}
=-\left(\frac13+\frac16+\frac16+\frac13\right)=-1.
\tag{12}
\]

The section \(s\) extends holomorphically and is nowhere zero in this extension. On the punctured curve this follows from the nonzero Wronskian of the fundamental solutions. At a boundary point, in a Frobenius frame its coordinates are the holomorphic leading factors of the two local solutions, each normalized to have value one. Consequently

\[
0\longrightarrow\mathscr O\xrightarrow{s}E_{\mathrm{hyp}}
\longrightarrow\mathscr O(-1)\longrightarrow0.
\tag{13}
\]

The extension splits because \(H^1(\mathbb P^1,\mathscr O(1))=0\). Hence

\[
\boxed{E_{\mathrm{hyp}}\simeq\mathscr O\oplus\mathscr O(-1).}
\tag{14}
\]

The sum of its parabolic weights is one, so its parabolic degree is zero despite (14). The subline generated by \(s\) is not flat: otherwise irreducibility would fail. This is exactly the distinction between a nonzero holomorphic ground section and a horizontal section.

A flat nondegenerate bilinear pairing can also be supplied without repairing the issue: take the direct sum of this local system and its contragredient, with the standard cross-pairing. This remains semisimple and retains \((s,0)\). Choosing canonical residue representatives for the dual gives the appropriate parabolic duality; it does not produce a perfect holomorphic self-pairing on the same unmodified lattice.

Thus bounded branches, nonnegative rational exponents, finite-order local monodromy, global semisimplicity and parabolic degree zero do not force constancy. Additional VOA or categorical information is needed to rule out (14); no VOA realization of this example is asserted.

## Scope of existing positivity input

[Damiolini–Gibney, Theorem 1](https://content.algebraicgeometry.nl/2023-3/2023-3-010.pdf) proves the relevant ground-map surjectivity when the VOA is strongly generated in degree one. That theorem does not establish it for an arbitrary strongly rational base. Its general ground-map construction should not be promoted to a surjectivity theorem.

The published [Chakravarty, Theorems 3.3, 3.6 and 3.8](https://academic.oup.com/imrn/article/2026/9/rnag079/8661190) also does not supply the missing sign here. Its four-point positivity condition is an input for propagation to higher point number; the maximal-weight and fusion-ring comparison criteria require additional hypotheses not implied by pseudounitarity. In particular a comparison must retain actual conformal weights, not just twists.

The resulting next target is finite and concrete: prove generic surjectivity of (2), or exclude the unstable splitting in (6), for the zero-weight quadruples relevant to the extension. General regular-singular or semisimple-monodromy formalism cannot replace that step.
