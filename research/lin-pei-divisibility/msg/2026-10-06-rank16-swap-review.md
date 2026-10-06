# Rank-sixteen factor exchange

This is the bounded classification check requested for the [rank-72 finite coupling](root-rank72-coupling-next-2026-10-06.md). The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern the calculation, and the Markdown style skill is applied. No lattice or involution inventory is used.

## Result

Let \(P\) be positive definite even unimodular of rank sixteen, and let \(\sigma\) be a lattice involution with fixed rank eight. If \(P^\sigma\) contains no roots, then

\[
\boxed{(P,\sigma)\cong
\bigl(E_8\perp E_8,\ (x,y)\longmapsto(y,x)\bigr).}
\tag{1}
\]

In the application, \(F=2P\) and \(K=2P^\sigma\cong\sqrt8E_8\), so \(P^\sigma\cong\sqrt2E_8\) has minimum four. The hypothesis of (1) therefore holds. The negative lattice is also \(\sqrt2E_8\), represented by the antidiagonal after the conjugacy in (1).

## Underlying lattice

The only positive definite even unimodular lattices of rank sixteen are \(E_8\perp E_8\) and \(D_{16}^{+}\). This is stated and proved in [Chenevier–Lannes, Chapter II, Corollary 3.6, printed page 41](https://arxiv.org/pdf/1409.7616#page=46). Their proof uses the rank-sixteen theta series \(E_4^2\), its 480 roots, and the common Coxeter number thirty to obtain root system \(E_8^2\) or \(D_{16}\), then identifies the unimodular lattice. The cited statement was reopened directly for this review.

## Exclusion of the orthogonal root lattice

Use the usual model

\[
D_{16}=\{z\in\mathbb Z^{16}:\textstyle\sum z_i\in2\mathbb Z\},
\qquad
D_{16}^{+}=D_{16}\cup\bigl((\tfrac12,\ldots,\tfrac12)+D_{16}\bigr).
\]

The added coset has minimum squared norm four. Hence the roots of \(D_{16}^{+}\) are precisely

\[
\{\pm e_i\pm e_j:i\ne j\}.
\tag{2}
\]

Every lattice isometry preserves this root set. Its root automorphisms are signed coordinate permutations, as follows directly from (2). For \(\alpha=e_i+e_j\), the root system perpendicular to \(\alpha\) is

\[
\{\pm(e_i-e_j)\}\perp
\{\pm e_k\pm e_l:k,l\notin\{i,j\},\ k\ne l\}
\cong A_1\perp D_{14}.
\]

Its unique irreducible rank-one component intrinsically identifies the line through \(e_i-e_j\). Thus a root automorphism permutes the two-planes \(\operatorname{span}(e_i,e_j)\). Their nonzero one-dimensional intersections are exactly the coordinate axes. The automorphism therefore permutes those axes and, being orthogonal, is a signed permutation.

For a signed permutation of order two, the underlying coordinate permutation has only one- and two-cycles. A two-cycle necessarily has the form

\[
\sigma e_i=\varepsilon e_j,
\qquad \sigma e_j=\varepsilon e_i,
\qquad\varepsilon\in\{1,-1\},
\]

and fixes the root \(e_i+\varepsilon e_j\). If there are no two-cycles, the isometry is diagonal with signs. Fixed rank eight then gives eight positive coordinate axes, so it fixes a root \(e_i-e_j\) on two of them. In either case a rank-eight fixed lattice contains a root, contrary to the hypothesis. Thus \(P\not\cong D_{16}^{+}\).

## Involution on an exceptional factor

Let \(t\) be an involution of \(E_8\) whose fixed space contains no root. Write its real eigenspaces as \(U_+\perp U_-\). No root hyperplane contains all of \(U_-\): otherwise that root would lie in \(U_-^\perp=U_+\) and would be fixed by \(t\).

There are finitely many root hyperplanes. A generic vector \(v\in U_-\) therefore avoids all of them and lies inside a Weyl chamber. The root automorphism \(-t\) fixes \(v\), hence preserves that chamber and permutes its simple roots. The \(E_8\) Dynkin diagram has no nonidentity automorphism: its unique trivalent vertex has three arms of unequal lengths one, two and four. It follows that \(-t\) fixes every simple root, which span the ambient space. Consequently

\[
\boxed{t=-1.}
\tag{3}
\]

The generic vector is chosen in the negative eigenspace, not the positive eigenspace. This proof uses the elementary chamber description of simple roots and does not use a classification of \(E_8\) involutions.

## Exchange of the two factors

The two irreducible components of the root system of \(E_8\perp E_8\) span its two lattice factors. An isometry must preserve both factors or exchange them.

If \(\sigma\) preserved both factors, each restriction would have no fixed root. Equation (3) would make both restrictions \(-1\), giving fixed rank zero. Thus \(\sigma\) exchanges the factors. It has the form

\[
\sigma(x,y)=(a y,b x),\qquad a,b\in O(E_8).
\]

The involution identity gives \(b=a^{-1}\). Conjugating by the lattice isometry \((x,y)\mapsto(a^{-1}x,y)\) gives the ordinary exchange \((x,y)\mapsto(y,x)\). This proves (1), with fixed and negative lattices

\[
\{(x,x):x\in E_8\}\cong\sqrt2E_8,
\qquad
\{(x,-x):x\in E_8\}\cong\sqrt2E_8.
\]

In particular the induced involution on

\[
P/2P\cong(E_8/2E_8)\perp(E_8/2E_8)
\]

exchanges the two eight-dimensional quadratic summands. This identifies the rank-sixteen side of the actual coupling. It does not assert that an arbitrary finite quadratic isometry on the Niemeier side admits the required global extension.

## Review

The glue_review agent derived the argument, and its independent shadow_check reviewer verified the coordinate-axis reconstruction, the involutive signed-permutation argument, the regular-vector choice in the negative eigenspace, and the final conjugation. Both reviewers obtained the chamber proof of (3). No enumeration or changes to an earlier note were made. Mathematical review: **PASS**.
