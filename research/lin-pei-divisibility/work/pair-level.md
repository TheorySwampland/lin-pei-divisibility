# Pair level

This note continues the [paired-fermion criterion](paired-fermion.md). The full [entry](../ENTRY.md), current status, and Markdown skill were read for this continuation. It classifies the weight-one algebra and its affine levels for an arbitrary pair of $U_8=V_{\sqrt2E_8}^+$ blocks with injective support projections. In particular, nonzero pair currents need not supply an affine level one or two. The corresponding classification for pairs involving $U_{16}=V_{\sqrt2D_{16}^+}^+$ remains open here.

## Classification

Let $V=\mathfrak V(L)$ be an actual mixed holomorphic extension of charge $24n$, and assume $L\cap A_i=0$ for every local module space. For two $U_8$ blocks $i,j$, put

\[
T_{ij}=L\cap(A_i\oplus A_j).
\]

Its two projections are injective, so $T_{ij}$ is the graph of a quadratic-space isometry $S\to S'$ between subspaces of $A_8$. Let $R$ be the radical of the polar form on $S$, and set

\[
\dim R=t,\qquad \dim S=2r+t,\qquad d=2^r,\qquad m=2^{5-r-t}.
\tag{1}
\]

Let $W_{ij}$ be the weight-one algebra supported on this pair. The following table gives its complete reductive algebra, and the affine level of each displayed simple factor.

| Restricted quadratic form | Lie algebra $W_{ij}$ | Level |
| --- | --- | --- |
| $q|_R=0$, and $S/R$ has plus type | $\mathfrak{so}_{d}^{\oplus2^t}$ | $m$ on every simple factor |
| $q|_R=0$, and $S/R$ has minus type | $\mathfrak{sp}_{d}^{\oplus2^t}$ | $m/2$ on every simple factor |
| $q|_R\ne0$ | $\mathfrak{gl}_{d}^{\oplus2^{t-1}}$ | $m$ on every $\mathfrak{sl}_{d}$ factor |

The notation $\mathfrak{sp}_{d}$ uses its $d$-dimensional natural representation, so its type is $C_{d/2}$. In the first row, $d=1$ gives zero, $d=2$ is abelian, and $d=4$ is $A_1\oplus A_1$, with the stated level on both factors. In the last row, $d=1$ gives only the indicated abelian algebra. There is no affine-level assertion for an abelian summand.

Every simple factor in the table has level

\[
\boxed{k\in\{1,2,4,8\}.}
\tag{2}
\]

In particular, an anisotropic plane $S$ gives $A_{1,8}$, and a nondegenerate plus-type four-space gives $A_{1,8}^{\oplus2}$. A nondegenerate minus-type four-space gives $C_{2,4}$. Thus neither nonzero pair currents nor nonabelian pair currents alone force the divisor twelve via the affine-level criterion.

In the triangle-free case, the preceding note proves that every $W_{ij}$ is an ideal of $V_1$. The classification itself does not require triangle-freeness: it describes the pair subalgebra with its actual restricted current form even if other pairs connect to it.

Whenever a simple factor in this table has $k\le2$, the [embedded current argument](voa-route.md) gives $12\mid\dim V_n$. This is an additional sufficient condition in a mixed presentation; it does not remove the level-four, level-eight, or abelian alternatives.

## Actual diagonal extension

Witt extension and $\operatorname{Aut}(U_8)=O(A_8,q)$ allow the graph isometry $S\to S'$ to be made the identity by an actual automorphism of one base block. This transports the base-module identification; it does not assume that this one-block automorphism extends to the entire $V$.

The full diagonal extension has an explicit identification

\[
\mathfrak V(\{(a,a):a\in A_8\})\cong V_{D_{16}^{+}},
\tag{3}
\]

