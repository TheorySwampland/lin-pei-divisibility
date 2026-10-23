# Vacuum positivity for finite group double extensions

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full for this continuation. The result below removes the zero-weight-support condition from every connected étale extension over a conformal base whose ribbon category is a twisted finite-group double. It uses the accepted isotropic-extension theorem to obtain strict cyclic positivity, then constructs a new actual holomorphic extension with finite-group symmetry. This applies to nonpointed categories and does not assume VOA unitarity. The general nonpointed extension problem and the Lin–Pei proposition remain unresolved. These are author derivations, not a separately reviewed theorem claim.

## Finite symmetry lemma

Let \(U\) be strongly rational and of CFT type. Suppose \(A\supset U\) is a simple conformal VOA extension with nonnegative integral grading, and a finite group \(G\) acts on \(A\) by VOA automorphisms with \(A^G=U\). Then \(A_0=\mathbb C\mathbf1\).

Indeed, averaging onto \(U_0\) gives a functional

\[
\lambda:A_0\longrightarrow\mathbb C,
\qquad \lambda(\mathbf1)=1,
\qquad \lambda(L_1A_1)=0.
\tag{1}
\]

The last assertion follows because averaging commutes with \(L_1\) and \(L_1U_1=0\). The invariant-form correspondence gives an invariant bilinear form \(B\) with \(B(\mathbf1,\mathbf1)=1\); simplicity makes it nondegenerate. Weight orthogonality and invariance imply

\[
B(a,b)=\lambda(a_{-1}b),\qquad a,b\in A_0,
\tag{2}
\]

and this form is nondegenerate on \(A_0\). The ordinary algebra \((A_0,{}_{-1})\) is finite-dimensional, commutative and associative. Its nilradical \(R\) is \(G\)-stable. Since \(R^G\subset U_0\) and \(R\) contains no unit, \(R^G=0\), hence \(\lambda(R)=0\). Thus \(B(R,A_0)=\lambda(RA_0)=0\) and \(R=0\).

A nontrivial idempotent \(e\in A_0\) would split \(A\). To see this directly, weight-zero states have no nonnegative products with each other, so their generated vertex subalgebra is a commutative differential algebra. Differentiating \(e^2=e\) gives \((2e-1)Te=0\), whence \(Te=0\). The constant field \(Y(e,z)\) is central, and its idempotent action gives a proper ideal decomposition. Simplicity excludes this. Therefore the semisimple algebra \(A_0\) is \(\mathbb C\).

This is the inherited pointed-extension argument with its actual needed hypothesis isolated: a finite automorphism group with fixed algebra \(U\). The group need not be abelian, and the \(U\)-module branching need not be multiplicity free.

## Strict positivity for a pointed base

Let \(U\) be a strongly rational CFT-type conformal subalgebra of a strongly rational holomorphic CFT-type VOA \(V\), and suppose \(\operatorname{Rep}(U)\) is pointed. Then

\[
h_M>0\quad\text{for every irreducible }M\not\cong U.
\tag{3}
\]

