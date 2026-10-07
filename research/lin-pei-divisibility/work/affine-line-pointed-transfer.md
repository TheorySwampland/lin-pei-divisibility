# Pointed transfer for the affine-line orbifold

Status: proved; author readback and root's sole independent whole-proof review passed.

This note constructs an actual pointed common conformal subalgebra for the two orbifolds by \(E=C_3^2\) and \(H=E\rtimes C_8\). Their extension supports have overlap index eight. Hence the frozen pointed transfer theorem carries the factor three from the \(E\)-orbifold to the full \(H\)-orbifold. No sequential gauging theorem is assumed.

## Actual input and coherent choice

Use the [one-dimensional weight-two construction](one-dimensional-weight-two-voa.md). Write

\[
Z=A^{\otimes12},\qquad
H=E\rtimes Q,\qquad E=C_3^2,\quad Q=C_8,\qquad
U=Z^H,\quad P=Z^E.
\tag{1}
\]

Here \(H\) is the specified affine-line permutation group, \(Z\) is strongly rational and holomorphic, and \(c_Z=24n\), with \(n=2^{10414}\). The full \(H\)-anomaly vanishes, and all nonidentity twisted \(Z\)-modules have lowest weight greater than two. Consequently \(U\) and \(P\) are strongly rational and all their nonvacuum simple modules have positive weight, as verified in the cited construction.

Choose one coherent trivialization of the full \(H\)-anomaly, and use its restriction for the \(E\)-anomaly. All categories and algebras below use these compatible choices. The actual crossed-category and equivariantization theorem identifies

\[
\operatorname{Rep}(U)\simeq\mathcal Z(\operatorname{Vec}_H)
,\qquad
W=Z//H,\qquad Y=Z//E.
\tag{2}
\]

The equivalence in (2) is a ribbon equivalence with the standard positive ribbon structure. This follows from the positivity of the actual \(U\)-modules, as in the magnetic reconstruction in the cited construction. In particular, no alternative pivotal structure or formal modular-data realization is substituted.

We use the standard concrete model of \(\mathcal Z(\operatorname{Vec}_H)\): an object is an \(H\)-graded vector space with compatible \(H\)-action, and

\[
c(m_h\otimes v)=h\cdot v\otimes m_h,
\qquad
\theta(m_h)=h\cdot m_h.
\tag{3}
\]

Write \(\bar x\) for the image of \(x\in H\) in \(Q\).

## Three compatible algebras

The magnetic algebra for \(W\) is \(\mathcal M=\mathbb C[H]\), with degree \(|e_h|=h\), conjugation action, and ordinary group multiplication. Define two further algebras in the same category:

\[
\begin{aligned}
\mathcal B&=\mathbb C[E],
&|e_t|&=t,
&x\cdot e_t&=e_{xtx^{-1}},\\
\mathcal L&=\operatorname{Fun}(Q)\otimes\mathbb C[E],
&|\delta_q\otimes e_t|&=t,
&x\cdot(\delta_q\otimes e_t)
&=\delta_{\bar xq}\otimes e_{xtx^{-1}},\\
(\delta_q\otimes e_t)(\delta_r\otimes e_s)
&=\delta_{q,r}\,\delta_q\otimes e_{ts}.
\end{aligned}
\tag{4}
\]

The unit of \(\mathcal L\) is \(\sum_q\delta_q\otimes e_1\). Because \(E\) is abelian, its action on the labels \(t,s\in E\) is trivial; hence braided commutativity of \(\mathcal L\) follows directly from (3). The same check applies to \(\mathcal B\). Both twists are the identity. The algebras are separable: the ordinary group-algebra averaging splitting for \(\mathbb C[E]\), and the componentwise splitting for the function algebra, preserve the grading and the \(H\)-action.

Both are connected. For \(\mathcal B\), the identity-grade space is the single line \(e_1\). For \(\mathcal L\), that space is \(\operatorname{Fun}(Q)\), whose \(H\)-invariants are the constants. Thus \(\operatorname{Hom}(\mathbf1,\mathcal B)=\operatorname{Hom}(\mathbf1,\mathcal L)=\mathbb C\).

