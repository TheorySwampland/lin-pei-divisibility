# A finite criterion on the conformal base

**Continuation update, 2026-10-24.** The [socle-bosonization argument](socle-bosonization.md), combined with the established spectral-flow obstruction, now proves [CFT type of every standing holomorphic completion and its étale subextension](holomorphic-completion-cft.md). This supersedes the completion-vacuum gap mentioned below. The earlier calculations retain their stated scope; the new author proof has not received independent review, and Lin–Pei divisibility remains unresolved.

Research date: 2026-10-23. This continuation from `516ca1c` reread the [entry](../ENTRY.md) in full. It uses the accepted [weight-two detector theorem](maximal-torus-detector.md) and develops the positive-base route through finite Zhu data and a multiplication-compatible operator action. The main new sufficient condition is a finite invariant calculation in the original base's \(C_2\)-algebra. No low-weight generation condition on the completion is required. The unrestricted completion theorem and Lin–Pei divisibility remain open. These are author derivations, without a separate review.

## The new base criterion

Keep the original conformal inclusion \(U\subset H\), with \(U\) strongly rational of CFT type, all its simple-module weights nonnegative, and \(H\) the proposed simple nonnegative holomorphic completion. Its local weight-zero Frobenius algebra is \(B=H_0\), with normalized functional \(\lambda(1)=1\). Let

\[
\mathcal Z_0=A(U)/([\omega]),\qquad
\mathscr L=\operatorname{image}_{\mathcal Z_0}(U_1\oplus U_2),
\qquad J=\mathcal Z_0\mathscr L.
\tag{1}
\]

The left ideal \(J\) is contained in the kernel of the vacuum character \(\varepsilon\). If it equals that kernel, then \(H_0=\mathbb C1\).

Here is an actual finite sufficient condition for that equality. Choose any semisimple Lie subalgebra \(\mathfrak g\subseteq U_1\), and put

\[
R_U=U/C_2(U),\qquad
I=(\overline{U_1},\overline{U_2})\subseteq R_U.
\tag{2}
\]

Then

\[
\boxed{(R_U/I)^{\mathfrak g}=\mathbb C1
\quad\Longrightarrow\quad J=\ker\varepsilon
\quad\Longrightarrow\quad H_0=\mathbb C1.}
\tag{3}
\]

The [relative Zhu separation note](relative-zhu-vacuum-separation.md) gives the full proof. Its finite comparison is a \(\mathfrak g\)-equivariant surjection

\[
R_U/I\twoheadrightarrow\operatorname{gr}(\mathcal Z_0/J).
\tag{4}
\]

On the quotient, left multiplication by a current \(x\) equals its adjoint action, since the right product by \(x\) lies in \(J\). Thus this action preserves the filtration. Exactness of finite-dimensional \(\mathfrak g\)-invariants and semisimplicity of \(\mathcal Z_0\) give

\[
1+\sum_{i\ne0}(\dim K_i)^2
\le\dim(R_U/I)^{\mathfrak g},
\qquad K_i=\{v\in T_i:\mathscr Lv=0\},
\tag{5}
\]

where \(T_i\) ranges over the zero-weight simple Zhu tops. In particular (3) rules out every nonvacuum \(K_i\). It allows higher classes in \(R_U/I\), provided the entire finite quotient has no further invariant vectors; invariant products must also be included in this check.

## Why a non-CFT extension supplies the forbidden vector

Let \(\eta:B\to\mathbb C\) be the residue character and let the socle generator \(s\) satisfy

\[
\beta(s,a)=\eta(a),\qquad \lambda(s)=1.
\tag{6}
\]

Under the non-CFT alternative, \(s^2=0\) and \(\eta(s)=0\). All zero modes from \(U_1\oplus U_2\) preserve \(\operatorname{rad}B\) by the accepted detector theorem. Their invariant-form adjoints remain in the same low-weight span, because \(U\) is of strong CFT type. Both operators and adjoints kill the vacuum. They consequently annihilate the socle line as well. Hence

\[
w=s-1\in\ker\lambda,\qquad \mathscr Lw=0,
\qquad \eta(w)=-1,\qquad \beta(w,w)=-1.
\tag{7}
\]

This is more than an invariant vector. For the low-mode algebra \(\mathscr S=\langle1,\mathscr L\rangle\), the map

\[
v\longmapsto-\eta(v)w
\tag{8}
\]

splits a copy of its vacuum character inside the nonvacuum \(U\)-isotypic complement. Thus some nonvacuum zero-weight \(U\)-top occurring in \(H\) must contain a split vacuum summand after restriction to \(\mathscr S\). Excluding only these split summands is already sufficient; the left-ideal condition in (3) is a stronger, finite test.

The same note gives an explicit current-Casimir projector when every relevant nonvacuum top has no \(\mathfrak g\)-singlets, and a separate sufficient condition using Poisson generation of \(\operatorname{gr}\mathcal Z_0\) by the low images. These conditions concern the base action rather than strong generation of \(H\).

