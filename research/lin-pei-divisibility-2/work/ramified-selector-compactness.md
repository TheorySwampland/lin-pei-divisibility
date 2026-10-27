# Ramified selector compactness

Research date: 2026-10-27, continuing from clean commit `de5b177`. The [entry](../ENTRY.md) and current next step were reread. Normalized model selection over a fixed finite list of coefficient extensions is compact. Over a complete \(p\)-adic local field, a bound on the **total extension degree** therefore gives attained normalized index and conductor optima. This is a statement about full actual vertex orders, with every mode and supplied coordinate operation retained.

There is an actual failure when the extension degree is unbounded. An irrational rounded lattice order, supplied as the entire fixed hull, has normalized optimum conductor \(1/e\) after ramification \(e\). Its normalized grade indices improve strictly as \(e\) grows. No finite extension attains their perfect limiting profile or conductor zero. The fixed hull in this example is **not a finite seed hull**: every finite subset instead admits a self-dual cofinite containing model after one finite ramification. Thus the example locates the missing compactness input but does not obstruct the revised finite-hull model-construction problem.

## Normalized comparison

Let \(R\) be a characteristic-zero DVR with fraction field \(F\), uniformizer \(\pi\), and finite residue field. Fix an actual normalized fully coordinate-stable vertex order \(H\subset V_F\), with finite free conformal grades and the original conformal vector. It may be a finite seed hull, but that is not needed for the bounded-extension theorem.

For a finite extension DVR \(S/R\), put

\[
e_S=v_S(\pi),
\qquad H_S=S\otimes_R H.
\tag{1}
\]

For an actual normalized coordinate order \(A\supseteq H_S\), use the base-normalized quantities

\[
J_h(S,A)
=\frac{1}{e_S}\operatorname{length}_S(A_h/(H_S)_h),
\qquad
\Delta_h(S,A)=\frac{\delta_h(A)}{e_S},
\qquad
\Delta(S,A)=\sup_h\Delta_h(S,A),
\tag{2}
\]

where \(\delta_h(A)\) is the largest Smith exponent of the original invariant form in that grade. Write

