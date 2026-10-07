# A finite-group route beyond the pointed common base

This theorem extends [the pointed transfer theorem](../work/pointed-extension-prime-transfer.md) using a supplied actual finite-group fixed base, without assuming universal orbifold connectivity. Its two VOA identification steps passed author and root whole-proof review. The arithmetic is the frozen [finite-group elliptic theorem](../work/finite-group-elliptic-congruence.md), reused without a new proof or review layer.

## Theorem and value

Let \(G\le\operatorname{Aut}(V)\) be an actual finite group action, with \(V\) strongly rational holomorphic of charge \(24n\), \(n\ge1\), and suppose \(U=V^G\) is strongly rational. Let \(W\) be another actual strongly rational holomorphic conformal extension of \(U\). The category of \(U\) need not be pointed. Then there is a subgroup \(H\le G\) such that

\[
|H|\dim W_n\equiv\dim V_n\pmod4\quad(|H|\text{ odd}),
\qquad
|H|\dim W_n\equiv\dim V_n\pmod3\quad(3\nmid|H|)
\tag{1}
\]

The subgroup is determined up to conjugacy and the chosen electric identification by the extension algebra of \(W\). The full anomaly of \(G\) need not vanish; its restriction to this particular \(H\) is forced to vanish. Each congruence preserves the corresponding Lin–Pei prime component in both directions. In particular, if \(\gcd(|H|,6)=1\), then \(12\mid n\dim V_n\) if and only if \(12\mid n\dim W_n\).

The result removes the need to prescribe the magnetic branching of \(W\) or assume triviality of the entire \(G\)-anomaly: the actual extension algebra supplies an appropriate subgroup and trivialization. It still requires a supplied actual inclusion \(U=V^G\subset W\). No theorem checked here produces such an inclusion for an arbitrary target VOA and a known satisfying seed. This is a structural extension of the existing arithmetic, not universal coverage or a solution of the missing same-prime component.

## Exact categorical data

