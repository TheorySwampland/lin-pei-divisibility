# Source-slot OPE channel

Research date: 2026-10-27, batch 43. The [entry](../ENTRY.md) and current next step were read in full. This note constructs actual source-slot mode families for the word maps in [positive coupon selection](positive-coupon-selection.md). Their exact contraction gives full matrix density on every individual generator slot, but also identifies their unchanged evaluation range. It then replaces selected lists of \(C_2\) and Zhu expressions by canonical finite sources.

The new source constructions and displayed deductions do not establish original reflection positivity, vanishing of the [selected residual](selected-real-range.md#selected-scalar), or Lin–Pei divisibility.

## Setting

Let \(V\) be a simple self-contragredient VOA of CFT type, with invariant symmetric bilinear form \(B\), normalized by \(B(\mathbf1,\mathbf1)=1\). Choose \(d\geq2\) such that

\[
 E=\bigoplus_{h=1}^{d}E_h,\qquad E_h=V_h
 \tag{1}
\]

strongly generates \(V\). Each \(E_h\) is nondegenerate for \(B\). Write \(D=L_{-1}\), and use the positive reference real tensor forms and their complex bilinear extensions from [the reconstruction](reflection-positive-character-realization.md#actual-tensor). Thus \(t\) denotes bilinear transpose, not a conjugate-linear operation.

A word type is a sequence

\[
 \alpha=((h_1,m_1),\ldots,(h_\ell,m_\ell)),
 \quad 1\leq h_i\leq d,\quad m_i\geq1,
 \quad |\alpha|=\sum_i(h_i+m_i-1).
 \tag{2}
\]

Its source and actual evaluation are

\[
 P_\alpha=\bigotimes_{i=1}^{\ell}E_{h_i},
 \qquad
 A_\alpha(e^1\otimes\cdots\otimes e^\ell)
 =e^1_{(-m_1)}\cdots e^\ell_{(-m_\ell)}\mathbf1.
 \tag{3}
\]

The empty type has source \(\mathbb C\), weight zero, and vacuum evaluation. Define

\[
 P_h=\bigoplus_{|\alpha|=h}P_\alpha,\qquad
 A_h:P_h\longrightarrow V_h.
 \tag{4}
\]

Every \(P_h\) is finite: a nonempty letter contributes at least one to its output weight. These sources use full grade spaces rather than a chosen basis or selected word inputs. Their maps are polynomial covariants of finitely many original OPE tensors.

## Slot return

For \(u,v\in E_h\), define the actual vacuum-return operator

\[
 K_h(u,v)
 =u_{(-1)}(v_{(-1)})^t\big|_{E_h}.
 \tag{5}
\]

The transpose in this formula maps \(E_h\) to \(V_0\). In the original mode convention it is

\[
 (v_{(-1)})^t
 =(-1)^h\sum_{j\geq0}\frac1{j!}
 (L_1^jv)_{(2h-j-1)}.
 \tag{6}
\]

The sum is finite. It retains every nonprimary component and every factorial denominator. The source and target grades force the intermediate state in (5) to lie in \(V_0\), so no spectral vacuum projector is needed.

**Proposition 1.** For \(u,v,w\in E_h\),

\[
 K_h(u,v)w=uB(v,w).
 \tag{7}
\]

Consequently,

\[
 \begin{aligned}
 K_h(u,v)^t&=K_h(v,u),\\
 K_h(u,v)K_h(a,b)&=B(v,a)K_h(u,b).
 \end{aligned}
 \tag{8}
\]

**Proof.** Since \(v_{(-1)}\mathbf1=v\), transpose and normalization give

\[
 (v_{(-1)})^t w=B(v,w)\mathbf1.
 \tag{9}
\]

Apply \(u_{(-1)}\), and then compose or transpose the resulting rank-one operator. \(\square\)

The open tensor family \(K_h:E_h\otimes E_h\to\operatorname{End}(E_h)\) therefore spans the entire matrix algebra. This statement holds at every VOA tensor point satisfying these identities; it does not use strong generation or a selected nondegenerate word minor.

For a \(B\)-orthonormal basis \(e_1,\ldots,e_{n_h}\), put \(K_{ij}=K_h(e_i,e_j)\). For every \(X\in\operatorname{End}(E_h)\),

\[
 \boxed{\quad
 \sum_{i,j}K_{ij}XK_{ij}^t=\operatorname{Tr}(X)I_{E_h},
 \qquad
 \sum_{i,j}K_{ij}K_{ij}^t=n_hI_{E_h}.
 \quad}
 \tag{10}
\]

These are contractions of the open family with the metric, hence independent of the displayed basis. They follow directly from \(K_{ij}=e_iB(e_j,\cdot)\). The same family gives the coefficient identity

\[
 X=\sum_{i,j}\operatorname{Tr}(K_{ij}^tX)K_{ij}.
 \tag{11}
\]

Equation (11) expresses an already specified covariant \(X\) through actual slot returns. It does not select \(X\) or supply arbitrary numerical weights as unmarked original tensors.

## Slot contraction

Fix one word type \(P=P_\alpha\), one slot \(s\) of grade \(h\), and an allowed evaluation \(A:P\to Q\). Write \(K_{ij}^{(s)}\) for the identity on all other slots and \(K_{ij}\) on slot \(s\). Then

\[
 \sum_{i,j}K_{ij}^{(s)}X(K_{ij}^{(s)})^t
 =I_{E_h}\otimes\operatorname{Tr}_{E_h}(X)
 \tag{12}
\]

after the chosen slot is moved to the first position. Products of the slot families span \(\operatorname{End}(P)\). For a direct sum of word types, this statement applies to each summand; it does not assert that slot operators alone connect different summands.

Let the source enlargement keep the two slot-return labels open:

\[
 \begin{aligned}
 \widetilde A_s:P\otimes E_h\otimes E_h&\longrightarrow Q,\\
 \widetilde A_s(p\otimes u\otimes v)&=A(K_h^{(s)}(u,v)p).
 \end{aligned}
 \tag{13}
\]

Its exact Gram operator is

\[
 \boxed{\qquad
 \widetilde A_s\widetilde A_s^t=n_hAA^t.
 \qquad}
 \tag{14}
\]

Indeed, contraction of the two additional source labels gives the second identity in (10). Inserting all slots gives the product of their dimension factors. Thus complete actual source-slot matrix density has a canonical contraction, but this contraction only rescales the original Gram.

More general OPE covariants on the slots can give \(ACA^t\) beyond a polynomial in \(AA^t\). Their real output image still lies in \(\operatorname{im}A\). The [source-slot limitation](selected-real-range.md#source-slot-limitation) proves, under the base reflection-positivity premise, that a symmetric reweighting cannot decrease the selected residual and a positive reweighting leaves it unchanged. Equations (5)–(14) provide literal mode families to which that result applies.

## Current equivariance

The degree-preserving current action supplies a further exact factorization. Let \(u\in V_1\). The zero mode \(u_{(0)}\) preserves each \(E_h\), annihilates the vacuum, and is a derivation:

\[
 [u_{(0)},a_{(n)}]=(u_{(0)}a)_{(n)}.
 \tag{15}
\]

On a full word-type source define

\[
 \rho_\alpha(u)=\sum_{s=1}^{\ell}
 I\otimes\cdots\otimes u_{(0)}|_{E_{h_s}}
 \otimes\cdots\otimes I.
 \tag{16}
\]

Moving \(u_{(0)}\) through the word in (3) gives

\[
 \boxed{\qquad u_{(0)}A_\alpha=A_\alpha\rho_\alpha(u).\qquad}
 \tag{17}
\]

The same factorization holds for \(C_2\)-pair and Zhu-circle evaluations on full word sources. For the former use

\[
 u_{(0)}(a_{(-2)}b)
 =(u_{(0)}a)_{(-2)}b+a_{(-2)}(u_{(0)}b).
 \tag{18}
\]

For the latter, if \(a\) is homogeneous of weight \(a_0\), use

\[
 a\circ b=\sum_{j=0}^{a_0}\binom{a_0}{j}a_{(j-2)}b
 \tag{19}
\]

and the fact that \(u_{(0)}a\) has the same weight \(a_0\). Therefore

\[
 u_{(0)}(a\circ b)=(u_{(0)}a)\circ b+a\circ(u_{(0)}b).
 \tag{20}
\]

Keeping \(u\) open makes these polynomial factorizations \(V_1\otimes P\to P\to Q\). Consequently, adjoining current outputs to any of these complete source families does not enlarge its image, including at a real invariant-fiber representative.

## Canonical \(C_2\) source

Give a word type its derivative count

\[
 \delta(\alpha)=\sum_i(m_i-1).
 \tag{21}
\]

Define the finite marked-word source

\[
 P_h^{[1]}
 =\bigoplus_{\substack{|\alpha|=h\\\delta(\alpha)\geq1}}P_\alpha,
 \qquad
 A_h^{[1]}=A_h|_{P_h^{[1]}}.
 \tag{22}
\]

Thus at least one mode in every word is \(-2\) or lower.

**Proposition 2.** If \(E\) strongly generates \(V\), then

\[
 \boxed{\qquad
 \operatorname{im}A_h^{[1]}=C_2(V)\cap V_h.
 \qquad}
 \tag{23}
\]

The input used from Li is that the canonical decreasing filtration satisfies \(F^1V=C_2(V)\), and its associated graded differential algebra is generated by \(V/C_2(V)\). Strong generators generate this last algebra. These are Corollary 3.6, Corollary 4.3, and Theorem 4.11 of [Li, Abelianizing vertex algebras](https://arxiv.org/html/math/0409140v1).

**Proof.** The inclusion from left to right follows from the defining filtration degree. For the reverse inclusion, start with \(x\in F^1V\cap V_h\). At each filtration degree \(p\geq1\), its symbol is a sum of derivative monomials in the images of \(E\), with total derivative degree \(p\). Lift these monomials as negative \(E\)-words using

\[
 (D^ke)_{(-1)}=k!\,e_{(-k-1)}.
 \tag{24}
\]

Each lift has derivative count \(p\); subtracting it leaves filtration degree at least \(p+1\).

This procedure terminates at fixed conformal weight. A nonzero defining word in \(F^pV_h\) with \(p\geq1\) has a positive-weight factor and weight at least \(p+1\): vacuum factors with positive derivative count vanish. Hence \(F^hV_h=0\). After at most \(h-1\) steps the remainder is zero, and every subtracted word belongs to (22). \(\square\)

This source requires neither a chosen basis of \(C_2(V)_h\) nor a chosen list of pairs representing it. Its evaluation uses only actual mode tensors and has no inverse Gram denominator. The normalized derivative conversion, if used, retains the factors \(1/k!\).

At a coherent real reconstructed VOA \(W\), the same polynomial map still lands in \(C_2(U)\), where \(U\) is the vertex subalgebra generated by the reconstructed \(E\). Equation (23) can be reapplied to \(U\) once its strong generation by \(E\) is established. It does not by itself preserve the original rank, establish strong generation in the new fiber, or imply the required selected residual vanishes.

For a finite \(C_2\)-cofiniteness witness, (22) can replace any selected pair source at its finitely many required output weights. It gives the whole original \(C_2\) image at those weights and may genuinely enlarge an incomplete list of pair evaluations. Once (22) is already used, its range cannot be improved by slot precomposition.

## Canonical Zhu source

Fix \(H\geq d\). With \(P_a\) and \(A_a\) from (4), define

\[
 \begin{aligned}
 P_H^\circ
 &=\bigoplus_{\substack{a,b\geq0\\a+b+1\leq H}}
 P_a\otimes P_b,\\
 Q_H&=\bigoplus_{h=1}^{H}V_h,\\
 A_H^\circ(p\otimes q)&=A_a(p)\circ A_b(q).
 \end{aligned}
 \tag{25}
\]

This is a finite source, canonical after \(E\) and \(H\) are fixed. The output in (19) has weights between \(b+1\) and \(a+b+1\), so it lies in \(Q_H\). All binomial coefficients and all lower-weight components of the circle product are retained.

**Proposition 3.** Suppose \(E\) strongly generates \(V\) and \(O(V)=V_+\), as for the strongly rational holomorphic original VOA in [the finite witness construction](reflection-positive-character-realization.md#finite-witness). Then there is a finite \(H\) such that

\[
 E\subseteq\operatorname{im}A_H^\circ.
 \tag{26}
\]

**Proof.** Choose a basis of the finite-dimensional \(E\) only for this existence argument. Each basis state lies in \(O(V)\), hence has a finite expression as a sum of circle products of homogeneous states. Strong generation expresses every input in those finitely many products as a finite sum of negative \(E\)-words of the same weight. Choose \(H\) at least the maximum of \(a+b+1\) across the resulting finitely many word pairs. Their sources are all included in (25), proving (26). The map (25) itself does not retain the temporary basis or chosen expressions. \(\square\)

No effective bound on \(H\) is obtained, and no surjectivity onto \(Q_H\) is asserted. For a reconstructed \(W\), every output of (25) belongs to \(O(U)\), but (26) still requires an actual real-range witness. In the notation of [the selected scalar](selected-real-range.md#selected-scalar), that condition is

\[
 \varepsilon_{A_H^\circ}(\iota_E)=0,
 \tag{27}
\]

where \(\iota_E:E\to Q_H\) is the grade inclusion. Increasing \(H\) adds literal circle evaluations and can enlarge the source image. Reweighting the fixed source at one \(H\) does not do so.

## Genuine output enlargement

The distinction between new evaluations and source precomposition can be made directly at the \(C_2\) level. For arbitrary homogeneous \(u,a,b\), the following original identities preserve \(C_2\):

\[
 \begin{aligned}
 D(a_{(-2)}b)
 &=(Da)_{(-2)}b+a_{(-2)}Db,\\
 u_{(0)}(a_{(-2)}b)
 &=(u_{(0)}a)_{(-2)}b+a_{(-2)}u_{(0)}b,\\
 u_{(-1)}(a_{(-2)}b)
 &=a_{(-2)}u_{(-1)}b
 +\sum_{j\geq0}\frac{(-1)^j}{(j+2)!}
 \bigl(D^{j+1}(u_{(j)}a)\bigr)_{(-2)}b.
 \end{aligned}
 \tag{28}
\]

The last sum is finite. It follows from

\[
 [u_{(-1)},a_{(-2)}]
 =\sum_{j\geq0}(-1)^j(u_{(j)}a)_{(-3-j)},
 \qquad
 (D^{j+1}x)_{(-2)}=(j+2)!\,x_{(-3-j)}.
 \tag{29}
\]

All intermediate states and factorial denominators are explicit. For \(\operatorname{wt}u=g\), the second and third operations raise output weight by \(g-1\) and \(g\), respectively. Only the current case \(g=1\) in the second line is the degree-preserving factorization already covered by (17). These cross-grade maps can add actual evaluations when the existing family is incomplete.

If every input must itself be a negative \(E\)-word, the states \(u_{(j)}a\) in (28) still require such an expansion. Existence at the original strongly generated VOA does not make that expansion a universally valid real covariant lift. The complete source (22) avoids selecting an original expansion at a fixed grade, while leaving the real-range condition visible.

For comparison, there is an unrestricted target construction with a much stronger Gram identity. For any \(A:P\to Q\), define

\[
 J_A:Q\otimes Q\otimes P\longrightarrow Q,
 \qquad J_A(u\otimes v\otimes p)=uB(v,Ap).
 \tag{30}
\]

Its contraction is

\[
 J_AJ_A^t=q(A)I_Q,\qquad q(A)=\operatorname{Tr}(A^tA).
 \tag{31}
\]

At a real fiber, \(q(A)>0\) whenever \(A\neq0\). Thus this family really can fill \(Q\). It imports arbitrary target states as new source labels, however, and is not generally an allowed negative-\(E\)-word, \(C_2\), or circle source.

There is an actual \(C_2\) failure already in the stress sector for \(c\neq0\). Put \(x=D\omega\in V_3\). Then

\[
 x=\omega_{(-2)}\mathbf1\in C_2(V),\qquad
 B(x,x)=2c,\qquad
 \omega\notin C_2(V)_2.
 \tag{32}
\]

For the last claim, weight counting gives \(C_2(V)_2=DV_1\); invariance gives \(B(\omega,DV_1)=B(L_1\omega,V_1)=0\), while \(B(\omega,\omega)=c/2\neq0\). The actual vacuum return \(\omega B(x,\cdot)\) sends \(x\) to \(2c\omega\), outside \(C_2(V)\). Therefore full output matrix density does not preserve this required source type.

For the original holomorphic VOA, \(O(V)=V_+\) means a positive-grade output endomorphism preserves \(O(V)\) as a subspace. That fact is not a finite circle factorization valid in the reconstructed fiber. Using it to justify (30) there would assume the Zhu conclusion that the finite witness is intended to prove.

The constructive remainder is therefore precise: use the canonical finite sources (22) and (25), add genuinely new admissible evaluations when necessary, and seek vanishing of their selected scalars. Full actual source-slot density and its canonical contraction are established, but they alone do not supply this vanishing.