\[
d_h=\operatorname{length}_R(H_h^\#/H_h).
\tag{3}
\]

The vacuum-pairing bound gives \(H_S\subseteq A\subseteq H_S^\#\). The determinant-index identity is

\[
\boxed{
\frac{1}{e_S}v_S\det\operatorname{Gram}(A_h)
=d_h-2J_h(S,A),
\qquad 0\le J_h(S,A)\le\frac{d_h}{2}.
}
\tag{4}
\]

Further scalar extension multiplies the lengths and Smith exponents by its ramification index, so the quantities in (2) do not change for the scalar extension of the same order. Reoptimization can change them. The residue degree is not an additional divisor in (2): length is measured over the new DVR, and its uniformizer valuation restricts to \(e_Sv_R\) on \(F\).

## A finite extension list

Supply a finite nonempty list \(S_1,\ldots,S_t\) of finite extension DVRs with finite residue fields. For each \(i\), let \(\mathcal O_{S_i}(H_{S_i})\) be the full actual order space above \(H_{S_i}\). The [fixed-DVR compactness theorem](global-grade-index-selector.md#fixed-actual-order-space) makes each such space compact: its finite-grade lattices lie in a finite interval between \((H_{S_i})_h\) and \((H_{S_i})_h^\#\), and every actual mode and coordinate closure condition is closed.

Consequently the finite disjoint union

\[
X_{\mathcal E}
=\coprod_{i=1}^t\mathcal O_{S_i}(H_{S_i})
\tag{5}
\]

is nonempty and compact. Each \(J_h\) in (2) is continuous and has a finite image on (5). Successively maximizing these functions and intersecting the resulting nested compact sets proves

\[
\boxed{
\text{The lexicographically greatest complete normalized index profile on }X_{\mathcal E}
\text{ is attained by an actual order over one }S_i.
}
\tag{6}
\]

No common overfield or descent of a lattice from one list member to another is needed. The disjoint union keeps each actual coefficient ring and its actual operations.

The normalized conductor also has an exact finite-horizon formula. Define

\[
c_b^{\mathcal E}
=\min_{(S_i,A)\in X_{\mathcal E}}
\max_{h\le b}\Delta_h(S_i,A),
\qquad
c^{\mathcal E}=\sup_b c_b^{\mathcal E}.
\tag{7}
\]

Every finite-horizon minimum exists. If \(c^{\mathcal E}<\infty\), the sets imposing \(\Delta_h\le c^{\mathcal E}\) for \(h\le b\) are nonempty, closed and nested in (5). Their intersection contains an actual order with global normalized conductor at most \(c^{\mathcal E}\). Every global conductor bounds all the numbers in (7), giving

\[
\boxed{
\min_{(S_i,A)\in X_{\mathcal E}}\Delta(S_i,A)
=\sup_b\min_{(S_i,A)\in X_{\mathcal E}}
\max_{h\le b}\Delta_h(S_i,A).
}
\tag{8}
\]

If the right side is infinite, every competitor has infinite conductor. The extended minimum is still attained. Within any finite attained conductor cap, the same compact argument then gives an attained greatest complete normalized index profile.

For a finite list the possible finite global conductors lie in a fixed discrete rational grid: one can use \(M^{-1}\mathbb Z_{\ge0}\), where \(M\) is the least common multiple of the \(e_{S_i}\). Compactness in (8), rather than this grid alone, supplies one order satisfying every grade condition.

## Bounded total degree

Now let \(R\) be the ring of integers of a finite extension \(F/\mathbb Q_p\). For a fixed integer \(D\ge1\), there are only finitely many \(F\)-isomorphism classes of finite extensions \(E/F\) with \([E:F]\le D\). This standard local-field finiteness is stated and used constructively in Pauli–Roblot, [*On the computation of all extensions of a p-adic field of a given degree*, abstract and §1](https://mat112.uncg.edu/pauli/publications/all_ext_padic.pdf).

Choose one representative ring of integers from each class. An \(F\)-isomorphism transports the scalar-extended VOA, its fixed hull, every actual operation, and the quantities (2). Thus the list theorem applies to all extensions of degree at most \(D\):

\[
\boxed{
[E:F]\le D
\quad\Longrightarrow\quad
\text{attained normalized global index and minimum-conductor selection.}
}
\tag{9}
\]

This is a total-degree bound. Bounding ramification alone leaves the residue degree unbounded and does not give the finite list used in this proof. No assertion of attainment under that weaker bound is made.

The finite-list theorem itself does not require completeness. The bounded-degree reduction in this section is stated for a complete local field \(F/\mathbb Q_p\). For a general noncomplete DVR, no finiteness assertion about all extension rings of bounded degree is being substituted for the local-field theorem. The existing completion correspondence identifies the order spaces after an individual extension ring has been supplied; it does not, by itself, select or descend a varying family of coefficient extensions.

There is a useful finite-horizon consequence. Suppose that, for every \(b\), some full actual order over an extension of degree at most the **same** \(D\) satisfies prescribed closed index or conductor conditions through grade \(b\). Then one actual order over a single extension of degree at most \(D\) satisfies all of them. The competitors for different \(b\) may initially use different fields and different lattices. The uniform degree bound puts them in the one compact space (5).

## An actual unbounded-ramification example

Take \(R=\mathbb Z_p\), and use the scalar extension of the standard rational lattice VOA for

\[
\Lambda=E_8^{\oplus3},
\qquad
L=\bigoplus_{\gamma\in\Lambda}\mathcal M e^\gamma.
\tag{10}
\]

Here \(\mathcal M\) is the standard neutral symmetric-function lattice. The original rational VOA has its actual strongly rational holomorphic complex target. All orders below use its original lattice fields and coordinate operations.

Fix a primitive \(\ell:\Lambda\to\mathbb Z\) and an irrational real number \(\theta\). Supply the entire normalized order

\[
H=A_\theta
=\bigoplus_{\gamma\in\Lambda}
p^{\lceil\theta\ell(\gamma)\rceil}\mathcal M e^\gamma.
\tag{11}
\]

This is the [actual irrational charge order](irrational-charge-maximal-order.md). The real number in (11) only selects integer exponents; it is not a coefficient in the VOA. In this section \(H\) is the whole prescribed hull, not the hull of finitely many seeds.

Let \(S/R\) be any finite extension, with uniformizer \(\varpi\) and ramification index \(e\). Its scalar-extended hull is

\[
H_S
=\bigoplus_{\gamma\in\Lambda}
\varpi^{e\lceil\theta\ell(\gamma)\rceil}\mathcal M_S e^\gamma,
\tag{12}
\]

where units in \(p=\text{unit}\cdot\varpi^e\) do not change the displayed lattices. Define the actual rounded order

\[
A^{(S)}
=\bigoplus_{\gamma\in\Lambda}
\varpi^{\lceil e\theta\ell(\gamma)\rceil}\mathcal M_S e^\gamma.
\tag{13}
\]

The ceiling inequality gives \(H_S\subseteq A^{(S)}\). Charge additivity proves closure under every mode, and the coordinate operations preserve charge, exactly as in the original construction.

In fact (13) is the **largest** normalized coordinate order above (12). Let \(B\) be any such order. Since \(H_S\) already contains \(\mathcal M_S\), the [neutral classification](neutral-fock-order-classification.md) and [additive envelope](charge-envelope-normalization.md#additive-minorant) supply a real additive functional \(\mu\) with

\[
H_S\subseteq B\subseteq
\bigoplus_\gamma\varpi^{\lceil\mu(\gamma)\rceil}\mathcal M_S e^\gamma.
\tag{14}
\]

For every positive integer \(n\), containment at charge \(n\gamma\) gives

\[
n\mu(\gamma)
\le e\lceil n\theta\ell(\gamma)\rceil.
\tag{15}
\]

Divide by \(n\) and let \(n\) grow. Applying the same argument to \(-\gamma\) gives the reverse inequality. Hence

\[
\mu(\gamma)=e\theta\ell(\gamma)
\quad\text{for every }\gamma,
\qquad
\boxed{B\subseteq A^{(S)}.}
\tag{16}
\]

Thus the optimum at each fixed extension is explicit and unrestricted among actual containing orders. Its description uses the infinite family of charge constraints in (11).

## Exact optimum and its unattained limit

For each absolute grade \(h\), let

\[
r_h
=\operatorname{rank}_R
\bigoplus_{\ell(\gamma)\ne0}(L_\gamma)_h.
\tag{17}
\]

This rank is finite and even, since nonzero charges occur in opposite pairs. It is positive in some grade. Irrationality gives

\[
\lceil e\theta\ell(\gamma)\rceil
+\lceil-e\theta\ell(\gamma)\rceil
=1
\quad\text{when }\ell(\gamma)\ne0.
\tag{18}
\]

The corresponding sum is zero when \(\ell(\gamma)=0\). Charge-perfectness of the standard form therefore gives

\[
\begin{aligned}
v_p\det\operatorname{Gram}(H_h)&=r_h,\\
v_S\det\operatorname{Gram}((H_S)_h)&=e r_h,\\
v_S\det\operatorname{Gram}(A^{(S)}_h)&=r_h.
\end{aligned}
\tag{19}
\]

The gradewise Smith exponents of (13) are zero or one, with at least one exponent one somewhere. Thus

\[
\boxed{
J_h(S,A^{(S)})
=\frac{r_h}{2}\left(1-\frac1e\right),
\qquad
\Delta(S,A^{(S)})=\frac1e.
}
\tag{20}
\]

Since (13) contains every competitor, it maximizes every grade index. The conductor cannot increase under an integral overorder, so it also minimizes the global conductor at that extension. In particular every actual competitor over \(S\) has normalized conductor at least \(1/e>0\).

A totally ramified extension of degree \(e\) exists for every positive integer \(e\), for example by adjoining a root of the Eisenstein polynomial \(X^e-p\). Therefore

\[
\boxed{
\inf_{S/R\ \mathrm{finite}}\ \min_{B\supseteq H_S}\Delta(S,B)=0,
\qquad
\text{no finite extension attains this infimum.}
}
\tag{21}
\]

The componentwise supremum of the normalized index profiles is \((r_h/2)_h\), the perfect discriminant bound. It is also unattained. Given any competitor over ramification \(e\), choose \(e'>e\). Formula (20) for the extension of ramification \(e'\) weakly improves its index in every grade and strictly improves a grade with \(r_h>0\). Thus there is no lexicographically greatest normalized complete profile over all finite extensions.

The bounded-degree optima in this example are especially explicit:

\[
\boxed{
\min_{[E:\mathbb Q_p]\le D}\ \min_{B\supseteq H_E}\Delta(E,B)=\frac1D,
\qquad
J_h^{(D)}=\frac{r_h}{2}\left(1-\frac1D\right).
}
\tag{22}
\]

Indeed ramification is at most total degree, and a totally ramified extension of degree \(D\) realizes equality. Hence the attained bounded-degree optima need not stabilize as \(D\) grows. Equations (20)–(22) compare actual orders and their exact Gram data, not a freely chosen numerical sequence.

## What the direct limit loses

Choose compatible roots \(\pi_n^{n!}=p\), with \(\pi_{n+1}^{n+1}=\pi_n\), and put

\[
F_\infty=\bigcup_n\mathbb Q_p(\pi_n),
\qquad
R_\infty=\bigcup_n\mathcal O_{\mathbb Q_p(\pi_n)}.
\tag{23}
\]

Its valuation, normalized by \(v(p)=1\), has value group \(\mathbb Q\). After scalar extension to the next ring, the orders (13) form an increasing chain: \(\lceil m x\rceil\le m\lceil x\rceil\) applies whenever the ramification index is multiplied by \(m\).

For a charge with \(\ell(\gamma)\ne0\), the scalar coefficient ideal in the union is exactly

\[
I_\gamma
=\{a\in F_\infty:v(a)>\theta\ell(\gamma)\}.
\tag{24}
\]

For \(\ell(\gamma)=0\), the ideal is \(R_\infty\). The union still uses the actual fields, has normalized vacuum, and is closed under every individual mode and coordinate coefficient. But (24) is not finitely generated over \(R_\infty\): a finitely generated ideal in a valuation ring is principal, whereas the rational valuations strictly above its irrational boundary have no least element. Thus a grade containing such a charge is not a finite free lattice.

This gives a concrete failure of the compactness conclusion. The limiting object retains the operation identities but leaves the admissible finite-free graded order class. It does not supply an order over a finite extension or repair the nonattainment in (21).

## Every finite part admits finite ramified repair

The infinite prescribed hull is essential. Let \(X\subset H\) be any finite collection of homogeneous actual states, including \(\mathbf1,\omega\) if desired. For every nonzero charge component of every state, let \(c_{x,\gamma}\in\mathbb Z\) be its minimum coefficient valuation in the standard lattice basis. Membership in (11) gives

\[
c_{x,\gamma}\ge\lceil\theta\ell(\gamma)\rceil.
\tag{25}
\]

For \(\ell(\gamma)\ne0\), the inequality \(\theta\ell(\gamma)<c_{x,\gamma}\) is strict. Finitely many such inequalities leave an open interval around \(\theta\). Choose a rational \(a/q\) in that interval. The charge-zero inequalities are unchanged, so

\[
\frac aq\ell(\gamma)\le c_{x,\gamma}
\quad\text{for every component of every }x\in X.
\tag{26}
\]

After adjoining \(\varpi\) with \(\varpi^q=p\), the actual order

\[
C
=\bigoplus_{\gamma\in\Lambda}
\varpi^{a\ell(\gamma)}\mathcal M_S e^\gamma
\tag{27}
\]

contains \(X\), hence its full mode and coordinate hull. Its charge exponent is an additive integer character. The charge scaling is therefore an isomorphism of integral vertex orders from the standard \(L_S\) to \(C\), preserving the vacuum, original conformal vector and supplied coordinates. Thus \(C\) is self-dual and has the [standard finite full \(C_2\)-quotient](primitive-lattice-c2-model.md). This is the explicit character form of the [finite neutral ramified repair](finite-neutral-seed-normalization.md#actual-all-height-repair).

In particular (11) cannot itself be the full hull of finitely many seeds. If it were the hull of \(X\), the containing order (27) would contain \(H_S\), contradicting (16) because an additive self-dual exponent cannot equal the irrational rounded exponent on all charges.

The resulting distinction is precise. A uniform bound on total extension degree gives an attained selector for arbitrary supplied actual hulls. Without that bound, the actual example (11) has no attained normalized optimum. Every finite part of that same example has a finite ramified self-dual cofinite repair. No nonattainment example for the revised finite-seed problem, and no universal degree bound or good-model theorem for general strongly rational holomorphic VOAs, is established here.
