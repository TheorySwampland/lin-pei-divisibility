# Holomorphicity and the selected sewing scalar

Holomorphicity supplies a unique simple module and a line of conformal blocks, but neither statement alone gives an integral source for

\[
\mathcal T_3(V)=\frac{n^2D^3}{144},\qquad D=\dim V_n,\qquad c=24n.
\]

This branch identifies precisely where those two proposed mechanisms lose the target. Grade extraction from the unique-module category is an arbitrary additive multiplicity functor. Globally, the normalized sewing functional is universal at fixed central charge, while the VOA-dependent information lies in the vacuum section paired with it. Making either of these two objects integral separately is insufficient: they must be compatible with the same integral structure.

The derivations below do not establish universal integrality or a counterexample to Lin–Pei. They are new boundary arguments, not independently reviewed results. The exact equivalence between \(\mathcal T_3\in\mathbb Z\) and \(12\mid nD\), and the complete trace identity \(\tau_n=(D/12)\omega\), are inherited from [critical-order.md](critical-order.md). The affine boundary is adopted from [cubic-ope-identity.md](cubic-ope-identity.md), rather than recomputed.

## The holomorphic input that must survive

For \(U=L_{63}(E_8)\), the affine boundary gives

\[
c(U)=168=24\cdot7,\qquad
\dim U_7=14591329587200\equiv8\pmod {12},\qquad
\tau_7=\frac{\dim U_7}{12}\omega.
\]

It has rationality, \(C_2\)-cofiniteness, unitarity, the full local VOA identities, and the critical trace identity, but the selected cubic has reduced denominator nine. Its adjoint integrable module has conformal weight \(10/31\), so holomorphicity fails. Thus a proof must use the absence of other modules beyond the scalar trace-state identity.

There are two genuine consequences of that absence:

* The finite semisimple category of ordinary modules is equivalent to \(\mathrm{Vec}\).
* Factorization across a node has only the vacuum summand; global covacua and conformal blocks consequently have rank one.

The following arguments keep these consequences, rather than replacing holomorphicity by the trace identity.

## Grade extraction from the unique module

Let \(\mathcal C\) be the category of finite direct sums of ordinary simple \(V\)-modules. Evaluation gives a linear equivalence

\[
E:\mathrm{Vec}\longrightarrow\mathcal C,
\qquad X\longmapsto V\otimes_{\mathbb C}X,
\]

where \(X\) is a multiplicity space. Let \(F_r(M)=M_r\). Then

\[
\boxed{(F_r\circ E)(X)=V_r\otimes_{\mathbb C}X.}
\tag{1}
\]

The functor \(F_r\) is additive and exact. These properties impose no divisibility on \(\dim V_r\): in the abstract category \(\mathrm{Vec}\), tensoring with an arbitrary \(D\)-dimensional vector space has exactly those properties for every integer \(D\ge0\). A nondegenerate complex bilinear form on that multiplicity space does not change this observation. This is a statement about the information retained by the functor, not a construction of VOAs with arbitrary dimensions.

Grade extraction is generally not a tensor functor for fusion. In particular,

\[
V\boxtimes_VV\simeq V,
\]

