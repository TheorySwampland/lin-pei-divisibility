# Positivity of actual toral inner twists

For a strongly rational holomorphic complex VOA, the actual maximal-lattice decomposition gives a constructive route to strict positivity of every nontrivial finite-order toral inner twist. It uses Möller's nonnegative twisted-weight theorem, the native ribbon equivalence of the lattice and commutant sectors, and the accepted zero-weight simple-current exclusion in its stated scope. No unitarity of the holomorphic VOA is assumed.

Consequently the primitive norm-isotropic order-two and order-three current actions considered in [undoubled residue transfer](undoubled-residue-transfer.md) have eligible forward type-zero orbifolds. This removes the forward positivity premise. It does **not** provide a current presentation of the inverse quantum symmetry. The separate neighbor branch identifies that inverse as non-inner in the residual discriminant case.

The exact prime-order, norm-\(p^2\) conclusion also has an independent [direct Li-module proof](inner-zero-weight-module.md), which does not use the inherited zero-weight exclusion or assume a positive vacuum \(S\)-row. Its narrower scope and complementary mechanism are recorded below.

These are ninth-batch author derivations awaiting independent review. The full [entry](../ENTRY.md) was reread. The universal Lin–Pei statement remains unresolved.

## The primary theorem and its precise gap

[Möller, arXiv:1803.03702v1, Theorem 1.4](https://arxiv.org/html/1803.03702v1#S1) proves that a finite-order twisted module of a strongly rational holomorphic VOA has nonnegative conformal weight; if the weight is zero, its ground space is one-dimensional. Strict positivity for every nonidentity automorphism is stated there as Conjecture 1.1. Section 5 explicitly says that cyclic fixed-point modules are simple currents even without strict positivity; what can fail is the usual identification of their analytic quantum dimensions with one.

The 2025 primary paper [Dong–Ng–Ren, *Orbifolds and minimal modular extensions*](https://repository.lsu.edu/mathematics_pubs/1562/) still includes strict twisted positivity in the stated orbifold-category hypotheses. Thus neither that theorem nor the word “holomorphic” supplies a general published strict-positivity result for arbitrary automorphisms in the sources checked here.

The argument below concerns a specified exponential in the torus of a Cartan subalgebra. It does not assume that every element of the abstract inner automorphism group is conjugate into that torus.

## The actual lattice and commutant package

Let \(V\) be strongly rational and holomorphic, and choose a Cartan subalgebra of \(V_1\). Its associated lattice \(L\) is positive definite and even. The Heisenberg commutant \(C\) is strongly rational and has \(C_1=0\). In the holomorphic case the actual decomposition is
\[
\boxed{
V=\bigoplus_{\alpha+L\in L^*/L}
C^\alpha\otimes V_{\alpha+L}.
}
\tag{1}
\]
Every irreducible \(C\)-module occurs, and the correspondence \(V_{\alpha+L}\mapsto C^\alpha\) is a **ribbon-reversing tensor equivalence**. In particular every \(C^\alpha\) is a simple current of native categorical dimension one. These are the strongly rational decomposition statements recalled in [Möller–Rayhaun, arXiv:2410.18166v2, §2.3 and §8.3, equation (12)](https://arxiv.org/html/2410.18166v2#S8.SS3). They do not assume unitarity or positivity of the commutant. The underlying primary package is Mason, CKLR, and Höhn–Möller, as pinned by the parallel neighbor branch.

The ribbon qualification is essential. A braided equivalence without its native twist and pivotal data would not justify the categorical dimension assertion used below.

The full momentum lattice is \(L^*\). Hence the full integral-charge lattice is \(L\): an element \(h\) of the real Cartan space has integral zero-mode spectrum on all of \(V\) precisely when \((h,L^*)\subset\mathbb Z\). A toral exponential with rational parameter \(\delta\in L\otimes\mathbb Q\) has finite order, and it is trivial exactly when \(\delta\in L\).

## Nonnegative commutant weight from an actual twist

Write \(r_\alpha\) for the lowest conformal weight of \(C^\alpha\). Fix an arbitrary coset \(\alpha+L\), choosing \(\alpha\in L^*\). Apply Li's actual shift with parameter \(-\alpha\). Its energy on a momentum \(\lambda\) is obtained by completing the square:
\[
L_0^{(-\alpha)}
=L_0-(\alpha)_0+\frac{(\alpha,\alpha)}2.
\]
Thus the original vector-space decomposition becomes the actual twisted branching
\[
V(g_{-\alpha})
=\bigoplus_{\beta+L\in L^*/L}
C^\beta\otimes V_{\beta-\alpha+L}.
\tag{2}
\]
The sign convention for the exponential may replace \(g\) by \(g^{-1}\); it does not change the argument. The general shifted branching formula is recorded in the same primary source, §8.3, after equation (12).

This weak Li twist is an **ordinary** twisted module here. There are only finitely many sectors in (2). Each commutant module has a lowest weight and finite-dimensional grades; each shifted positive-definite lattice sector has a discrete, bounded-below energy spectrum and finite-dimensional grades. Their finite direct sum has the same properties. Li twisting preserves irreducibility, so it is the unique ordinary twisted module to which Möller's theorem applies.

The \(\beta=\alpha\) summand in (2) contains a lattice vacuum of momentum zero. Therefore it contains a state of total weight \(r_\alpha\). Möller's bound gives
\[
\boxed{r_\alpha\ge0\qquad\text{for every }\alpha+L.}
\tag{3}
\]
This does not assume positivity of the branching coefficients, nor infer it from the untwisted sum. It chooses an actual finite-order twist which removes the positive lattice contribution that could otherwise hide a negative commutant weight.

## The zero-weight simple-current premise is satisfied

The result in [minimum-zero realization](minimum-zero-realization.md#proof-of-simple-current-positivity) has three relevant hypotheses: a strongly rational CFT-type base, minimum module weight zero, and a positive native vacuum \(S\)-row. The first holds for \(C\); the second is (3), since \(C\) itself has weight zero.

The third follows from the ribbon information in (1), not from an unproved positivity conjecture. Native categorical dimensions equal the ratios \(S^C_{\alpha0}/S^C_{00}\), and these dimensions are one. Symmetry of the VOA \(S\)-matrix gives a constant vacuum row. For real \(t>0\), modular invariance therefore reads
\[
\operatorname{ch}_C(i/t)
=S^C_{00}\sum_{\alpha+L}\operatorname{ch}_{C^\alpha}(it).
\tag{4}
\]
Both characters on the left and the entire sum on the right are strictly positive real numbers. Hence \(S^C_{00}>0\), and
\[
S^C_{\alpha0}>0\qquad\text{for all }\alpha.
\tag{5}
\]
The accepted zero-weight simple-current argument now applies in its exact scope:
\[
\boxed{r_\alpha>0\quad\text{whenever }\alpha+L\ne0.}
\tag{6}
\]

For clarity, the mechanism of that result retains the native dimension-one premise. A hypothetical nonvacuum zero-weight simple current has trivial twist and self-braiding one, hence generates an even cyclic extension. All its powers are nonnegatively graded by (3). Its inverse top pairs nontrivially into the vacuum, so the resulting degree-zero algebra has a nonscalar finite-order unit. Over \(\mathbb C\) this produces a nontrivial idempotent, contrary to the local ground algebra of a simple nonnegatively graded VOA. This is the already established argument; no claim about arbitrary noninvertible zero-weight modules is substituted for it.

An alternative application of the accepted [holomorphic-completion theorem](../../lin-pei-divisibility-2/work/holomorphic-completion-cft.md) uses the conformal base \(C\otimes V_L\subset V\): the same cyclic algebra in the \(C\)-factor is a connected étale algebra over that supplied base, and its zero-weight constituent would contradict the theorem's CFT-type conclusion. This alternative likewise retains the native condensable-algebra premise.

## Strict positivity of every nontrivial toral twist

For any rational toral parameter \(\delta\), the actual shifted branching is
\[
V(g_\delta)
=\bigoplus_{\alpha+L\in L^*/L}
C^\alpha\otimes V_{\alpha+\delta+L}.
\]
Its exact lowest weight is consequently
\[
\boxed{
\rho_\delta=
\min_{\alpha+L\in L^*/L}
\left(
r_\alpha+min_{\lambda\in\alpha+L}
\frac{(\lambda+\delta,\lambda+\delta)}2
\right).
}
\tag{7}
\]
If \(\alpha+L\ne0\), the first term is strictly positive by (6). If \(\alpha+L=0\), the second term can vanish only when \(\delta\in L\). Every minimum is attained, and there are finitely many outer sectors. Thus
\[
\boxed{g_\delta\ne1\quad\Longrightarrow\quad\rho_\delta>0.}
\tag{8}
\]
This includes every nonidentity power of a finite-order toral action. The proof uses the positive-definite associated lattice, which is an algebraic structural theorem for the given VOA; it does not impose a positive Hermitian form on the full VOA.

## The exact finite equality space

There is a useful direct certificate for a hypothetical zero-weight inner twist. Let \(h\in L\), put \(M=q(h)>0\), and let an actual simultaneous eigenvector have original conformal weight \(m\) and integral \(h_0\)-charge \(\ell\). For every rational \(t\), the actual shift by \(th\) is ordinary by the branching argument above. Its energy on this vector is
\[
m+t\ell+t^2M.
\]
Möller's nonnegative bound therefore makes this quadratic nonnegative for every rational \(t\), and hence for every real \(t\). It follows that
\[
\boxed{\ell^2\le4Mm.}
\tag{9}
\]
This is a spectral inequality for the actual current, obtained without a Hermitian positivity premise.

Suppose \(Q=M/p^2\in\mathbb Z\) and a vector has zero energy after the shift \(h/p\). Since a nonnegative quadratic vanishes only at its minimum, it must satisfy
\[
\boxed{m=Q,\qquad\ell=-2pQ.}
\tag{10}
\]
The sign reverses with the inverse twist. Thus any putative zero ground space is exactly the original finite slice
\[
\{v\in V_Q:h_0v=-2pQv\}.
\tag{11}
\]
The preceding positivity proof shows that (11) is zero when \(h\notin pL\). This certificate is also useful before applying the zero-weight exclusion: it pins the equality case to one actual grade and charge, rather than an unbounded search through the shifted module. It does not assert that the relevant grade is the critical grade \(n\).

The child gives an independent justification of ordinary grading for all rational shifts, without the maximal-lattice package. The finite-order fixed-point algebra is regular; its finitely many electric eigenspaces are irreducible modules, and invertible Li twisting sends each to an irreducible weak module for that regular algebra. They are therefore ordinary, and their finite sum is the required ordinary twisted module. This also proves directly that \(q(h)=0\) forces \(h_0=0\); a nontrivial selected action has positive norm.

## An independent proof in the required prime scope

The child theorem in [inner-zero-weight-module.md](inner-zero-weight-module.md) assumes exactly a strongly rational holomorphic CFT-type VOA, a semisimple integral current \(h\), an actual nontrivial order-\(p\) exponential, \(p=2\) or \(3\), and \(Q=q(h)/p^2\in\mathbb Z\). Suppose its twisted module had lowest weight zero.

Writing \(U=V^g\), the equality state's integral charge places it in the actual shifted electric-vacuum sector
\[
J=U^{(h/p)}.
\]
Li composition and the integral shift \(V^{(h)}\cong V\) give \(J^{\boxtimes p}\cong U\); twisting the nontrivial electric sectors shows \(J\not\cong U\). Thus \(J\) has order \(p\), and its powers have integral nonnegative weights. Möller's equality case gives its zero-weight top dimension one.

At three, the commutativity quadratic trace has both odd order and values in \(\{1,-1\}\), so the cyclic extension is even. At two, \(J\) is self-contragredient and its one-dimensional weight-zero top makes the nondegenerate top pairing symmetric; the applicable Carnahan evenness criterion gives the same conclusion. The child pins those extension hypotheses and references explicitly.

The resulting actual cyclic VOA extension is simple and nonnegatively graded. Its zero-weight inverse sectors pair into the vacuum with a nonzero coefficient. A homogeneous zero-weight generator is therefore a nonscalar unit of finite order up to scalar. Its Fourier idempotents contradict locality of the extension's ground algebra. This excludes the hypothetical zero twist and proves strict positivity in the required prime scope.

This argument is complementary to the commutant proof. It does not assert a general simple-current positivity theorem without the displayed evenness and grading premises, and it does not use the desired Lin–Pei divisibility in establishing them.

## Eligible prime endpoints and the outer inverse

Take \(p=2\) or \(3\), and let \(h\in L\setminus pL\) satisfy
\[
q(h)=\frac{(h,h)}2\in p^2\mathbb Z.
\]
Here the lattice form is the operational current form, so \(h_1h=(h,h)\mathbf1\), matching the norm normalization in the residue-transfer theorem.
Then \(\delta=h/p\) defines an actual order-\(p\) toral action. Its shifted weights lie in \(\frac1p\mathbb Z\), so the action has type zero. Every nontrivial twisted sector is strictly positive by (8). The cyclic extension theorem therefore gives an actual strongly rational holomorphic CFT-type endpoint \(V^{\operatorname{orb}(g)}\) at the same central charge. The fixed-point base is positive as well: its irreducible modules occur in the actual twisted sectors, and the untwisted zero-weight space is the original vacuum alone.

This supplies the forward eligibility needed in the residue formula. It does not satisfy the separate hypothesis of a two-way current action. In the residual case \(q(L)\subset p\mathbb Z\), the parallel [neighbor construction](undoubled-residue-transfer.md#lattice-isotropy-and-the-missing-realization) is being refined using the actual discriminant subgroup. Its candidates can lie in \(L^*\setminus L\) and extend the Heisenberg commutant. The inverse quantum symmetry then acts nontrivially on that extension, so it cannot be silently identified with an exponential from the inherited Cartan.

Thus positivity and endpoint eligibility are achieved by (3)–(8), while the proposed two-way norm argument remains subject to its actual inverse-current requirement. An outer inverse requires its own transfer input; the new positivity proof does not turn it into an inner edge.
