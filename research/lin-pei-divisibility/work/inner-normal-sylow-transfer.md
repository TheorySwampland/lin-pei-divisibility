# Inner normal Sylow transfer

Status: proved; the complete author readback and the sole independent complete root review both passed without correction. The note is frozen. The frozen three-group character theorem extends the factor-three conclusion to compact inner groups with a normal Sylow-three subgroup. The corresponding direct comparison with a nonnormal Sylow subgroup has a precise common-algebra obstruction.

## Result

Let \(n\ge1\), \(B=V_{D_{24n}^{+}}\), and let \(G\le\operatorname{Aut}(B)\) be a finite group of compact inner automorphisms. Assume \(U=B^G\) is strongly rational in the [fixed problem's convention](../input/problem.md). This remains an explicit premise for a general nonsolvable group.

First suppose the full \(G\)-anomaly vanishes, fix any coherent trivialization \(t\), and let \(W_G\) be a supplied actual strongly rational holomorphic magnetic orbifold for \(t\). Let \(P\triangleleft G\) be a normal Sylow-three subgroup and let \(W_P\) use the restricted trivialization. Then

\[
\boxed{[G:P]\dim(W_G)_n\equiv\dim(W_P)_n\pmod3.}
\tag{1}
\]

The actual \(W_P\) exists by the [odd-group existence theorem](lattice-odd-group-existence.md). The frozen [three-primary inner character theorem](three-primary-inner-character.md) and (1) imply

\[
\boxed{3\nmid n\quad\Longrightarrow\quad3\mid\dim(W_G)_n.}
\tag{2}
\]

More generally, retain the normal Sylow hypothesis on \(G\), but impose no condition on its full anomaly. Every actual strongly rational holomorphic conformal extension \(W\) of \(B^G\) satisfies (2), with \(W\) in place of \(W_G\). The conclusion includes groups of order prime to three, whose Sylow-three subgroup is trivial.

For odd \(|G|\), the independent [odd-group lattice theorem](lattice-odd-group-cartan.md) also gives \(8\mid\dim W_n\) in both statements. Hence these odd-group cases satisfy the full fixed Lin–Pei target, and have \(24\mid\dim W_n\) when \(3\nmid n\). For even \(G\), only the factor-three conclusion is asserted here.

## Compatible extension algebra

Keep the magnetic hypotheses for (1), and put \(Q=G/P\). Use the given trivialization \(t\) throughout. The actual orbifold category is

\[
\operatorname{Rep}(U)\simeq\mathcal Z(\operatorname{Vec}_G),
\tag{3}
\]

with objects realized as \(G\)-graded spaces with compatible \(G\)-action. The actual electric and magnetic extensions \(B,W_G\) identify its ribbon structure and character normalization with the standard one, by the frozen [finite-group elliptic theorem](finite-group-elliptic-congruence.md#ribbon-normalization). The braiding is \(c(v_g\otimes w)=g\cdot w\otimes v_g\).

In this model consider the three algebras

\[
\mathcal M=\mathbb C[G],\qquad
\mathcal K=\mathbb C[P],\qquad
\mathcal L=\operatorname{Fun}(Q)\otimes\mathbb C[P].
\tag{4}
\]

Group-algebra basis vectors \(e_p\) have degree \(p\); functions have degree one. The action on \(\mathcal M,\mathcal K\) is conjugation, and

\[
g\cdot(\delta_q\otimes e_p)
=\delta_{\bar gq}\otimes e_{gpg^{-1}},\qquad
(\delta_q\otimes e_p)(\delta_r\otimes e_s)
=\delta_{q,r}\delta_q\otimes e_{ps}.
\tag{5}
\]

Normality makes these definitions well defined. No commutativity of \(P\) or \(Q\) is needed: the conjugation in the braiding turns the reversed product into \(e_pe_s\). All three algebras have identity twist. Group averaging supplies their separability splittings, preserving the grading and action. There are injective unital algebra maps

\[
\mathcal K\longrightarrow\mathcal M,\quad e_p\longmapsto e_p,
\qquad
\mathcal K\longrightarrow\mathcal L,\quad
e_p\longmapsto\sum_{q\in Q}\delta_q\otimes e_p.
\tag{6}
\]

The algebra \(\mathcal M\) is the supplied \(W_G\). To identify \(\mathcal L\) with the specified actual \(W_P\), its electric subalgebra \(\operatorname{Fun}(Q)\) is the actual \(B^P\)-extension over \(B^G\), including multiplication. Taking the identity-coset fiber after this electric condensation sends \(\mathcal L\) to \(\mathbb C[P]\). Its multiplication and conjugation action are exactly the magnetic algebra for \(t|_P\). The algebra-map and fiber identifications are the ones proved in the [finite-group common-base theorem](../msg/literature-nonpointed-transfer-gate-2026-10-07.md#residual-magnetic-normalization), using Davydov–Simmons Theorem 2.11 and Remark 2.22. Functoriality of the VOA extension correspondence therefore identifies \(\mathcal L\) with \(W_P\) over \(B^P\). This preserves the coherent phase choice, rather than identifying only the underlying module.

Reconstruct \(\mathcal K\) as an intermediate VOA \(T\) inside the actual \(W_G\), using the first map in (6). The second map embeds the same \(T\) into \(W_P\), and both embeddings agree on \(U\). Its conformal vector belongs to \(U\), and its CFT grading and unique vacuum follow from its inclusion in \(W_G\). It is simple: a nonzero categorical ideal in \(\mathbb C[P]\) contains a nonzero homogeneous vector \(e_p\), whose product with \(e_{p^{-1}}\) is the unit. Actual VOA ideals give such ideals because they are \(U\)-submodules. Finally, \(T\) is a finite conformal extension of strongly rational \(U\); the same CMSY Theorem 4.10 application used in the common-base theorem makes \(T\) strongly rational. Thus

\[
U\subset T\subset W_G,\qquad U\subset T\subset W_P
\tag{7}
\]

are actual strongly rational conformal inclusions.

## Actual quotient action and transfer

Condensation of \(\mathbb C[P]\) gives

\[
\operatorname{Rep}(T)\simeq
\mathcal Z(\operatorname{Vec}_G)_{\mathbb C[P]}^{\mathrm{loc}}
\simeq\mathcal Z(\operatorname{Vec}_Q).
\tag{8}
\]

This is the normal-subgroup construction in Davydov–Simmons Theorem 2.17, with all cochains trivial in the fixed gauge. The quotient associator is therefore trivial. The explicit quotient also verifies it: for a local right \(\mathbb C[P]\)-module identify \(ve_p\) with \(v\); its grading descends to \(G/P\), and locality makes the \(P\)-action trivial on the quotient. Tensor product, braiding, and twist descend to their standard quotient-group formulas. This is the [affine-line transfer construction](affine-line-pointed-transfer.md#the-pointed-common-voa), whose quotient argument does not require either group to be abelian.

Crucially, the same functor sends the actual algebras and maps in (6) to

\[
\overline{\mathcal L}=\operatorname{Fun}(Q),\qquad
\overline{\mathcal M}=\mathbb C[Q].
\tag{9}
\]

The first quotient removes the group algebra in each coset fiber. The second imposes \(e_{gp}=e_g\), with multiplication induced from the quotient group.

Right translations of \(\operatorname{Fun}(Q)\) commute with its left \(Q\)-action and give all its algebra automorphisms in (8). By functoriality of the actual extension correspondence they give a faithful group of VOA automorphisms of \(W_P\), identified with \(Q\) by inversion if necessary. Its invariant algebra is the constant functions, so its actual fixed VOA is \(T\). Modules over this marked electric algebra recover the pointed category \(\operatorname{Vec}_Q\) with trivial associator. The actual crossed-category identification used in the common-base theorem therefore gives zero anomaly for this \(Q\)-action. Equation (9), including its multiplication, identifies the supplied \(W_G\) as its magnetic extension in the same coherent gauge.

These steps establish the actual quotient action and its magnetic normalization, without assuming a sequential gauging theorem. The [finite-group elliptic congruence](finite-group-elliptic-congruence.md#result) applies to \(W_P\), its strongly rational fixed VOA \(T\), and this actual magnetic extension. Since \(3\nmid|Q|\), it gives

\[
|Q|\dim(W_G)_n\equiv\dim(W_P)_n\pmod3,
\]

which is (1). The frozen three-primary theorem proves (2). Every coherent choice \(t\) is covered because the construction started with that choice and used its restriction throughout.

## Arbitrary holomorphic extension

Let \(W\) be an arbitrary actual strongly rational holomorphic conformal extension of \(U=B^G\). The [finite-group classification and common-base theorem](../msg/literature-nonpointed-transfer-gate-2026-10-07.md) supplies a subgroup \(H\le G\), an actual inclusion \(B^H\subset W\), and a coherent trivialization of the restricted anomaly making \(W\) the corresponding magnetic \(H\)-orbifold. It also proves strong rationality of \(B^H\) as a finite extension of \(U\); no new fixed-point rationality assertion is needed.

If \(P\triangleleft G\) is Sylow-three, then

\[
S=H\cap P\triangleleft H,\qquad
H/S\hookrightarrow G/P,
\tag{10}
\]

so \(S\) is a normal Sylow-three subgroup of \(H\). Apply (1) to \(H\), with its actual coherent trivialization. Its comparison multiplier is \([H:S]\), not necessarily \([G:P]\). The \(S\)-orbifold has the factor three by the frozen three-primary theorem, so \(W\) does too when \(3\nmid n\). More generally, this argument applies whenever the subgroup \(H\) selected by a particular extension has a normal Sylow-three subgroup, even if \(G\) does not.

If \(|G|\) is odd, then \(|H|\) is odd. The frozen odd-group lattice theorem applies directly to this actual \(H\)-orbifold of \(B\), proving the additional divisor eight and the numerical scope stated above.

## Nonnormal Sylow obstruction

Return to an anomaly-free \(G\), its supplied \(W_G\), and a Sylow-three subgroup \(P\) that is not assumed normal. Match the coherent trivializations as before. In the same category (3), the Sylow magnetic algebra is \(L(P,1)\). As an ordinary algebra it is

\[
\mathcal L_P=
\prod_{rP\in G/P}\mathbb C[rPr^{-1}],
\tag{11}
\]

with each group element in its own \(G\)-degree and \(G\) transporting the fibers by conjugation. Its unit has the identity vector in every fiber.

Consider any common conformal extension of \(U\) embedding into both \(W_G\) and \(W_P\), with the embeddings agreeing on \(U\). Its image inside \(\mathcal M=\mathbb C[G]\) is a graded \(G\)-stable subalgebra. Every homogeneous component of \(\mathcal M\) is one-dimensional, so this subalgebra is \(\mathbb C[K]\) for a subgroup \(K\le G\). Closure under inverses follows from closure under multiplication in the finite group. Stability under conjugation makes \(K\triangleleft G\).

A unital graded embedding into (11) sends each invertible \(e_k\) to an element invertible in every fiber. The degree-\(k\) component of the \(rP\)-fiber exists only if \(k\in rPr^{-1}\). Therefore

\[
K\subseteq C:=\operatorname{core}_G(P)
=\bigcap_{r\in G}rPr^{-1}.
\tag{12}
\]

Conversely, \(\mathbb C[C]\) embeds into \(\mathbb C[G]\) and diagonally into every fiber of (11), preserving multiplication, grading, action, and unit. It gives an actual common intermediate VOA by the same subalgebra and regularity argument used for (7). Thus \(\mathbb C[C]\) is the largest possible common algebra above this fixed \(U\).

Its categorical dimension is \(|C|\), while each endpoint algebra has dimension \(|G|\). The smallest endpoint extension index obtainable from such a common algebra is consequently

\[
\boxed{[G:C]=[G:P]\,[P:C].}
\tag{13}
\]

This integer is prime to three exactly when \(C=P\), equivalently when \(P\) is normal. In particular one cannot substitute \([G:P]\) for the actual common-base index when \(P\) is nonnormal. The electric-intermediate construction in the frozen finite-group transfer theorem would itself produce a common extension with endpoint index equal to its multiplier; (13) therefore also blocks a direct prime-to-three application of that theorem above this \(U\).

This is an obstruction to the specified direct common-base argument. It neither disproves an arithmetic congruence from another mechanism nor excludes a different common base not containing \(B^G\).

## Induction boundary

The existing [prime-local character induction theorem](finite-group-character-induction.md#prime-local-subgroup-reduction), at prime three, uses subgroups \(H\) with a normal abelian subgroup \(A\), generated by at most two elements, such that

\[
3\nmid|A|,\qquad H/A\text{ is a three-group}.
\tag{14}
\]

Its normal subgroup has order prime to three; the three-group is the quotient. This is the opposite orientation from a normal Sylow-three subgroup. Such a Sylow subgroup need not be normal: \(C_7\rtimes C_3\) with faithful action already has this property. Consequently (14) is not covered automatically by the normal-Sylow theorem, and the frozen induction identity does not by itself extend (2) to all finite compact inner groups.

## Review

The frozen three-primary character theorem and the existing common-base, elliptic congruence, extension, and induction results are used within their proved scopes. No constituent is reopened here. The author read the complete saved note, including all fourteen displays, the actual quotient action and coherent magnetic identification, the arbitrary-extension reduction, and the maximal-common-algebra obstruction. This readback passed. The sole independent complete root review also passed without correction, checking all fourteen displays, the connected separable common algebra, the actual subgroup magnetic algebra and coherent restriction, the quotient category and actual group action, the arbitrary-extension reduction, the core maximality and index, and the character-induction boundary. The note is frozen. No general even-group two-primary conclusion is asserted.