The [conformal-base theorem](nonunitary-extension.md#conformal-subalgebra-theorem) gives \(h_M\ge0\) and positive canonical categorical dimensions. Pointed simple dimensions are consequently one, and the ribbon category has its standard metric form \((D,q)\), with conformal twist \(e^{2\pi iq(x)}\).

Suppose that a nonvacuum label \(x\) has \(h_x=0\). Then \(q(x)=0\), so its cyclic subgroup \(H=\langle x\rangle\) is isotropic, since \(q(kx)=k^2q(x)\). The inherited [actual isotropic-extension theorem](../../lin-pei-divisibility/work/pointed-extension-prime-transfer.md#actual-isotropic-extension) constructs

\[
A_H=\bigoplus_{a\in H}U_a
\tag{4}
\]

as a simple nonnegative extension, with grading-character group \(\widehat H\) and fixed VOA \(U\). The preceding lemma gives \((A_H)_0=\mathbb C\mathbf1\). But \((U_x)_0\ne0\) supplies an additional direct summand of weight zero, a contradiction.

This deduction uses the accepted extension construction, rather than assuming a strict-positivity hypothesis in a cyclic orbifold theorem.

## Cyclic twisted module consequence

For every strongly rational holomorphic CFT-type \(V\) and every nonidentity finite-order automorphism \(g\),

\[
\rho(V(g))>0.
\tag{5}
\]

Here \(V(g)\) is the unique irreducible \(g\)-twisted module. The cyclic fixed-point theorem makes \(U=V^{\langle g\rangle}\) strongly rational. Its irreducible modules are all simple currents; this assertion does not require strict positivity, as explicitly recorded in [Möller, arXiv:1803.03702v1, §5](https://arxiv.org/html/1803.03702). Thus (3) applies to \(U\).

Every irreducible \(U\)-constituent of \(V(g)\) differs from the vacuum \(U\): twisted sectors for distinct elements of a cyclic group give inequivalent fixed-point constituents. This is the disjointness assertion of [Dong–Ren–Xu, arXiv:1507.03306v2, Theorem 3.2](https://arxiv.org/html/1507.03306v2). Consequently all its constituents have positive lowest weight, giving (5).

Equation (5) is the assertion posed as Conjecture 1.1 in the cited 2018 paper. That paper's Theorem 1.4 gives only nonnegativity. The strict statement here is a new consequence of the inherited actual isotropic-extension result and finite symmetry lemma, not a claim that the cited paper already proves it. It does not imply Lin–Pei divisibility.

More generally, if a finite group \(G\) acts on such a \(V\) and \(V^G\) is strongly rational, then \(V^G\) satisfies strict positivity. Every irreducible \(V^G\)-module occurs in a twisted \(V\)-module by Dong–Ren–Xu Theorem 3.3; Remark 3.4 removes their positivity assumption from that statement. Equation (5) handles nonidentity twisted sectors, and CFT type handles the nonvacuum constituents of the untwisted sector. No solvability assumption is needed once strong rationality of the full fixed algebra is supplied.

## Actual electric extension

Suppose now that \(U\) is a strongly rational CFT-type conformal base inside a target \(V\), with a ribbon equivalence

\[
\operatorname{Rep}(U)\simeq\mathcal Z(\operatorname{Vec}_G^\omega)
\tag{6}
\]

for a finite group \(G\) and a normalized three-cocycle \(\omega\). The right side has its canonical positive spherical structure. The electric Tannakian subcategory \(\operatorname{Rep}(G)\) contains the regular commutative algebra \(F=\operatorname{Fun}(G)\), with

\[
\dim F=|G|,
\qquad \operatorname{FPdim}\mathcal Z(\operatorname{Vec}_G^\omega)=|G|^2.
\tag{7}
\]

It is connected étale, has trivial twist and is Lagrangian. Right translations are algebra automorphisms commuting with the left regular \(G\)-action, and their fixed subobject in \(F\) is the tensor unit. These statements are intrinsic to the electric subcategory; they do not require \(G\) to be abelian or \(\omega\) to vanish.

Transport \(F\) to \(\operatorname{Rep}(U)\). The algebraic extension correspondence produces a conformal VOA \(W\supset U\). It is simple: separability makes the module category semisimple and

\[
\operatorname{End}_{F}(F)\cong\operatorname{Hom}(\mathbf1,F)=\mathbb C,
\]

so the regular algebra module is simple, and any VOA ideal would be an algebra submodule. Nonnegativity of every irreducible \(U\)-module, supplied by the conformal-base theorem, gives \(W_m=0\) for \(m<0\); trivial twist gives integer weights.

Right translations reconstruct to actual faithful VOA automorphisms of \(W\), with

\[
W^G=U.
\tag{8}
\]

The finite symmetry lemma gives CFT type. [Creutzig–McRae–Shimizu–Yadav, arXiv:2409.14618v2, Theorem 4.10](https://arxiv.org/pdf/2409.14618v2#page=47) then supplies rationality, self-contragredience and cofiniteness. Its broader convention does not replace the separate CFT-type argument above. The Lagrangian property gives a trivial local-module category, hence holomorphicity.

The categorical construction is the canonical Tannakian algebra in a center; see [Davydov–Müger–Nikshych–Ostrik, arXiv:1009.2117v2, §3–§4](https://arxiv.org/html/1009.2117v2). Reconstruction, including algebra morphisms, uses [Huang–Kirillov–Lepowsky, arXiv:1406.3420v1, Theorem 3.2 and Remark 3.3](https://arxiv.org/html/1406.3420). The extension and local-module category are identified by the corresponding algebra-object module equivalence, as used in the proof of CMSY Theorem 4.10.

## Removal of the zero-weight condition

Apply the preceding finite-orbifold consequence to (8). It proves that \(U\) satisfies strict positivity. Therefore **every connected étale trivial-twist algebra in \(\operatorname{Rep}(U)\) reconstructs to an actual strongly rational CFT-type extension**: its vacuum multiplicity is one by connectedness, and all nonvacuum constituents have positive weight. A Lagrangian algebra gives a holomorphic endpoint.

In particular, the zero-weight-support condition in the [previous nonpointed qualification](holomorphic-structural-route.md#nonpointed-extension-qualification) is automatic whenever the entire base category is a finite-group double. This includes paired categories \(\mathcal C^{\boxtimes m}\boxtimes(\mathcal C^{\mathrm{rev}})^{\boxtimes m}\) when that category has a specified equivalence (6). The [rectangular elliptic relation](structural-transfer.md) then applies to all its paired endpoints without VOA unitarity, retaining its integral modular-lattice hypothesis.

This constructs endpoints over an actual given base; it does not construct such a base for every target or prove divisibility transfer across arbitrary nonpointed extensions.

## General boundary

For a general connected étale extension \(A\), the normalized \(U\)-module projection \(E:A\to U\) gives the functional and form in (1)–(2). The condition \(E(\operatorname{rad}A_0)=0\) would again prove CFT type. An actual finite symmetry action supplies it by averaging, as above.

Categorical separability alone supplies a splitting into \(A\boxtimes_U A\), not into \(A_0\otimes A_0\). Taking weight-zero spaces has not been shown to preserve that splitting as an ordinary separability datum. Likewise, an abstract weak-Hopf presentation of the fusion category does not by itself act on the physical algebra \((A_0,{}_{-1})\). Extending the theorem beyond (6) requires such a compatible action or a different proof of radical annihilation. No universal implication from pseudounitarity to CFT type or VOA unitarity is asserted.