There is also a useful reduction for the separately pursued higher-detector problem. The vacuum Zhu idempotent is \(\mathfrak g\)-invariant. Exactness of invariants supplies a finite-weight \(\mathfrak g\)-invariant state of \(U\) representing it. Subtract its vacuum part. Its mixed socle trace is still one, while its weight-one and weight-two components contribute zero by (7). Therefore some homogeneous \(\mathfrak g\)-singlet state of weight at least three is an actual base detector. Independently, (5) forces a positive-degree invariant class in \(R_U/I\), also of degree at least three. These two existence statements do not identify the corresponding vectors or solve the higher-mode problem.

## What finite Zhu data say about ground-state sewing

The [zero-weight Zhu bridge](zero-weight-zhu-bridge.md) makes two separate finite obstructions explicit. Let \(e\) select the zero-conformal-weight central blocks of \(A(U)\), and write \(Q=eA(U)e\). For a zero-weight module \(X\), the quotient

\[
D_X=eA(X)e\big/\bigl(Q\cdot\operatorname{image}(X_0)\cdot Q\bigr)
\tag{9}
\]

measures three-point intertwining operators invisible on all three ground spaces, using the rational Frenkel–Zhu bimodule theorem with its precise hypotheses.

Compression to \(e\) also omits an intermediate bimodule summand whose \((j,i)\)-multiplicity is

\[
\sum_{h_k>0}N_{Xk}^{j}N_{Yi}^{k}.
\tag{10}
\]

Its universal vanishing for zero-weight \(X,Y\) is equivalent to fusion closure of the zero-weight simple objects, and to zero degree for every zero-weight external four-point bundle. The physical boundary degree weights the same summands by \(h_k\). Finite semisimplicity does not remove either (9) or (10), and the abstract bimodule comparison is not being identified with a physical sewing tensorator.

## The matrix action and its base

The [matrix weak-Hopf note](matrix-weak-hopf-bridge.md) constructs the multiplication-compatible action sought in the earlier proposal, but over the physical base \(B\). Set

\[
E=\operatorname{End}_{\mathbb C}(B),\qquad P(b)=\lambda(b)1.
\tag{11}
\]

The coproduct over \(B\) is characterized by

\[
\Delta_B(T)(x,y)=T(xy),\qquad \epsilon_B(T)=T(1).
\tag{12}
\]

It gives a bialgebroid action on \(M_r(B)\), entrywise, and realizes \(P(bI_r)=\lambda(b)I_r\) exactly. Its finite representation category is tensor equivalent to \(\operatorname{Vec}\): modules are \(B\otimes V\), with tensor product over \(B\) and simple tensor unit \(B\). Thus a semisimple total operator algebra and a pseudounitary fusion representation category do not imply that the physical base is separable.

The attempt to convert (12) using the physical Frobenius Casimir fails at the coproduct of the unit. If \(d=\dim B>1\), its image \(D\in E\otimes_{\mathbb C}E\) satisfies

\[
D^2=d\,M_s\otimes M_s\ne0,\qquad D^3=0.
\tag{13}
\]

It is therefore not an idempotent, as a weak-Hopf unit coproduct would have to be. Matrix amplification leaves this base and its nilpotent Frobenius index unchanged.

The same note proves an exact eligibility criterion for a genuine connected pseudounitary weak-Hopf action on some \(M_r(B)\): it exists precisely when an action on a complex matrix algebra exists, equivalently when the dual fusion category has an ordinary fiber functor and the weak Hopf algebra is coconnected. Allowing its presentation to vary, this requires Morita equivalence to an ordinary semisimple Hopf representation category and in particular integrality. Such action existence is independent of \(B\); the canonical extension acts trivially on the \(B\)-factor and cannot implement \(P\) unless \(B=\mathbb C\).

## Remaining input

The new positive conclusion is the base criterion (3), together with the weaker split-vacuum exclusion in (8). A non-CFT completion would require an additional invariant in the finite quotient (2), a split low vacuum summand in a nonvacuum top, and a higher base-current singlet detector. These conditions narrow the remaining actual VOA data without assuming global monodromy unitarity.

The finite Zhu bridge does not yet prove generic ground-state generation, and the explicit bialgebroid action does not convert to a weak-Hopf action over a separable base. Establishing one of these missing physical compatibilities, or excluding the remaining invariant detector, is still needed for the unrestricted conclusion.

## Continuation

The [actual-extension continuation](extension-ground-obstruction.md) sharpens the higher detector to a first even Virasoro-primary vacuum-channel coefficient of weight at least four, with a primary dual detector and a necessary additional degree-one module direction. It also computes the nonlocal ground channels discarded by local induction and their positive return multiplicity, and excludes the natural envelope, corner, and derived attempts to transfer the physical projector to a separable base. These are further restrictions on the surviving non-CFT alternative, not an unrestricted exclusion.