There are actual injective algebra morphisms in this graded equivariant category:

\[
\begin{aligned}
\iota_W:\mathcal B&\hookrightarrow\mathcal M,
&e_t&\longmapsto e_t,\\
\iota_Y:\mathcal B&\hookrightarrow\mathcal L,
&e_t&\longmapsto\sum_{q\in Q}\delta_q\otimes e_t.
\end{aligned}
\tag{5}
\]

They preserve unit, multiplication, grading, and the \(H\)-action. Normality of \(E\) is what makes the first source stable under that action.

## Identifying the actual \(E\)-orbifold

The subalgebra supported in the identity group degree,

\[
\mathcal P=\operatorname{Fun}(Q)\otimes e_1
\subset\mathcal L
\tag{6}
\]

is the actual algebra of the conformal extension \(P=Z^E\) over \(U=Z^H\). Indeed, \(Z\), viewed as a \(U\)-algebra, is the regular electric algebra \(\operatorname{Fun}(H)\). Taking the actual \(E\)-invariants gives \(\operatorname{Fun}(H/E)=\operatorname{Fun}(Q)\), including its pointwise multiplication.

For clarity, the relevant condensation can be checked explicitly. A local \(\mathcal P\)-module splits into fibers indexed by \(Q\), using the primitive idempotents \(\delta_q\). The \(H\)-action moves these fibers by left translation on \(Q\). Locality forces every nonzero homogeneous degree to lie in \(E\). Taking the identity-coset fiber therefore gives an \(E\)-graded space with \(E\)-action, and gives the ribbon equivalence

\[
\mathcal Z(\operatorname{Vec}_H)_{\mathcal P}^{\mathrm{loc}}
\simeq\mathcal Z(\operatorname{Vec}_E).
\tag{7}
\]

The tensor product over \(\mathcal P\) is fiberwise, so the same functor respects multiplication of algebra objects. Applied to \(\mathcal L\), its identity fiber is precisely \(\mathbb C[E]\), with magnetic grading, conjugation action, and ordinary multiplication.

