# Nonnormal Sylow correspondence

Status: bounded categorical result proved; complete author readback and the sole independent complete root review both passed without correction. The note is frozen. An odd scalar contraction exists, but its middle object contains more than the Sylow magnetic endpoint. Projection to that endpoint replaces the scalar by flux-dependent marks. This obstructs the specified linear transfer, while leaving fusion and generalized gauging open.

## Actual categorical setting

Let \(V\) be a strongly rational holomorphic VOA of central charge \(24n\), \(n\ge1\), let \(G\le\operatorname{Aut}(V)\) be finite, and assume \(U=V^G\) is strongly rational. Fix a coherent trivialization of the full anomaly. Suppose the magnetic \(G\)-endpoint \(W_G\) and the magnetic endpoint \(W_P\) for its restriction to a Sylow-two subgroup \(P\) are actual strongly rational holomorphic extensions. Normality of \(P\) is not assumed.

The actual electric and magnetic endpoints give the standard ribbon identification with \(\mathcal Z(\operatorname{Vec}_G)\), as proved in the frozen [finite-group elliptic theorem](finite-group-elliptic-congruence.md#ribbon-normalization). Write

\[
\mathcal A=\mathbb C[G],\qquad
\mathcal B=L(P,1),\qquad
X=G/P,\qquad m=[G:P].
\tag{1}
\]

These are the actual extension algebras of \(W_G,W_P\) in the selected gauge. Objects of the center are \(G\)-graded spaces with a \(G\)-action conjugating degrees. The endpoint grading follows directly from [Davydov–Simmons, Theorem 2.11, equations (14)–(15), Remark 2.22 and Theorem 3.2](https://arxiv.org/pdf/1603.04650): the full center of \(\mathbb C[P]\) is the induced, fiberwise algebra

\[
\mathcal B=\prod_{xP\in X}\mathbb C[xPx^{-1}],
\qquad
\mathcal B_g=\mathbb C[X^g],
\qquad
X^g=\{xP:g xP=xP\}.
\tag{2}
\]

Explicitly, write \(b_{g,xP}\) for its degree-\(g\) basis vector when \(g\in xPx^{-1}\). The product is \(b_{g,xP}b_{h,yP}=\delta_{xP,yP}b_{gh,xP}\), the unit is \(\sum_{xP}b_{1,xP}\), and \(q\in G\) sends this vector to \(b_{qgq^{-1},qxP}\). Thus (2) describes actual algebra multiplication and grading, not only its dimension.

The subsequent calculations hold in this concrete category independently of a VOA realization. Under the stated realization, they are calculations on the actual \(U\)-modules of the endpoints. They do not assert a new existence theorem for arbitrary endpoints.

## Odd contraction before projection

Put \(C=\mathbb C[P]\) in \(\operatorname{Vec}_G\), and form

\[
\mathcal M=\mathbb C[G]\otimes_C\mathbb C[G],
\qquad
\deg(e_x\otimes e_y)=xy,
\qquad
q\cdot(e_x\otimes e_y)=e_{qx}\otimes e_{yq^{-1}}.
\tag{3}
\]

The outer action preserves the balancing relation \(e_{xp}\otimes e_y=e_x\otimes e_{py}\), even when \(P\) is nonnormal. It conjugates the product degree, so \(\mathcal M\) is an honest object of the center. Define

\[
\eta(e_g)=\sum_{rP\in X}e_{gr}\otimes e_{r^{-1}},
\qquad
\mu(e_x\otimes e_y)=e_{xy}.
\tag{4}
\]

The summand in \(\eta\) is independent of the representative \(r\), by balancing. Both maps preserve degrees. Left translation of the coset representatives proves equivariance of \(\eta\), and equivariance of \(\mu\) is immediate. Therefore they are morphisms in \(\mathcal Z(\operatorname{Vec}_G)\), and

\[
\boxed{\mu\eta=m\,\mathrm{id}_{\mathcal A}.}
\tag{5}
\]

In particular, an odd scalar contraction is not itself forbidden.

Its middle object is important. There is an explicit equivariant graded isomorphism

\[
\mathcal M\longrightarrow\mathcal A\otimes\mathbb C[X],
\qquad
e_x\otimes e_y\longmapsto e_{xy}\otimes\delta_{xP},
\qquad
\mathcal M_g\cong\mathbb C[X].
\tag{6}
\]

Here \(\mathbb C[X]\) is the electric permutation representation, concentrated in identity degree. Under (6), \(\eta\) tensors with the constant vector and \(\mu\) tensors with the augmentation. Thus (5) still explicitly retains \(\mathcal A\) in its middle object. These are object morphisms; no extension-algebra structure on \(\mathcal M\), or multiplicativity of these maps, is asserted.

## Projection to the Sylow endpoint

By (2) and (6), \(\mathcal B\) is the graded equivariant subobject of \(\mathcal M\) spanned in degree \(g\) by the fixed cosets \(X^g\). Let \(i:\mathcal B\hookrightarrow\mathcal M\) be this inclusion and let \(\pi:\mathcal M\to\mathcal B\) retain these basis vectors and kill the others. The fixed-coset condition is preserved by simultaneous conjugation and translation, so both are center morphisms. Then

\[
\boxed{\mu i\pi\eta(e_g)=|X^g|\,e_g.}
\tag{7}
\]

The projection keeps basis vectors indexed by fixed cosets; it is not the projection onto all \(\langle g\rangle\)-invariant vectors of the permutation representation, which also contains orbit sums from nonfixed cosets.

If \(g\) has nontrivial odd order, then \(X^g\) is empty, since a fixed coset would put \(g\) in a conjugate of the two-group \(P\). Hence \(\mathcal B_g=0\), whereas \(\mathcal A_g\ne0\). Every morphism factoring through any finite direct sum \(\mathcal B^{\oplus r}\) therefore vanishes in that degree. It cannot equal a nonzero scalar multiple of \(\mathrm{id}_{\mathcal A}\). This is an obstruction to linear factorization through the actual endpoint, not to all tensor constructions involving it.

## The smallest nonnormal case

Take \(G=S_3\) and \(P=\langle(12)\rangle\). Denote the standard electric simple by \(E\), the transposition-flux simples with trivial and sign centralizer characters by \(T,T_-\), and the three-cycle-flux simples by \(C_0,C_1,C_2\), with the three characters of \(C_3\). The endpoint decompositions are

\[
\mathcal A=\mathbf1\oplus T\oplus C_0,
\qquad
\mathcal B=\mathbf1\oplus E\oplus T.
\tag{8}
\]

Indeed, the identity-degree coset representation is \(\mathbf1\oplus E\); a transposition fixes one coset and a three-cycle fixes none. Thus (7) acts on the three summands of \(\mathcal A\) by \(3,1,0\), respectively. The genuine odd middle object is instead

\[
\mathcal M
=\mathbf1\oplus E\oplus2T\oplus T_-\oplus C_0\oplus C_1\oplus C_2.
\tag{9}
\]

To obtain (9), tensor (8) with \(\mathbf1\oplus E\) in (6). The restrictions of \(E\) to \(C_2\) and \(C_3\) are respectively the sums of their two distinct characters and of the two nontrivial characters. Hence the additional summands cannot be silently replaced by \(\mathcal B\).

Fusion escapes the linear obstruction. Directly,

\[
T\otimes T
=\mathbf1\oplus E\oplus C_0\oplus C_1\oplus C_2,
\qquad
\mathcal A\text{ is a direct summand of }\mathcal B\otimes\mathcal B.
\tag{10}
\]

For the first identity, the identity-degree basis consists of the three pairs of equal transpositions, giving \(\mathbf1\oplus E\). Over each three-cycle, the three pairs of distinct transpositions form a regular \(C_3\)-set, giving all three \(C_j\). For the second assertion, use \(\mathbf1\otimes\mathbf1\), \(\mathbf1\otimes T\), and the \(C_0\)-summand of \(T\otimes T\), all inside the tensor product of the two decompositions of \(\mathcal B\). This is a direct summand as an object; an algebra embedding is not asserted.

## Ordinary symmetry and generalized gauging

The frozen [common-algebra obstruction](inner-normal-sylow-transfer.md#nonnormal-sylow-obstruction) is independent of the prime: the largest possible common conformal algebra above the specified \(U\) is \(\mathbb C[\operatorname{core}_G(P)]\). Its endpoint index \([G:\operatorname{core}_G(P)]\) is even when \(P\) is nonnormal. Thus it cannot supply the odd-index common base of the normal-Sylow proof.

There is also a direct symmetry obstruction in (8). An algebra automorphism of \(\mathcal B\) fixing \(U\) must permute the primitive idempotents of \(\mathcal B_1=\operatorname{Fun}(G/P)\) equivariantly. For this \(S_3\)-set, \(N_G(P)=P\), so that permutation is trivial. The remaining scalar on each homogeneous fiber is a character of \(P\), and equivariance determines it in every fiber. Consequently \(\operatorname{Aut}_U(W_P)\cong\widehat P\cong C_2\). The required order-three action fixing \(U\) does not exist. Actions moving \(U\) are not addressed.

Nevertheless, an odd-dimensional separable algebra in the nonlocal category is possible. [Davydov–Simmons, Proposition 1.3 and Theorem 3.2](https://arxiv.org/pdf/1603.04650) identify

\[
\mathcal D:=\mathcal Z(\operatorname{Vec}_{S_3})_{\mathcal B}
\simeq {}_{\mathbb C[C_2]}\operatorname{Vec}_{S_3}{}_{\mathbb C[C_2]}
\simeq(\operatorname{Vec}_{C_3})^{C_2}
\simeq\operatorname{Rep}(S_3).
\tag{11}
\]

The middle identification takes right-\(C_2\)-coset fibers: the left action becomes the inversion action of \(C_2\) on the \(C_3\)-grading. Fourier identification \(\operatorname{Vec}_{C_3}\simeq\operatorname{Rep}(\widehat C_3)\) gives the last equivalence. This is a monoidal statement about the nonlocal module category.

In its representation realization, let \(x\) be the two-dimensional simple and \(\varepsilon\) the sign. The algebra \(R=\operatorname{Fun}(S_3/C_2)=\mathbf1\oplus x\) is connected and separable, of dimension three. Its actual fusion relation is

\[
x^2=\mathbf1+\varepsilon+x,
\qquad
R^2-3R=\varepsilon-\mathbf1\ne0
\quad\text{in }K_0(\mathcal D)\otimes\mathbb Z_{(2)}.
\tag{12}
\]

The nonzero difference remains nonzero after localization because the simple classes form a free integral basis. Dimension evaluation loses this difference. Thus odd dimension does not identify fusion with an odd scalar operation. The algebra \(R\) lies in the nonlocal category \(\mathcal D\), whereas the ordinary module category of holomorphic \(W_P\) is \(\operatorname{Vec}\). The ordinary HKL conformal-extension theorem cannot turn this observation alone into the missing common VOA or the finite-group elliptic congruence.

The bounded conclusion is therefore exact: (5) is a valid odd contraction, (7) describes its failure to pass through the Sylow endpoint, and (10)–(12) leave a genuine generalized-gauging route open. A new arithmetic theorem for that route would have to control the additional sectors. No failure of Lin–Pei divisibility, or impossibility of every categorical bridge, is claimed.

## Review

The endpoint algebra grading and the nonlocal-module equivalence were checked in the primary Davydov–Simmons construction. The author read the complete saved note and all twelve displays, checking the balanced tensor and outer action, the genuine odd contraction, its electric middle object, the fixed-coset projection, every stated \(S_3\) decomposition, the object-summand qualification, the symmetry obstruction, and the odd-dimensional nonlocal algebra. This readback passed. The sole independent complete root review also passed without correction, checking the full saved proof and all twelve displays, including direct primary-source verification of Davydov–Simmons Theorem 2.11, Remark 2.22, Proposition 1.3 and Theorem 3.2. No additional whole-proof reviewer was commissioned. The note is frozen. No canonical result or index is changed by this note.
