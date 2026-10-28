# An integral vector-bundle \(q\)-expansion principle

Let \(R\) be a characteristic-zero DVR, with fraction field \(K\), residue field \(k\), and uniformizer \(\pi\). Residue characteristics two and three are allowed. Put

\[
X=\overline{\mathcal M}_{1,1,R},
\]

the stack of stable pointed genus-one curves, equivalently generalized elliptic curves whose geometric fibers are smooth or \(1\)-gons.

**Theorem.** Let \(\mathcal E\) be a finite locally free sheaf on \(X\), and let
\(s_K\in H^0(X_K,\mathcal E_K)\). If its Tate \(q\)-expansion is integral in the pullback of \(\mathcal E\) over \(R[[q]]\), then there is a unique
\[
s\in H^0(X,\mathcal E)
\]
restricting to \(s_K\).

The assertion concerns an already specified integral vector bundle and an actual generic global section. It applies to a primal map of vector bundles by taking a Hom bundle. It does not assert that a dual VOA lattice has the required integral Tate expansion.

The proof below is an author derivation from standard geometry of the compactified elliptic stack, awaiting independent review.

## Geometry at two and three

Brian Conrad’s [*Arithmetic moduli of generalized elliptic curves*](https://math.stanford.edu/~conrad/papers/kmpaper.pdf), Theorem 4.2.1(1) and its discussion on pp. 35–36, gives geometric connectedness of the fibers and recalls that the level-one stack \(\mathscr M_1\) is smooth over \(\mathbb Z\). Thus its geometric fibers are smooth connected curves and hence are geometrically integral. After base change to the regular ring \(R\), \(X\) is regular, in particular normal.

The same paper’s Lemma 3.3.5 identifies the \(1\)-gon Tate curve with the universal formal deformation of the standard \(1\)-gon. Its Theorem 4.3.7, specialized to level one, supplies the compatible degree-two finite flat covers of all infinitesimal cusp neighborhoods. These statements include residue characteristic two.

Thus pullback to the Tate formal germ detects whether a section of a vector bundle on \(X_k\) vanishes near the cusp. A section vanishing there vanishes everywhere on \(X_k\): a vector bundle is torsion-free on the integral special fiber, and a nonempty open neighborhood of the cusp is dense. Equivalently, the generic point of the Tate formal germ is dominant on \(X_k\).

The possible wild stabilizer at the cusp causes no denominator in this argument. Pullback along a faithfully flat formal cover is faithful; no averaging over the stabilizer and no division by its order are used.

## Denominator-removal proof

First, some power of \(\pi\) clears the denominator of \(s_K\) globally. This does not require a cohomological base-change assertion. Choose a finite union of affine schemes giving an étale surjective atlas \(U\to X\). On each affine component, a section of the finite locally free pullback of \(\mathcal E\) over the localization at \(\pi\) has a bounded denominator. A common power \(\pi^N\) therefore extends \(\pi^Ns_K\) over \(U\). The extensions agree on the overlap: they agree generically, and the overlap is \(R\)-flat, so a section of its pulled-back vector bundle killed by a power of \(\pi\) is zero. They descend to a section of \(\mathcal E\) on \(X\).

Choose the least \(N\ge0\) such that

\[
t=\pi^Ns_K\in H^0(X,\mathcal E).
\tag{1}
\]

Suppose \(N>0\). The assumed integral Tate expansion of \(s_K\) implies that the Tate expansion of \(t\) is divisible by \(\pi\). Hence the reduction

\[
\bar t\in H^0(X_k,\mathcal E_k)
\]

has zero Tate expansion. The geometric fact above gives \(\bar t=0\).

Since \(X\) and \(\mathcal E\) are \(R\)-flat, the sequence

\[
0\longrightarrow\mathcal E
\xrightarrow{\ \pi\ }\mathcal E
\longrightarrow\mathcal E_k
\longrightarrow0
\tag{2}
\]

is exact. Its left-exact sequence on global sections identifies the kernel of reduction with \(\pi H^0(X,\mathcal E)\). Thus \(t=\pi t_1\) for a global integral section \(t_1\). Then \(t_1\) extends \(\pi^{N-1}s_K\), contradicting minimality of \(N\). Therefore \(N=0\).

Uniqueness follows from \(R\)-flatness: the difference of two extensions vanishes after inverting \(\pi\), hence is zero.

The argument also proves injectivity of the Tate expansion on global sections over \(k\), and the saturation statement

\[
H^0(X,\mathcal E)
=
H^0(X_K,\mathcal E_K)
\cap H^0(\operatorname{Spec}R[[q]],\mathcal E_{\mathrm{Tate}})
\tag{3}
\]

inside the generic Tate module. Integrality is measured in the actual pulled-back integral bundle. It is independent of an integral frame; a frame containing a factor \(1/p\) cannot be substituted.

The algebraic generic pullback naturally lies over \(R[[q]][1/\pi]\), which maps into \(K[[q]]\). The proof does not identify those two rings. Formula (1) supplies the required bounded denominator for the actual generic section.

## Application to a primal map

Suppose \(\mathcal W_H\) is the finite locally free integral state bundle associated to the integral coordinate action on the finite weight filtration \(S_{\le H}\). Let \(\lambda\) be the Hodge line. An actual generic map

\[
\sigma_K:\mathcal W_{H,K}\longrightarrow\lambda_K^{12n}
\tag{4}
\]

is a global section of the finite locally free sheaf

\[
\mathcal E=\mathcal W_H^\vee\otimes\lambda^{12n}.
\]

If the Tate expansion of (4) sends the integral Tate state bundle into \(R[[q]]\) in the standard integral Hodge trivialization, then the theorem gives a unique extension

\[
\boxed{
\sigma:\mathcal W_H\longrightarrow\lambda^{12n}.
}
\tag{5}
\]

This is exactly the form of the result needed when the generic map has already been constructed from conformal blocks and its Tate coefficients are actual traces of integral primal mode operators. Multiplication by
\[
\prod_{m\ge1}(1-q^m)^{24n}\in R[[q]]^\times
\]
preserves integrality. Verifying that these are the coefficients of the actual map (4), in the specified integral state frame, remains part of that map’s construction.

For compatible generic maps as \(H\) grows, uniqueness makes their integral extensions compatible. This yields an integral map on the filtered union once the compatible generic maps and their integral Tate expansions have been supplied.

There is no assertion here that the value at a fractionally enlarged source such as \(\omega/12\) is integral. Replacing \(\mathcal W_H\) by a larger bundle changes the Tate integrality hypothesis; the argument does not supply it.

## Optional level-cover formulation

A level cover is unnecessary for the proof. If one uses a full level \(\ell\ge3\) with \(\ell\) prime to the residue characteristic, take account of every geometric connected component. After specifying the Weil pairing and adjoining the required \(\ell\)-th roots of unity, the corresponding modular curve has smooth geometrically connected, hence integral, fibers. One cusp on each component suffices for the same denominator argument; checking all cusps is a sufficient uniform condition.

For a section pulled back from \(X\), integrality at these cusps follows by pulling back the integral Tate expansion. The cusp parameters replace \(q\) by a unit times a power of a local Tate parameter, with the associated integral pullback frame. They do not introduce a new denominator.

Descent from the full level cover is faithfully flat descent. The degree of the cover can be divisible by two or three even though \(\ell\) is prime to those primes, so dividing by the cover degree or averaging a section is not justified and is not needed.