This is also the explicit equivalence and transfer construction of [Davydov–Simmons, Theorem 2.11 and Remark 2.12](https://arxiv.org/pdf/1603.04650#page=11). Their Corollary 2.21 and Remark 2.22 identify the transferred algebra as \(L(E,1)\). The compatible restricted trivialization makes its fiber exactly the magnetic algebra used to define the actual \(Y=Z//E\).

The actual extension correspondence is functorial in these algebra objects and their morphisms; see [Huang–Kirillov–Lepowsky, Theorem 3.2](https://arxiv.org/pdf/1406.3420v1), and [Creutzig–Kanade–McRae, Theorem 3.65](https://arxiv.org/pdf/1705.05017v2#page=85). Thus the \(U\)-extension reconstructed from \(\mathcal L\) is isomorphic, over \(P\), to the specified \(E\)-orbifold \(Y\). This identifies an actual VOA algebra and its inclusion of \(P\), rather than assuming that gauging \(H\) is sequential gauging by \(E\) and \(Q\).

## The pointed common VOA

Reconstruct the algebra \(\mathcal B\) as a conformal extension \(T\) of \(U\). This is an actual CFT-type VOA: its twist is one, every nonvacuum \(U\)-summand has positive weight, and the unique vacuum summand occurs once. Hence its weights are nonnegative integers and \(T_0=\mathbb C\mathbf1\). It is simple. Indeed, any nonzero graded equivariant ideal of \(\mathbb C[E]\) contains a nonzero multiple of some \(e_t\); multiplication by \(e_{t^{-1}}\) gives the unit, and hence the whole algebra.

[Creutzig–McRae–Shimizu–Yadav, Theorem 4.10](https://arxiv.org/pdf/2409.14618v2#page=47), then makes \(T\) strongly rational. The morphisms (5), under the actual extension correspondence, supply injective conformal VOA maps

\[
U\subset T\hookrightarrow W,
\qquad
U\subset T\hookrightarrow Y.
\tag{8}
\]

All these VOAs have the same conformal vector and central charge \(24n\).

The local category of \(\mathcal B\) is exactly the untwisted quotient double:

\[
\operatorname{Rep}(T)
\simeq\mathcal Z(\operatorname{Vec}_H)_{\mathcal B}^{\mathrm{loc}}
\simeq\mathcal Z(\operatorname{Vec}_Q).
\tag{9}
\]

The first equivalence is the actual local-module correspondence in CKM. The second is a ribbon equivalence by [Davydov–Simmons, Theorem 2.17](https://arxiv.org/pdf/1603.04650#page=15). In its notation the ambient associator, subgroup multiplication cocycle, and action cochain are all one. Consequently its quotient cocycle, equation (20), is identically one. A twisted double of \(Q\) is not being silently replaced by the untwisted one.

One can see the quotient and the endpoint algebras directly. For a local right \(\mathcal B\)-module \(M\), identify \(m e_t\) with \(m\) for every \(t\in E\). The resulting quotient \(\overline M\) is graded by \(H/E\). Locality gives, for \(m_h\in M_h\) and \(f\in E\),

\[
f\cdot m_h
=m_h e_{h^{-1}fhf^{-1}},
\tag{10}
\]

so \(E\) acts trivially on \(\overline M\), and the action descends to \(Q\). The braiding and twist in (3) descend to the standard ones for \(Q\). This realizes the equivalence (9).

Under this quotient, the endpoint algebras become

\[
\overline{\mathcal M}=\mathbb C[Q],
\qquad
\overline{\mathcal L}=\operatorname{Fun}(Q).
\tag{11}
\]

For the first, the relations are \(e_{ht}=e_h\), and normality of \(E\) gives the ordinary quotient group multiplication. For the second, the relations remove the group-algebra factor in each fiber, leaving the pointwise function algebra with the regular \(Q\)-action. Both calculations preserve the actual embeddings in (5).

## Exact transfer index

Because \(Q=C_8\), its standard double is the pointed metric category with labels \(D=Q\times\widehat Q\), dimension one for each simple, and twist \((q,\chi)\mapsto\chi(q)\). Equations (8)–(11) therefore give actual multiplicity-one Lagrangian decompositions over \(T\): \(Y\) has the electric support \(I=\{1\}\times\widehat Q\), and \(W\) has the magnetic support \(J=Q\times\{1\}\). In particular,

\[
|I|=|J|=8,\qquad I\cap J=\{1\},\qquad
m=[I:I\cap J]=8.
\tag{12}
\]

All ribbon and actual-embedding hypotheses of the frozen [pointed common-subalgebra transfer theorem](pointed-extension-prime-transfer.md#result) now hold. Its three-primary congruence gives

\[
\boxed{\ 8\,\dim W_n\equiv\dim Y_n\pmod3.\ }
\tag{13}
\]

Thus \(3\mid\dim Y_n\) implies \(3\mid\dim W_n\). Establishing that premise, for example from an elliptic character identity for \(Y\), is separate from this bridge. The proof does not assert a general sequential gauging theorem, and does not require a classification of normal-subgroup orbifolds.

The premise is now supplied by the independently reviewed [four-triple elliptic theorem](four-triple-elliptic-vanishing.md), which applies to every compatible choice of the intermediate extension. Hence the constructed \(W\) satisfies its full Lin–Pei target \(3\mid\dim W_n\).

## Review

The author read back the complete thirteen-equation proof: **PASS**. Root completed the sole independent whole-proof review of the algebra maps, the actual \(E\)-orbifold identification, simplicity and CFT type of the common VOA, the right-module locality formula, the trivial quotient cocycle in Davydov–Simmons equation (20), and the exact overlap index: **PASS**, with no correction. The frozen pointed transfer theorem is reused with all its actual ribbon and embedding hypotheses verified.