by [Lam–Shimakura, Lemma 4.24(2)](https://arxiv.org/html/1010.5303). Its weight-one algebra is $\mathfrak g=\mathfrak{so}_{32}$ at level one. Each nonsingular label $a\in A_8$ contributes one current line $\mathfrak g_a$; singular labels contribute none. There are 496 current lines.

The actual subextension supported on $S$ in (3) and the actual pair subextension inside $V$ are isomorphic by finite simple-current extension uniqueness, with the same base identification and current pairing. The source is [Carnahan, Theorem 2.2.13(4)](https://arxiv.org/html/1408.5215). Consequently the pair problem is precisely the problem of the graded subalgebra

\[
W_S=\bigoplus_{a\in S,\ q(a)=1}\mathfrak g_a
\subset\mathfrak{so}_{32,1}.
\tag{4}
\]

It remains to identify this actual grading, rather than merely postulate a matrix model with the same dimensions.

## Grading reconstruction

Write $A=A_8$ and let $b$ be the polar form of $q$. The dual grading group consists of actual automorphisms $\chi_a$, $a\in A$, acting on $\mathfrak g_v$ by $(-1)^{b(a,v)}$. Every automorphism of $\mathfrak{so}_{32}$ is conjugation by an orthogonal matrix, unique up to scalar $\pm1$. Choose lifts $g_a\in O_{32}(\mathbb C)$, with $g_0=I$.

Because $\chi_a^2=1$ and the $\chi_a$ commute,

\[
g_a^2=(-1)^{q'(a)}I,\qquad
g_ag_b=(-1)^{b'(a,b)}g_bg_a,
\tag{5}
\]

where $q'$ is a quadratic form and $b'$ its polar form. The sign $q'(a)$ is independent of the lift. Each diagonal automorphism $h\otimes h$, $h\in O(A,q)$, has an extension to (3), by uniqueness. Conjugation by these individual lifts shows that $q'$ is constant on each $O(A,q)$ orbit in $A$. No coherent group section is needed or asserted.

For $a\ne0$, counting nonsingular labels in $a^\perp$ gives

\[
\dim\mathfrak g^{\chi_a}=
\begin{cases}
240,&q(a)=0,\\
256,&q(a)=1.
\end{cases}
\tag{6}
\]

If an orthogonal lift has square $-I$, its $\mathrm i$ and $-\mathrm i$ eigenspaces are paired isotropic sixteen-spaces, and its fixed Lie algebra is $\mathfrak{gl}_{16}$, of dimension 256. Thus $q'(a)=0$ for every singular $a$. Orbit invariance leaves only two possibilities: $q'=q$, or $q'$ is identically zero.

Suppose $q'=0$. Then $b'=0$, so the lifts commute and have order two. They may be chosen as an ordinary representation of $A$ on its natural 32-space. Decompose that space into character spaces. The character-zero part of $\mathfrak{so}_{32}\cong\Lambda^2\mathbb C^{32}$ is zero, by the actual module grading, so the 32 characters are distinct. Identify them with $\nu_1,\ldots,\nu_{32}\in A$ using $b$. Every pairwise sum $\nu_s+\nu_t$, $s\ne t$, is a nonzero Lie weight and therefore is nonsingular.

Set $w_s=\nu_s+\nu_1$ for $s=2,\ldots,32$. Then $q(w_s)=1$ and $b(w_s,w_t)=1$ for distinct indices. Their polar Gram matrix is the $31\times31$ matrix with zero diagonal and every off-diagonal entry one. Over $\mathbb F_2$ it has rank 30, which cannot occur for vectors in a ten-dimensional space. This contradiction proves

\[
q'=q,\qquad b'=b.
\tag{7}
\]

Each $g_a$ is an eigenvector for all conjugations $\chi_b$, with character $(-1)^{b(a,b)}$. Nondegeneracy of $b$ makes these 1024 characters distinct. The matrices $g_a$ therefore form a basis of $\operatorname{End}(\mathbb C^{32})$. Orthogonality and (7) give

\[
g_a^{\mathsf T}=g_a^{-1}=(-1)^{q(a)}g_a.
\tag{8}
\]

Hence the actual current line $\mathfrak g_a$, for $q(a)=1$, is precisely $\mathbb Cg_a$. This proves the claimed Pauli-matrix description of the actual VOA current grading, including its transpose operation. It was not deduced solely from the fusion graph.

## Radical decomposition

Let $\mathcal A_S$ be the associative matrix algebra spanned by $g_a$, $a\in S$. Equation (7) identifies its center with the span of the $g_a$ for $a\in R$. If $\dim S=2r+t$, it has $2^t$ simple matrix summands, all isomorphic to $\operatorname{Mat}_d(\mathbb C)$ with $d=2^r$. This follows by splitting off a nondegenerate symplectic complement to $R$ and applying the standard two-generator matrix construction to each symplectic plane.

For every $a\ne0$, choose $b\in A$ with $b(a,b)=1$. Conjugating $g_a$ by $g_b$ changes its sign, so $\operatorname{Tr}_{32}g_a=0$. Therefore each central primitive idempotent of $\mathcal A_S$ has rank $32/2^t$, and the multiplicity of the natural $d$-dimensional module in each summand is

\[
m=\frac{32}{2^t d}=2^{5-r-t}.
\tag{9}
\]

If $q|_R=0$, transpose fixes every central idempotent. Choose a nondegenerate complement $T$ to $R$ in $S$. Its restricted transpose is an orthogonal or symplectic matrix involution according as $q|_T$ has plus or minus type: the number of transpose-skew basis elements is respectively $d(d-1)/2$ or $d(d+1)/2$. Thus the skew subalgebra of each matrix summand is $\mathfrak{so}_d$ or $\mathfrak{sp}_d$, proving the first two rows of the table.

If $q|_R\ne0$, transpose permutes the central characters without a fixed point, pairing each character with its product by $(-1)^{q|_R}$. A transpose-skew element in a paired matrix summand has the form $(X,-X^*)$. Its Lie algebra is $\mathfrak{gl}_d$, and there are $2^{t-1}$ such pairs. This proves the last row.

## Level normalization

The invariant current form on $\mathfrak{so}_{32,1}$ is

\[
\mathcal B(X,Y)=\frac12\operatorname{Tr}_{32}(XY).
\tag{10}
\]

For an orthogonal matrix summand, restriction gives $(m/2)\operatorname{Tr}_d$, whereas the long-root normalized form of $\mathfrak{so}_d$ is $(1/2)\operatorname{Tr}_d$. The level is $m$. This also gives level $m$ on both $A_1$ factors of $\mathfrak{so}_4$.

For a symplectic summand, restriction is again $(m/2)\operatorname{Tr}_d$, while the long-root normalized form of $\mathfrak{sp}_d$ is $\operatorname{Tr}_d$. The level is $m/2$. The ambient orthogonal representation requires its multiplicity space to be symplectic, so $m$ is even; the embedding bounds below give the same conclusion.

For a pair of matrix summands exchanged by transpose, both natural modules contribute to (10), giving $m\operatorname{Tr}_d(XY)$. Its $\mathfrak{sl}_d$ part therefore has level $m$.

Since $S\subset A_8$, one has $r+t\le5$. If $q|_R=0$ and the nondegenerate quotient has minus type, its complement in the plus-type space $R^\perp/R$ must also have minus type, so $r+t\le4$. Nonabelian orthogonal factors require $r\ge2$, symplectic factors require $r\ge1$, and the last row requires $r,t\ge1$ for a simple factor. These inequalities prove (2). They also give the following direct sufficient thresholds for twelve-divisibility from this pair:

* Plus quotient: $r\ge2$ and $r+t\ge4$.
* Minus quotient: $r\ge1$ and $r+t\ge3$.
* Nonsingular radical: $r\ge1$ and $r+t\ge4$.

Below those thresholds, the simple levels can be four or eight. For instance, a two-dimensional anisotropic plane has $r=1,t=0$, giving $m/2=8$.

## Actual level-eight example

The exceptions occur inside an actual holomorphic extension with no local vectors and no matching-label triangles; they are not merely possible matrix subalgebras.

Take six $U_8$ blocks and the complete graph on their six indices. Choose a perfect matching. In each local ten-space, decompose the quadratic form into five mutually orthogonal nonsingular planes, one for each incident edge: use a hyperbolic plane for its matching edge, and anisotropic planes for the other four edges. The sum of four minus-type planes and one plus-type plane has plus type, so it is isometric to the actual $A_8$.

For each edge, identify the two corresponding planes isometrically and put their diagonal graph into $L$. The fifteen graph planes have mutually disjoint local summands, giving a totally singular space of dimension 30 inside the sixty-dimensional ambient space. Thus $L$ is maximal. It has zero intersection with every local $A_i$ and projects onto every $A_i$.

The support on a fixed pair is exactly its graph plane. Different pair domains at a common block intersect in zero, so no local label belongs to two pair sectors and no matching-label triangle exists. The twelve nonmatching edges contribute $A_{1,8}$; the three matching edges contribute one-dimensional abelian algebras. Therefore the actual charge-48 holomorphic extension has

\[
\boxed{V_1\cong A_{1,8}^{\oplus12}\oplus\mathbb C^3.}
\tag{11}
\]

For an odd-$n$ example, tensor this VOA with a current-free charge-24 extension of $U_8^3$. One explicit module construction writes each $A_8=X\oplus Y$ with $X,Y$ complementary totally singular five-spaces, and uses

\[
L_0=\{(x_1+y,\ x_2+y,\ x_1+x_2+y):x_1,x_2\in X,\ y\in Y\}.
\tag{12}
\]

It is maximal totally singular with no local vectors. Any pair-supported vector has $y=0$ and hence singular local labels, so it supplies no weight-one current. The resulting charge-72 extension of $U_8^9$ retains exactly (11), zero local intersections, full projections, and no matching-label triangles.

These examples satisfy Lin–Pei by the previously proved pure-$U_8$ theorem. Their purpose is to refute the proposed reduction from nonzero pair currents to affine levels at most two. They do not refute divisibility itself.

## Verification and scope

The companion [pair_level_check.py](pair_level_check.py) checks the finite quadratic counts used in (6), the Pauli transpose and commutator laws, an explicit $A_{1,8}$ coroot and its trace form, and the exact geometry and weight-one count of (11)–(12). The proof of the actual grading identification is the argument (3)–(8); matrix agreement alone would not establish it.

The independent reviewer `/root/literature/normal_form_check` passed the complete note and companion script after reopening the primary diagonal-extension and uniqueness sources. The audit checked the actual grading reconstruction, all radical cases, normalized affine levels, and both holomorphic examples. A fresh reconstruction check by `/root/literature/normal_form_check/rank120_review` also passed. The only requested clarification was to state that uniqueness gives individual lifts of diagonal base automorphisms, without claiming a coherent group section; the argument above now makes this explicit. The author and reviewer each ran

```sh
uv run research/lin-pei-divisibility/work/pair_level_check.py
```

All three checks passed. Pairs involving $U_{16}$ are not classified by this table. The full orthogonal group of $A_{16}$ is not the local VOA automorphism group, and its nonsingular labels have two different lowest weights. Thus neither the Witt conjugation into the full diagonal graph nor the all-nonsingular-current grading can be carried over without an additional argument.
