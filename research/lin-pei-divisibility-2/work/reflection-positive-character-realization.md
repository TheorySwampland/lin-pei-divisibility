# Reflection positivity and character realization

Research date: 2026-10-27. This note gives a conditional construction for an actual strongly rational holomorphic complex VOA \(V\). A specified positivity condition on contractions of its multiplication tensors, augmented by finitely many actual linear lifting maps, produces a strongly rational holomorphic **unitary** VOA with exactly the same graded dimensions. The construction does not require a real form of \(V\), an isomorphism \(V\cong\overline V\), or closedness of the original tensor orbit. The positivity condition itself remains unproved for arbitrary targets.

The new step is preservation of the target class through real invariant-theory reconstruction. Bare reconstruction can lose finite generation and rationality; finite OPE, \(C_2\), and Zhu witnesses prevent that loss. The statement is an author deduction with a proof below, not an independently reviewed theorem or a solution of the [divisibility problem](../input/01-lin-pei-divisibility.md).

## Actual tensor

Let \(V=\bigoplus_{h\geq0}V_h\) be strongly rational and holomorphic, with real central charge \(c\). Let \(B\) be its invariant symmetric bilinear form normalized by \(B(\mathbf1,\mathbf1)=1\). Write \(d_h=\dim V_h\). Choose a complex \(B\)-orthonormal basis in every grade and put

\[
 H_h=\mathbb R^{d_h},\qquad V_h\simeq H_h\otimes_{\mathbb R}\mathbb C.
 \tag{1}
\]

The reference real spaces in (1) have positive Euclidean forms. This is only a choice of coordinates for a nondegenerate complex symmetric form; reference conjugation is not assumed to preserve multiplication.

For every triple \(a,b,c'\geq0\), record the actual homogeneous mode map

\[
 \mu_{ab}^{c'}:V_a\otimes V_b\longrightarrow V_{c'},
 \qquad
 \mu_{ab}^{c'}(u,v)=u_{(a+b-c'-1)}v.
 \tag{2}
\]

Using \(B\), regard each map as a tensor with three covariant, grade-labelled slots. Include the vacuum and conformal vector as distinguished tensor types. Later we add finitely many linear maps between tensor powers of the low-weight spaces; their output slots are also converted to covariant slots using \(B\). Repeated types remain separately labelled.

A finite package \(F\) of these types is a point \(x_F\) in the complexification of a finite-dimensional real tensor space \(T_F\). The groups

\[
 K_F=\prod_{h\ {\rm occurring\ in}\ F}O(d_h,\mathbb R),
 \qquad
 G_F=\prod_{h\ {\rm occurring\ in}\ F}O(d_h,\mathbb C)
 \tag{3}
\]

act on all slots of the corresponding grades. Vacuum slots of grade zero may be included in the same convention. Each \(T_F\) has its tensor-product positive Euclidean inner product.

The orthogonal first fundamental theorem says that invariant polynomials are spanned by complete contractions: take finitely many copies of the labelled tensors and pair every slot with a slot of the same grade. Polarization handles repeated tensor types. Thus the values

\[
 p(x_F),\qquad p\in\mathbb R[T_F]^{K_F},
 \tag{4}
\]