[Gannon–Riesen, Theorem 3.1](https://arxiv.org/html/2410.00809v1#S3.SS1) identifies the actual fixed-point category with the twisted group double \(\mathcal Z(\operatorname{Vec}_G^\omega)\), with the natural electric labeling. Fixed-point strong rationality is assumed here, rather than asserted for every finite group.

The relevant new source is [Davydov–Simmons, arXiv:1603.04650v1](https://arxiv.org/pdf/1603.04650). Corollary 2.21 and Remark 2.22, printed p. 20, classify a Lagrangian algebra by

\[
A=L(H,\gamma),\qquad H\le G,\qquad d\gamma=\omega|_H,
\qquad A_e\cong\operatorname{Fun}(G/H).
\tag{2}
\]

Theorem 2.11, printed pp. 11–13, identifies local modules over this electric function algebra with the double for \(H\). Its transferred residual algebra is the twisted group algebra \(\mathbb C[H,\gamma]\); equation (22), printed p. 19, fixes its conjugation action. The introduction calls the condensation theorem “2.10”, but the body label is **Theorem 2.11**. The body labels should be used.

## Proof structure

The proof has the following concrete steps.

1. Regard the actual extension \(W\) as its connected étale Lagrangian algebra in \(\operatorname{Rep}(U)\), and apply (2).
2. The electric subalgebra \(\operatorname{Fun}(G/H)\subset A\) corresponds to the actual VOA \(V^H\): under the natural electric equivalence, its \(U\)-module multiplicities are \(\dim \rho^H\), and its function-algebra multiplication is the fixed-point multiplication. The HKL correspondence must be used on the algebra map, not merely on the underlying module. It then embeds the same \(V^H\) into \(W\).
3. Strong rationality of \(V^H\) follows from CMSY Theorem 4.10 applied to its actual finite conformal extension of the strongly rational \(U\). Its CFT type is inherited from \(V\). This avoids a new nonsolvable-orbifold regularity assumption.
4. Under the local-module identification of Step 2, the residual algebra of \(W\) is \(\mathbb C[H,\gamma]\). Trivializing \(\omega|_H\) by \(\gamma\) turns it into the ordinary magnetic algebra. Thus the actual underlying \(V^H\)-module is exactly \(\bigoplus_{[h]}M_{[h,1]}\) in this coherent trivialization.
5. Apply the frozen finite-group elliptic theorem to \(H\). Its existing ribbon-normalization argument uses the actual electric and magnetic endpoints, so no new unitarity or module-positivity hypothesis is required. It gives (1).

The following two arguments resolve the compatibility in Steps 2 and 4. They do not repeat the elliptic-point arithmetic, construct new holomorphic endpoints, or invoke an unproved universal connectivity statement. An identification of the actual extension algebra suffices; uniqueness of all VOAs with its character or representation category is not asserted.

## Electric algebra identification

Use the actual braided equivalence supplied by Gannon–Riesen. The actual extension algebras are connected and commutative by the VOA extension correspondence, and separable because [CMSY Theorem 4.10](https://arxiv.org/pdf/2409.14618v2#page=47) makes their nonlocal module categories fusion categories. Holomorphicity makes their local module categories trivial, so they are Lagrangian. Write \(A_V\) for the algebra object of the extension \(V\supset U\). The Gannon–Riesen untwisted restriction formula gives

\[
A_V=\bigoplus_{\rho\in\operatorname{Irr}G}(\dim\rho)[1,\rho].
\tag{3}
\]

It lies entirely in the electric \(\operatorname{Rep}(G)\) subcategory. It is connected and étale, so it is the function algebra on a transitive \(G\)-set. Its dimension is \(|G|\), by (3), and therefore the set is a free transitive \(G\)-set. Choose an algebra isomorphism \(A_V\cong\operatorname{Fun}(G)\), with the left regular \(G\)-action.

Every actual element of \(G\) is an algebra automorphism of \(A_V\) in \(\operatorname{Rep}(U)\). These give an injection into the algebra automorphisms of \(\operatorname{Fun}(G)\) commuting with left translation. The latter are exactly right translations, a group of order \(|G|\). Thus this injection is an isomorphism. This is also the precise automorphism identification stated after [Gannon–Riesen, Theorem 2.2](https://arxiv.org/html/2410.00809v1#S2.SS2).

Now choose the algebra isomorphism \((A_W)_e\cong E:=\operatorname{Fun}(G/H)\) in (2). Pullback along \(G\to G/H\) embeds \(E\) into \(A_V\), and the classification embeds \(E\) into \(A_W\). Under the preceding identification, the first image is the invariant algebra of the corresponding subgroup of actual automorphisms. Relabel that subgroup as \(H\); it has the same order as the categorical subgroup. The extension correspondence therefore gives

\[
B=V^H\subset V,\qquad B\subset W
\tag{4}
\]

as actual conformal VOA inclusions. The two embeddings agree on \(U\). This is an algebra-map statement: the HKL multiplication map is the intertwining operator evaluated at the tensor-product point, so preserving the algebra multiplication and unit preserves the reconstructed vertex operation and vacuum. The common conformal vector already belongs to \(U\). It is not an inference from equality of branching multiplicities alone.

The actual \(B\) inherits its nonnegative grading and one-dimensional weight zero from \(V\). It is simple as the finite-group fixed algebra of the simple VOA \(V\), and is a finite \(U\)-module. CMSY Theorem 4.10 therefore makes \(B\) strongly rational in the fixed problem's convention. This proves the first gate without any universal fixed-point-rationality conjecture.

## Residual magnetic normalization

[CKM, Theorem 3.65](https://arxiv.org/pdf/1705.05017v2#page=85) identifies the actual \(B\)-module tensor category with the local \(E\)-module category in \(\operatorname{Rep}(U)\). Use the concrete equivalence in DS Theorem 2.11: take the fiber at the coset \(H\), namely multiplication by its characteristic idempotent \(p_H\). It sends

\[
D(A_V)=\operatorname{Fun}(H),\qquad
D(A_W)=\mathbb C[H,\gamma]
\tag{5}
\]

as algebras in \(\mathcal Z(\operatorname{Vec}_H^{\omega|_H})\). The first identity follows by restricting functions on \(G\) to the coset \(H\); its right translations are the actual subgroup action in (4). The second is DS Remark 2.22, with multiplication retained. Thus the electric algebra and its automorphisms are identified, not just the abstract modular category.

The category of modules over this electric \(\operatorname{Fun}(H)\) is precisely the category of actual \(H\)-twisted \(V\)-modules, by Gannon–Riesen Theorem 2.2. Its tensor product is the algebra-module tensor product used by DS. Passing through (5) therefore identifies the same pointed fusion category and the same automorphism-group grading. Choices of one-dimensional fusion bases can change the cocycle representative by a coboundary; those choices are exactly the coherent trivializations allowed in the frozen finite-group theorem.

The normalization can be checked explicitly. In DS conventions the second algebra in (5) has one basis vector \(e_h\) in each degree \(h\in H\), and

\[
e_h e_k=\gamma(h,k)e_{hk},\qquad
x\cdot e_h=
\frac{\gamma(x,h)}{\gamma(xhx^{-1},x)}e_{xhx^{-1}},
\qquad d\gamma=\omega|_H.
\tag{6}
\]

Choose the tensor constraint on homogeneous degrees \((h,k)\) to be \(\gamma(h,k)^{-1}\). It changes the associator to \(\omega|_H/(d\gamma)=1\) and the multiplication in (6) to ordinary group multiplication. Transporting the braiding changes the action coefficient by

\[
\frac{\gamma(xhx^{-1},x)}{\gamma(x,h)},
\tag{7}
\]

which cancels the coefficient in (6). The result is the ordinary group algebra with conjugation action. Each degree has dimension one; for a representative \(h\), the centralizer \(C_H(h)\) acts trivially on that degree. Hence, in this coherent trivialization, the actual \(B\)-module of \(W\) is exactly

\[
W\big|_B=\bigoplus_{[h]\subseteq H}M_{[h,1]}.
\tag{8}
\]

This proves the second gate. No uniqueness assertion for all extension algebras is used: (8) is the module of the already given \(W\). The frozen finite-group elliptic theorem applies to (4) and (8), and gives the congruences (1). Its existing electric-plus-magnetic ribbon argument resolves the character normalization; no separate claim that every braided orbifold equivalence is automatically ribbon is needed.

## Multiplier from branching data

The subgroup order can also be read from the electric part of the actual branching. If \(b_\rho\) is the multiplicity of \([1,\rho]\) in \(W\big|_U\), put

\[
r=\sum_{\rho\in\operatorname{Irr}G}b_\rho\dim\rho.
\tag{9}
\]

Equation (2) gives \(r=[G:H]\), so the multiplier is the integer \(m=|G|/r=|H|\). This formula uses the electric algebra selected by the actual inclusion \(U=V^G\). An arbitrary categorical extension index without that selection is not a substitute for it.

In the pointed setting \(G=\widehat I\), the electric part of the second extension has support \(I\cap J\). Consequently \([G:H]=|I\cap J|\), and \(|H|=[I:I\cap J]\). Thus this theorem recovers the exact multiplier in the pointed theorem while extending to nonabelian finite-group fixed-point categories.

## Further boundary

An arbitrary common strongly rational subalgebra can have a modular category that is not a group double, and an arbitrary holomorphic extension algebra can have a nonpointed category of nonlocal modules. For that setting there is no supplied finite group, no raw commuting-pair trace formula, and no controlled replacement for \(|H|\). Additional concrete data would need to give both an actual extension operation and its critical-character arithmetic. A categorical Witt equivalence by itself supplies neither.

## Review

The author read the complete saved proof. The root independently read all nine displays and both VOA identification arguments, and directly rechecked Gannon–Riesen Theorem 2.2 and Davydov–Simmons Theorem 2.11, Corollary 2.21, Remark 2.22 and equation (22). The subgroup identification, actual CFT-type inheritance, CMSY application, tensor constraint and braiding-phase cancellation all passed without mathematical correction. The existing finite-group arithmetic was reused. The final wording records the completed theorem and its scope; the note is frozen. No canonical result or status file was edited in this branch.
