# Rational lattice–Ising countermodel

Author: Lacia, geometry/triangle_review/cc_bridge. Date: 2026-10-06. Status: primary-source check and direct calculation complete; [independent whole-file and source review PASS](2026-10-06-triangle-lattice-ising-independent-review.md). No canonical file is changed.

Let \(L=A_1\oplus A_2\) be the positive definite root lattice with roots of squared length two, and put

\[
I=L(1/2,0),\qquad V=V_L\otimes I^{\otimes42}.
\tag{1}
\]

This is a simple, self-contragredient, rational, \(C_2\)-cofinite complex VOA of CFT type. It has

\[
c=24,\qquad \dim V_1=11,\qquad \dim V_2=87.
\tag{2}
\]

It is **nonholomorphic**. It therefore disproves any deduction of the critical rank congruence from the reviewed local degeneration properties together with generic strong rationality alone. It is not a counterexample to the fixed holomorphic conjecture.

## Primary-source location

The following page numbers refer to the linked arXiv PDF versions, including their title page.

* Dong–Li–Mason, [*Regularity of rational vertex operator algebras*, arXiv:q-alg/9508018v1](https://arxiv.org/pdf/q-alg/9508018v1): Section 2, example (3), p. 5 gives \(c_{p,q}=1-6(p-q)^2/(pq)\). Theorem 3.13, p. 11 gives regularity of \(L(c_{p,q},0)\); taking \((p,q)=(3,4)\) gives \(I\). Theorem 3.16, p. 13 gives regularity of \(V_L\) for positive definite even \(L\) and describes lattice modules by dual-lattice cosets. Proposition 3.3, p. 6 gives regularity of finite tensor products. Hence (1) is regular.
* Abe–Buhl–Dong, [*Rationality, Regularity, and \(C_2\) Co-finiteness*, arXiv:math/0204021v1](https://arxiv.org/pdf/math/0204021v1): Theorem 4.5, p. 9 identifies regularity, for CFT-type VOAs, with rationality plus \(C_2\)-cofiniteness. This supplies both properties for (1).
* Allen–Lentner–Schweigert–Wood, [*Duality structures for representation categories of vertex operator algebras and the Feigin–Fuchs boson*, arXiv:2107.05718v2](https://arxiv.org/pdf/2107.05718v2): Proposition 3.11(4), equation (3.36), p. 24 gives the contragredient lattice Fock module \(F_\rho'=F_{2\xi-\rho}\). For the standard conformal structure \(\xi=0\) and vacuum coset \(\rho=L\), this gives \(V_L'\cong V_L\).

## Remaining hypothesis check

Positive definiteness makes \(V_L\) nonnegatively integer graded with finite grades and vacuum line in degree zero. The irreducible vacuum Virasoro module \(I\) has the same properties. Their tensor product is consequently of CFT type with finite graded dimensions.

Regularity and this vacuum line also prove simplicity directly. Decompose the adjoint weak module \(V\) as a direct sum of simple ordinary modules. The projections commute with \(L_0\), so the one-dimensional degree-zero space belongs to exactly one summand. That summand contains \(\mathbf1\), and hence contains every \(v=v_{-1}\mathbf1\). Thus it is all of \(V\).

For the Ising factor, the restricted dual of the irreducible Virasoro lowest-weight module \(L(1/2,0)\), with adjoint \(L_m^*=L_{-m}\), is again irreducible of lowest weight zero. Every Virasoro submodule is graded, since it is stable under the diagonal operator \(L_0\). Take the annihilator of a proposed nonzero proper submodule of the dual: finite-dimensional weight spaces make this a nonzero proper Virasoro submodule of the original irreducible module. Uniqueness of the irreducible lowest-weight quotient therefore gives \(I'\cong I\). The Virasoro modes generate the VOA action, so this is an isomorphism of \(I\)-modules.

Restricted duals commute with these finite tensor products: in each weight there are finitely many finite-dimensional tensor summands. Together with the lattice duality formula, this proves \(V'\cong V\). Equivalently, the factor forms give a nondegenerate invariant bilinear form on \(V\), normalized by \(B(\mathbf1,\mathbf1)=1\). These checks establish the stated strong rationality convention without assuming holomorphy.

## Direct graded-dimension calculation

The lattice factor has central charge \(\operatorname{rank}L=3\); each Ising factor contributes \(1/2\). Thus \(c=3+42/2=24\).

In \(V_L\), weight one consists of three Heisenberg states and one exponential state for each norm-two lattice vector. There are two roots in \(A_1\) and six in \(A_2\). The Ising vacuum module has \(I_1=0\), since \(L_{-1}\mathbf1=0\). Consequently

\[
\dim V_1=3+2+6=11.
\tag{3}
\]

For an independent next-grade check, the quadratic forms are \(m^2\) on \(A_1\) and \(a^2-ab+b^2\) on \(A_2\), where these forms are half the squared norm. Their theta series through degree two are \(1+2q\) and \(1+6q\), respectively, giving

\[
\Theta_L(q)=1+8q+12q^2+O(q^3),\qquad
\prod_{m\ge1}(1-q^m)^{-3}=1+3q+9q^2+O(q^3).
\]

Hence \(\dim(V_L)_2=12+8\cdot3+9=45\). Also \(\dim I_2=1\): it is spanned by the nonzero conformal vector, whose norm is \(c_I/2=1/4\). Since no factor contributes weight one from \(I\),

\[
\dim V_2=45+42=87,\qquad
\operatorname{ch}_V(q)=q^{-1}+11+87q+O(q^2).
\tag{4}
\]

The norm counts above were also checked by exact enumeration of the displayed quadratic forms; they do not use an inventory of holomorphic VOAs.

## Explicit nonvacuum module

Let \(\alpha\) generate the \(A_1\) summand, \((\alpha,\alpha)=2\), and set \(\lambda=\alpha/2\). Then \(\lambda\in L^*\setminus L\). The lattice-module construction in the cited DLM Theorem 3.16 provides the nonzero module

\[
M=V_{\lambda+L}\otimes I^{\otimes42}.
\tag{5}
\]

Its lowest conformal weight is \(1/4\), and all its weights belong to \(1/4+\mathbb Z_{\ge0}\). Indeed,

\[
\tfrac12(\lambda+m\alpha+\beta,\lambda+m\alpha+\beta)
=\tfrac14+m(m+1)+\tfrac12(\beta,\beta),\qquad \beta\in A_2.
\]

Both terms following \(1/4\) are nonnegative integers, and oscillator and Ising excitations add integers. Regularity decomposes \(M\) into simple ordinary \(V\)-modules. None can be the vacuum module, whose weights are integers. This proves nonholomorphy without needing a tensor-product irreducibility theorem or a classification of all simple modules.

## Consequence for the local premise

The proof of the [local conformal model](../work/local-conformal-model.md) explicitly uses finite strong generation, CFT type, finite graded dimensions, a nondegenerate normalized invariant pairing, and \(c/2\in\mathbb Z\); holomorphy is unused. The [controlled degeneration proof](../work/local-model-degeneration.md) additionally uses generic \(C_2\)-cofiniteness. Every one of these hypotheses has just been verified for (1), with \(c/2=12\).

Apply those proofs separately at \(p=2\) and \(p=3\). They give actual conformal vertex models with finite free grades, the original graded ranks, integral normalized pairing, divided Möbius action, and finite residue field. After the permitted rescaling, the nonconformal generators are primary, have pairwise regular OPE, and satisfy actual vanishing normal-power relations in the special fibre. The full quotient by \(\operatorname{span}\{u_{-r}v:r\ge2\}\) is finite over the conformal class and has reduced algebra \(k\) or \(k[t]\).

These nonconformal conditions are nonvacuous. The quasiprimary generating set can include a basis of the eleven-dimensional space \(V_1\). In degree one the rescaled basis is an \(A\)-basis of the model, so its eleven reductions remain nonzero. No word in \(\omega\) alone has weight one.

For each such generator \(s\), choose \(P=p^a\) at least its vanishing normal-power exponent. Commutativity of its modes gives

\[
0=Y(s_{-1}^{\,P}\mathbf1,z)
=\sum_{m\in\mathbb Z}s_m^Pz^{-P(m+1)},
\]

and thus \(s_m^P=0\) for every \(m\). This is the commuting-mode implication checked in the [Virasoro countermodel report](2026-10-06-triangle-cc-virasoro-c2-countermodel.md#normal-power-implication); it also works over \(A/pA\).

Here \(n=1\), so the proposed critical quantity is \(n\dim V_n=11\). It is divisible by neither two nor three, and \(12\nmid11\). Therefore even generic rationality and \(C_2\)-cofiniteness, added to all the stated local structural properties with a nonempty family of nonconformal generators, do not force the conjectural congruence. A successful argument must use additional information supplied by holomorphy.