are actual finite scalar contractions of the specified VOA data. This uses the ordinary orthogonal tensor invariant theorem, in the framework discussed in [Schrijver, Tensor subalgebras and the first fundamental theorem of invariant theory](https://arxiv.org/abs/math/0604240). No positivity follows from that theorem.

For a real polynomial \(f\) on \(T_F\), define its Reynolds-averaged square

\[
 \mathcal R_F(f^2)(t)=\int_{K_F}f(kt)^2\,dk.
 \tag{5}
\]

The integral in (5) defines a polynomial with real coefficients and is then evaluated on complex points. It is an invariant polynomial, hence a real linear combination of the contractions (4).

The precise additional hypothesis is

\[
 \boxed{\quad
 \mathcal R_F(f^2)(x_F)\in\mathbb R_{\geq0}
 \quad\text{for every finite package }F
 \text{ and every }f\in\mathbb R[T_F].
 \quad}
 \tag{RP}
\]

Equivalently, every finite matrix

\[
 \left(\mathcal R_F(f_i f_j)(x_F)\right)_{i,j}
 \tag{6}
\]

is real positive semidefinite. The condition is independent of the complex \(B\)-orthonormal bases used in (1), because every polynomial being evaluated is \(G_F\)-invariant. It does depend on the chosen additional lifting tensors. Positivity of all entries in (6) is neither required nor sufficient; the condition concerns the quadratic forms.

Reflection positivity characterizations of real tensor models provide a precedent, notably [Regts, A characterization of edge reflection positive partition functions of vertex coloring models](https://arxiv.org/html/1302.6497v1). Here the tensor types can be ordered, have several grade colours, and include auxiliary maps. The proof below establishes the required finite-dimensional statement directly rather than identifying this setting with the graph model of that paper.

## Positive real fiber

**Lemma 1.** Let \(T\) be a finite-dimensional real orthogonal representation of a product \(K\) of real orthogonal groups, and let \(G\) be its complexification. For \(x\in T_{\mathbb C}\), the following are equivalent:

1. \(\mathcal R(f^2)(x)\) is real and nonnegative for every real polynomial \(f\) on \(T\).
2. There is \(r\in T\) such that \(p(r)=p(x)\) for every real invariant polynomial \(p\).

When these conditions hold, the real fiber

\[
 X_x=\{r\in T:p(r)=p(x)\ \text{for all }p\in\mathbb R[T]^K\}
 \tag{7}
\]

is nonempty and compact. Every \(r\in X_x\) lies in the Zariski closure of \(Gx\). In particular, every \(G\)-equivariant polynomial identity satisfied by \(x\) is also satisfied by \(r\).

**Proof.** Condition 2 implies condition 1 because \(\mathcal R(f^2)\) is invariant and has a nonnegative value at every real point.

Assume condition 1. For a real invariant polynomial \(p\), applying it to \(f=p+s\), with \(s\in\mathbb R\), shows that \((p(x)+s)^2\) is real and nonnegative for every \(s\). Hence \(p(x)\in\mathbb R\).

Choose real invariant generators \(p_1,\ldots,p_N\), and put \(a_i=p_i(x)\). If the real equations \(p_i-a_i=0\) had no solution, the real Nullstellensatz would give

\[
 -1=\sum_j f_j^2+\sum_i q_i(p_i-a_i)
 \tag{8}
\]

with real polynomials \(f_j,q_i\). The needed empty-real-variety form is, for example, [Sturmfels, Solving Systems of Polynomial Equations, Corollary 7.7](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/Sturmfels/cbms.pdf). Apply the Reynolds operator to (8). Since each \(p_i-a_i\) is invariant, evaluation at \(x\) gives

\[
 -1=\sum_j\mathcal R(f_j^2)(x)\geq0,
 \tag{9}
\]

a contradiction. This proves nonemptiness.

The equations in (7) define a closed real set. The squared Euclidean norm \(q(t)=\|t\|^2\), interpreted as a real polynomial and then complexified, is invariant. Thus \(q(r)=q(x)\) throughout (7), so the fiber is bounded and therefore compact.

For real \(r\), the moment map for \(K\) vanishes: if \(\xi\) lies in the Lie algebra of \(K\), its action on \(T\) is real skew-symmetric, so \(\langle\xi r,r\rangle=0\). The Kempf–Ness criterion therefore makes \(Gr\) closed; see [Losev, The Kempf–Ness theorem and Invariant Theory, Theorem 4](https://arxiv.org/html/math/0605756v1). A fiber of the affine quotient by a complex reductive group contains a unique closed orbit, and that orbit lies in the closure of every orbit in the fiber. Consequently \(r\in\overline{Gx}\).

The zero set of a \(G\)-equivariant polynomial map is closed and \(G\)-stable. If it contains \(x\), it contains \(\overline{Gx}\), proving the last assertion. \(\square\)

The last step is the reason one need not assume that the orbit of the original VOA tensors is closed. The reconstruction uses its closed limiting orbit. No claim that \(r\in Gx\) is made.

## Compatible reconstruction

**Proposition 2.** Suppose that (RP) holds for all finite packages of the actual mode tensors, vacuum, and conformal vector, with any fixed finite collection of additional tensors included. Then the same graded vector space dimensions support a unitary VOA \(W\) of CFT type and central charge \(c\). Every equivariant polynomial identity involving finitely many of the specified tensors is preserved. The reconstructed additional tensors are real.

**Proof.** Choose a nested sequence \(F_1\subseteq F_2\subseteq\cdots\) exhausting all tensor types, with every \(F_j\) containing the fixed additional collection. For each \(j\), let \(X_j\) be the real fiber (7) for \(x_{F_j}\). Lemma 1 makes \(X_j\) nonempty and compact.

Coordinate projection takes \(X_{j+1}\) into \(X_j\): a polynomial invariant on a smaller package extends to an invariant on the larger one. Choose points in the \(X_j\), successively take convergent subsequences on each fixed smaller package, and take a diagonal subsequence. This gives compatible real tensors \(r_F\) on every finite package. Surjectivity of the projection maps is unnecessary.

Each coefficient of the VOA identities is a polynomial identity involving finitely many of the maps (2), the vacuum, and the conformal vector. For fixed homogeneous inputs and fixed mode indices, the sums in the coefficient form of the Jacobi identity are finite by the nonnegative grading. The vacuum, translation, Virasoro, \(L_0|_{H_h}=h\), and \(B\)-invariance identities have the same property. All these identities are equivariant under the relevant product of orthogonal groups.

Lemma 1 preserves each identity in a package containing its tensors. The compatible real maps therefore define a VOA on

\[
 W=\bigoplus_{h\geq0}H_h\otimes_{\mathbb R}\mathbb C.
 \tag{10}
\]

Ordinary conjugation \(\theta\) fixes the reconstructed vacuum and conformal vector and preserves every mode. The complexification of the Euclidean form on the real spaces \(H_h\) remains invariant. Hence

\[
 H(u,v)=B(\theta u,v)
 \tag{11}
\]

is a positive-definite invariant Hermitian form. The VOA is unitary. The central charge and every \(L_0\)-eigenspace dimension were retained, so

\[
 \operatorname{ch}_W(\tau)=\operatorname{ch}_V(\tau).
 \tag{12}
\]

It is simple: a proper ideal has zero grade-zero part; its Hermitian orthogonal complement is an ideal containing the vacuum and thus is all of \(W\). Positive definiteness then forces the original ideal to be zero. \(\square\)

This proposition alone does not show that \(W\) is strongly generated by the original low-weight spaces, \(C_2\)-cofinite, or rational. Rank can decrease in an orbit closure, so finite generation of \(V\) cannot simply be passed to \(W\). The next package addresses precisely this issue.

## Finite witness

Fix \(d\geq2\) such that the positive-weight space

\[
 E=\bigoplus_{1\leq h\leq d}V_h
 \tag{13}
\]

strongly generates \(V\). Such a \(d\) exists by \(C_2\)-cofiniteness. The vacuum is kept separately; \(\omega\in E\).

A negative word means an expression

\[
 e^1_{(-m_1)}\cdots e^\ell_{(-m_\ell)}\mathbf1,
 \qquad e^i\in E,\quad m_i\geq1,
 \tag{14}
\]

with prescribed input grades. Its evaluation is linear on the tensor product of the relevant \(E_h=V_h\) and polynomial in the mode tensors and vacuum. Empty words are allowed. Every space of words used below is a finite direct sum of such source tensor products.

No basis vector of \(E\) is added as a fixed marked state. Instead, the witnesses are multilinear maps with \(E_h\) slots. Their coefficients are allowed to transform under (3), so the identities remain equivariant.

### Singular OPE witness

For \(1\leq a,b\leq d\) and \(k\geq0\), the output of \(u_{(k)}v\), with \(u\in E_a,v\in E_b\), has weight \(a+b-k-1\). Only finitely many such maps can be nonzero. Strong generation supplies a finite word source \(P_{abk}\), an evaluation map, and a linear lifting

\[
 R^{\mathrm{OPE}}_{abk}:E_a\otimes E_b\longrightarrow P_{abk}
 \tag{15}
\]

such that

\[
 \operatorname{ev}_{abk}R^{\mathrm{OPE}}_{abk}
 =\mu_{ab}^{a+b-k-1}.
 \tag{16}
\]

One obtains these maps by choosing word expressions for a basis of each finite-dimensional image and extending linearly. Choose the words homogeneous of the indicated output weight. Every map in (15) is a finite collection of ordinary tensors between the \(E_h\)'s.

An elementary strong-generation criterion will be used: if a positive-weight generating space has all its nonnegative pair products in its negative-word span, then that span is a vertex subalgebra. To see this, filter words by the sum of the conformal weights of their generator letters, giving derivatives filtration degree zero. A singular product of two generators is a sum of negative words of strictly smaller filtration degree than the sum of the two input degrees. The noncommutative Wick identity and the iterate identity then prove, by induction on total filtration degree, that singular products of arbitrary negative words lower degree and negative products preserve the degree bound. Thus the span is closed under every mode. This argument only requires the identities (16), together with the ambient VOA identities.

Consequently, when (16) survives in \(W\), the vertex subalgebra \(U\subseteq W\) generated by the real copy of \(E\) is strongly generated by that copy.

### \(C_2\) witness

The finite-dimensional graded commutative algebra \(R(V)=V/C_2(V)\) has degree-zero part \(\mathbb C\). Its positive-degree ideal is nilpotent. Choose \(K\) so that its \(K\)-th power is zero. Then the multilinear map

\[
 F_K:E^{\otimes K}\longrightarrow V,\qquad
 F_K(e_1,\ldots,e_K)
 =(e_1)_{(-1)}\cdots(e_K)_{(-1)}\mathbf1
 \tag{17}
\]

has image in \(C_2(V)\).

The image lies in weights at most \(Kd\). Each of its basis vectors is a finite sum of \(u_{(-2)}v\), with \(u,v\) expressible by negative words in \(E\). Choose finitely many such word pairs. This gives a finite word-pair source \(P_C\), a polynomial evaluation

\[
 \operatorname{ev}_C:P_C\longrightarrow V,\qquad
 p\otimes q\longmapsto
 \operatorname{ev}(p)_{(-2)}\operatorname{ev}(q),
 \tag{18}
\]

and a linear lifting

\[
 R^C:E^{\otimes K}\longrightarrow P_C,
 \qquad
 \operatorname{ev}_C R^C=F_K.
 \tag{19}
\]

Split source and target into their finitely many grade-labelled tensor products, and add the components of \(R^C\) to the tensor package. Equation (19) is then a finite list of equivariant polynomial identities.

After reconstruction, all the words in (18) lie in \(U\), so (19) puts every \(K\)-fold product of generator classes in \(C_2(U)\). Since \(U\) is strongly generated by \(E\), its commutative algebra \(R(U)\) is generated by those finitely many classes and their degree-\(K\) monomials vanish. Therefore \(R(U)\) is finite-dimensional.

### Zhu witness

Rationality and holomorphy of \(V\) imply

\[
 A(V)\simeq\operatorname{End}(V_0)=\mathbb C.
 \tag{20}
\]

Every positive-weight element of \(E\) acts by zero on \(V_0\), so \(E\subseteq O(V)\). For homogeneous \(a\), write

\[
 a\circ b=\sum_{j\geq0}\binom{\operatorname{wt}(a)}j
 a_{(j-2)}b.
 \tag{21}
\]

Choose finite expressions of a basis of \(E\) as sums of the terms (21), and express their \(a,b\) as homogeneous negative words in \(E\). This produces a finite word-pair source \(P_Z\) and a linear lifting \(R^Z:E\to P_Z\) satisfying

\[
 \operatorname{ev}_Z R^Z=\iota_E,
 \tag{22}
\]

where \(\operatorname{ev}_Z\) evaluates the word pairs using (21), and \(\iota_E:E\hookrightarrow V\) is inclusion.

The circle operation mixes output weights. Split (22) into its finitely many output-grade components, including the components required to be zero. This gives equivariant polynomial identities; the binomial coefficients in (21) are fixed real scalars. No homogeneous presentation of the Zhu algebra is assumed.

After reconstruction, (22) shows that \(E\subseteq O(U)\). Strong generation implies that \(A(U)\) is generated by the classes of \(E\), so all those classes vanish and

\[
 A(U)=\mathbb C.
 \tag{23}
\]

The vacuum class is nonzero because it acts as the identity on \(U_0\).

All three lifting collections exist for every original target \(V\) by finite-dimensional linear algebra and the stated properties of \(V\). Their existence does not imply (RP). These are additional actual tensors, and their contraction values must be included in that hypothesis.

## Holomorphic realization

**Theorem 3.** Let \(V\) be strongly rational and holomorphic with real central charge. Choose a finite collection of lifting tensors (15), (19), and (22). Suppose (RP) holds for every finite package of the mode tensors, vacuum, conformal vector, and this collection. Then there is a strongly rational holomorphic unitary VOA \(W\) with

\[
 \dim W_h=\dim V_h\quad(h\geq0),
 \qquad c_W=c_V.
 \tag{24}
\]

**Proof.** Proposition 2 constructs a unitary \(W\) with the required dimensions and central charge. Let \(U\) be its vertex subalgebra generated by the real space (13). It contains the same vacuum and conformal vector, is stable under conjugation, and inherits the positive invariant form. Thus \(U\) is of CFT type, simple by the orthogonal-complement argument, and self-contragredient.

The finite witness identities survive by Lemma 1. The singular OPE witness makes \(U\) strongly generated by \(E\). The \(C_2\) witness makes \(U\) \(C_2\)-cofinite, and the Zhu witness gives \(A(U)=\mathbb C\).

Apply [McRae, On rationality for \(C_2\)-cofinite vertex operator algebras, arXiv:2108.01898v3, Main Theorem 3 and Corollary 5.19](https://arxiv.org/html/2108.01898v3#S5.SS3): an \(\mathbb N\)-graded simple self-contragredient \(C_2\)-cofinite VOA with semisimple Zhu algebra is rational. Hence \(U\) is strongly rational. Zhu's correspondence and (23) give only one irreducible module, namely \(U\), so \(U\) is holomorphic.

Finally, \(W\) is an ordinary \(U\)-module: the conformal vectors agree, its \(L_0\)-spectrum is nonnegative integral, and its weight spaces are finite-dimensional. Rationality and holomorphy of \(U\) decompose it as a sum of copies of \(U\). Each copy contributes a one-dimensional \(L_0=0\) space, while \(\dim W_0=1\). There is exactly one copy. Since \(U\) already embeds in \(W\), it follows that \(W=U\). This proves all assertions. \(\square\)

This is a character-level replacement theorem. It does not establish an isomorphism from the original \(V\) to \(W\). It also does not claim that the stated positivity premise is weaker than unitarizability of \(V\); no comparison in the reverse direction is needed for the construction.

There is a useful consistency check. If \(V\) already has a positive multiplicative conjugation, choose real bases of its fixed spaces and choose the finite liftings over \(\mathbb R\). The lifting equations have real coefficients and real right sides, so real lifts exist. Then every specified tensor is real, and (RP) follows directly from (5). Thus the augmentation does not exclude already unitary targets through an unavoidable choice of complex lifting coefficients.

## Descent boundary

Three different statements must remain separate.

**Conjugate isomorphism.** Reality of every closed contraction means that \(x_F\) and \(\overline{x_F}\) have the same affine-quotient point for every finite package. Invariant theory then identifies their closed limiting orbits. An actual isomorphism \(V\cong\overline V\) requires an additional orbit or reconstruction argument; quotient reality alone supplies none.

**Real descent.** Suppose an antilinear VOA isomorphism \(\alpha:V\to V\) has been obtained. Put \(a=\alpha^2\in\operatorname{Aut}(V)\) and \(\tau(g)=\alpha g\alpha^{-1}\). Then \(\tau^2=\operatorname{Ad}_a\) and \(\tau(a)=a\). Replacing \(\alpha\) by \(b\alpha\) produces an involution precisely when

\[
 b\,\tau(b)\,a=1.
 \tag{25}
\]

Solving (25) is an additional descent step.

**Positive descent.** Even an involution \(\theta\) solving the multiplicative descent problem gives only an invariant Hermitian form \(B(\theta\cdot,\cdot)\). Positive definiteness is a further requirement. The [component and polar obstruction](finite-conjugation-positivity.md#polar-and-component-boundary) shows why conjugating an indefinite real structure by automorphisms cannot repair its signature.

The general faithfully flat and Galois descent framework for vertex algebras is developed in [Mader–Gannon–Pianzola, Descent Theory for Vertex Algebras, Theorem 4.1 and §4.4](https://arxiv.org/html/2511.02251v1). It classifies forms once the appropriate descent data exist; it does not make (25) solvable or impose positivity for every complex holomorphic VOA.

Theorem 3 avoids the need to solve these three problems for the original \(V\), by constructing another VOA in the same character class. The explicit replacement for those problems is the positivity cone (RP) on the augmented actual tensor functional.

## Sewing target

Closed-surface contraction data are a plausible source of the invariant values (4), but reality of a partition function, bilinear crossing, and positivity of individual traces do not imply (6). The existing [charged reflected crossing](charged-reflected-crossing.md) controls a complex-linear reflection and a symmetric bilinear pairing. Its identities do not compare the multiplication with complex conjugation and survive indefinite real forms. It therefore supplies no proof of (RP).

There are two concrete remaining tasks for this route:

1. Obtain positivity of all the matrices (6) from an actual holomorphic sewing construction.
2. Include the finite lifting coupons in that construction, or replace their role by a proof that strong generation, \(C_2\)-cofiniteness, and holomorphy survive the unaugmented reconstruction.

The auxiliary coupons are chosen actual linear maps, not canonical coefficients of the unmarked partition function. Their treatment is part of the missing input, not an automatic consequence of the orthogonal first fundamental theorem. Failure of (RP) always has a finite witness: one finite tensor package and one polynomial whose Reynolds-averaged square has a negative or nonreal value. No effective uniform bound on that witness is obtained here.

For the stated divisibility problem, (24) would transfer every character coefficient to a unitary holomorphic target of the same central charge. The supplied unitary VOA-to-net theorem could then be applied to \(W\), while the separate symmetry and extension premises of the [net transfer](net-gauging-transfer.md) would still have to be met. The present result supplies a conditional real invariant-theory mechanism and a precise positivity target; neither universal reflection positivity nor the Lin–Pei congruence has been proved.