whereas a strong monoidal functor must send this tensor unit to a one-dimensional space. The ordinary character is additive on modules but is not multiplicative for fusion: \(Z_{V\boxtimes V}=Z_V\), while \(Z_V^2\) belongs to the tensor-product VOA with doubled central charge. The distinction between fusion and the tensor product of underlying vector spaces is explicit in Huang–Kirillov–Lepowsky, [§2, p. 4](https://sites.math.rutgers.edu/~yzhuang/rci/math/papers/ext-voa-new.pdf).

The operator whose trace is being selected is not a module morphism either. For homogeneous \(a\),

\[
[L_0,a_m]=(\operatorname{wt}a-m-1)a_m.
\tag{2}
\]

Since \([L_0,L_{-2}]\mathbf1=2\omega\ne0\), neither \(L_0\) nor \(o(\tau_n)=(D/12)L_0\), when \(D>0\), is a \(V\)-module endomorphism. Likewise, if \(P_n\) is projection onto \(V_n\) and \(0\ne u\in V_n\), creation gives

\[
[P_n,u_{-1}]\mathbf1=u\ne0.
\tag{3}
\]

Consequently the selected trace is not already a categorical trace in \(\mathcal C\). One can artificially put its scalar on the multiplicity module \(V\otimes V_n\), but then its categorical trace is simply the trace of the arbitrary scalar endomorphism \((nD/12)^2I\). Since \(\operatorname{End}_{\mathcal C}(V)=\mathbb C\), this produces no integrality. The twist retains \(e^{2\pi iL_0}=I\), while discarding both the generator \(L_0\) and the chosen eigenspace.

This also rules out applying the integer fusion ring, the categorical global dimension one, or unit Frobenius–Schur indicators directly to \(D\). Those objects are integral, but (1) is not the tensor comparison needed to transfer their integrality.

## The global line and its vacuum section

Carpi–Codogni construct the covacua line \(\mathcal T_g(V)\), its vacuum section \(s_{V,g}\), and an identification with \(\lambda_g^{12n}\). Their sewing differential equation and normalized boundary trivialization depend only on \(c\); Theorem 8.1 explicitly uses the same trivialization for every holomorphic VOA of that central charge. See [arXiv:2605.26972v1, §§5.3–5.9, §6.4, and Theorem 8.1](https://arxiv.org/html/2605.26972v1#S5.SS3). No unitarity is needed for these statements.

In a fixed plumbing chart, write that common sewing functional as \(\mu_c\). The partition function is

\[
\boxed{\mathcal Z_{V,g}=\mu_c(s_{V,g}).}
\tag{4}
\]

Thus the line, its central-charge connection, and its normalized sewing trivialization are distinct from its vacuum section. Rank one says that the section has one scalar coordinate; it does not say that this coordinate is an integer, or that all its Taylor coefficients are integers. The dimension \(D\) occurs in the section appearing in (4), rather than in the rank of the line.

This distinction persists if the underlying line and every boundary factorization map have integral models. Here is a precise formal countermodel to that shortcut. Let

\[
R=\mathbb Z_{(p)},\qquad K=\mathbb Q,\qquad
A=R[[q_1,q_2,q_3]],\qquad L_A=Ae,
\]

with integral sewing functional \(\mu(e)=1\). For any \(N\ge1\), put

\[
s=\left(1+\frac{(q_1q_2q_3)^N}{p}\right)e
\quad\text{in }L_A\otimes_RK.
\tag{5}
\]

The line is free of rank one over \(A\), the sewing functional is integral, the vacuum leading coefficient is one, and the restriction of \(s\) to every coordinate boundary \(q_i=0\) is exactly \(e\). All those boundary restrictions agree on their intersections. Nevertheless,

\[
[(q_1q_2q_3)^N]\mu(s)=\frac1p.
\]

Equation (5) is not asserted to satisfy the full modular Ward equation or to be a VOA partition function. It proves only the stated structural limitation: an integral rank-one line, normalized vacuum boundary value, and compatible boundary factorization do not force integral coefficients of the vacuum section. A proof invoking those properties must still add a condition that excludes (5).

The actual genus-three Fourier moment in [genus-three-arithmetic.md](genus-three-arithmetic.md) is more constrained than this formal example. Its complex value is already determined by the diagonal restriction and Ward identity. The remaining issue is arithmetic of the actual section, not a missing complex formula for that value.

## A simultaneous lattice criterion

The preceding distinction has an elementary exact formulation. It explains why changing the lattice in a rank-one space does not itself cancel a sewing denominator.

Let \(A\) be a finite formal-jet algebra over \(R\), for example

\[
A=R[q_1,q_2,q_3]/(q_1^{N+1},q_2^{N+1},q_3^{N+1}),
\qquad A_K=A\otimes_RK.
\]

Let \(L\) be a free rank-one \(A_K\)-module, let \(\mu:L\xrightarrow{\sim}A_K\), and let \(s\in L\) satisfy

\[
f:=\mu(s)\in1+(q_1,q_2,q_3)A_K.
\]

**Simultaneous lattice lemma.** A full \(A\)-lattice \(M\subset L\) with

\[
s\in M,\qquad \mu(M)\subset A
\tag{6}
\]

exists if and only if \(f\in A\).

Necessity is immediate from evaluating \(\mu\) on \(s\). Conversely, if \(f\in A\), it is a unit because the variable ideal is nilpotent and its constant coefficient is one. Therefore \(M=As\) is free of rank one and \(\mu(M)=A\). This proves the lemma.

There are always two separate full lattices,

\[
M_{\mathrm{vac}}=As,
\qquad
M_{\mathrm{sew}}=\mu^{-1}(A).
\tag{7}
\]

The first makes the vacuum section integral; the second makes the sewing functional integral. Their existence has no arithmetic force until the same lattice satisfies both conditions in (6). The ratio \(f=\mu(s)\) is invariant under changing the generator of \(L\), so a rank-one basis change cannot remove this obstruction.

For Lin–Pei, requiring (6) for the entire canonical genus-three Fourier jet would again be too strong: that premise is already disproved by the actual central-charge-72 example in the genus-three note. The usable weaker requirement is a common integral source for the **selected** finite contraction and its evaluating functional. Such a source must be constructed from the VOA before using the desired value of \(\mathcal T_3\); choosing a lattice after declaring that scalar integral merely restates the problem.

## Derived factorization is not reduced to its zeroth homology

The derived nodal construction keeps more information than the ordinary module category. Nafcha constructs a derived chiral Zhu algebra \(\mathfrak Z^0_{\mathcal A}\), with a gluing theorem over that algebra, and proves

\[
H_0(\mathfrak Z^0_{\mathcal A})\cong A(V),\qquad
H_0(\mathfrak Z_{\mathcal A})\cong\mathfrak A(V),
\tag{8}
\]

where the latter is the mode-transition algebra. For a holomorphic VOA, \(A(V)=\mathbb C\), but (8) does not identify the derived algebra with \(\mathbb C\). The source explicitly leaves general higher-homology vanishing open; its coefficient field is algebraically closed of characteristic zero. See [arXiv:2606.13986v1, Theorem 1.1, the following discussion, and §1.1](https://arxiv.org/html/2606.13986v1#S1).

Ordinary Zhu reduction also deletes the state needed here: \([\omega]=0\) in \(A(V)=\mathbb C\), whereas

\[
B_V(\omega,\omega_1\omega)=24n\ne0.
\]

The cubic therefore does not descend to a trilinear form on ordinary Zhu homology. The parallel [chiral-index.md](chiral-index.md) gives the precise non-descent and the positive-grade relative \(K_0\) formulation. Even a finite perfect complex with an arbitrary endomorphism of trace \(\mathcal T_3\) would not suffice: arbitrary scalar endomorphisms already provide such traces. An Euler class, an integral-preserving endomorphism, or a finite-order trace whose rationality is established would add actual arithmetic content.

Thus the derived gluing theorem is a possible place to retain the missing grading information, but it does not currently supply the required integral class through holomorphicity alone.

## The extension condition and its missing comparison

Suppose \(U\subset V\) is a conformal extension satisfying the hypotheses of the vertex tensor extension theorem, and its extension object \(A\) is connected étale in a nondegenerate braided fusion category \(\mathcal C_U\). The equivalence between local \(A\)-modules and extension modules requires the relevant vertex tensor structure, as in Huang–Kirillov–Lepowsky, [Theorems 3.2–3.4 and Remark 3.8](https://sites.math.rutgers.edu/~yzhuang/rci/math/papers/ext-voa-new.pdf). These hypotheses are not asserted for an arbitrary subVOA of the nonunitary target class.

The categorical dimension formula is

\[
\operatorname{FPdim}((\mathcal C_U)^0_A)
=\frac{\operatorname{FPdim}(\mathcal C_U)}{\operatorname{FPdim}(A)^2}.
\tag{9}
\]

Hence a holomorphic extension gives the Lagrangian identity \(\operatorname{FPdim}(A)^2=\operatorname{FPdim}(\mathcal C_U)\). This is [Davydov–Müger–Nikshych–Ostrik, arXiv:1009.2117v2, Corollary 3.32](https://arxiv.org/pdf/1009.2117).

Writing \(A=\bigoplus_i m_iM_i\) as a \(U\)-module makes the missing comparison explicit:

\[
D=\sum_i m_i\dim(M_i)_n,
\qquad
\operatorname{FPdim}(A)=\sum_i m_i\operatorname{FPdim}(M_i).
\tag{10}
\]

The first operation in (10) is the nonmonoidal grade functor from (1), so applying (9) to it is invalid. Taking the legitimate extension \(U=V\) reduces (9) to \(1=1\), while preserving all the graded information to be explained. A full extension argument might still use the OPE and its analytic vertex tensor structure; the abstract Lagrangian condition and quantum dimensions alone do not provide that argument.

## Remaining requirement

This branch finds no universal divisibility mechanism in module exhaustion, the ordinary ribbon category, or the known rank-one factorization theorem. Its concrete result is a sharper specification of what a successful holomorphic argument must retain:

* The positive conformal grade, which ordinary category dimension and ordinary Zhu reduction discard.
* The actual vacuum section, which is additional data beyond its universal line and connection.
* A single integral source compatible with both that section and the complete selected sewing evaluation, or an actual integer-valued index with the same scalar.

These conditions neither assume a perfect critical pairing nor impose false coefficientwise Fourier integrality. Constructing such a source from holomorphicity remains open. The affine boundary shows that local VOA identities alone cannot replace it; the lattice lemma shows that rank-one normalization alone cannot replace it either.
