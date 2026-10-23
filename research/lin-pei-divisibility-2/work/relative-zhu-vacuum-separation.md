# Relative separation of the vacuum Zhu block

**Continuation update, 2026-10-24.** The [socle-bosonization argument](socle-bosonization.md), combined with the established spectral-flow obstruction, now proves [CFT type of every standing holomorphic completion and its étale subextension](holomorphic-completion-cft.md). This supersedes the completion-vacuum gap mentioned below. The earlier calculations retain their stated scope; the new author proof has not received independent review, and Lin–Pei divisibility remains unresolved.

Research date: 2026-10-23. This continuation from commit 516ca1c reread the [entry](../ENTRY.md). It uses the accepted [maximal-torus detector theorem](maximal-torus-detector.md), which makes every weight-two zero mode preserve the radical of the prospective holomorphic vacuum algebra. The new conclusion is relative to the original CFT-type base: a non-CFT completion would force a split copy of the vacuum character in the low-weight restriction of a nonvacuum zero-weight Zhu top. A finite invariant quotient of the base's \(C_2\)-algebra gives a sufficient condition excluding this. No generation condition on the completion is imposed. These are author derivations, without a separate review pass.

## The zero-energy algebra of the base

Let \(U\subset H\) be the original conformal inclusion. The base \(U\) is strongly rational and of CFT type; all its irreducible modules have nonnegative lowest weight. The connected étale extension contains \(U\) with multiplicity one. The completion \(H\) is simple, regular, self-contragredient, nonnegative and holomorphic, with

\[
B=H_0,\qquad \beta(a,b)=\lambda(ab),\qquad \lambda(1)=1.
\tag{1}
\]

Here \(\lambda\) is the normalized \(U\)-vacuum projection. Write \(\mathfrak m=\operatorname{rad}B\) and let \(\eta:B\to\mathbb C\) be the residue character.

Use the finite semisimple algebra

\[
\mathcal Z_0=A(U)/([\omega]).
\tag{2}
\]

Since \([\omega]\) is central and acts on an irreducible top by its lowest conformal weight, the simple \(\mathcal Z_0\)-modules are precisely the tops \(T_i\) of the irreducible \(U\)-modules with lowest weight zero. Label the vacuum top \(T_0=\mathbb C\), and denote its character by \(\varepsilon\).

Let

\[
\mathscr L=\operatorname{image}_{\mathcal Z_0}(U_1\oplus U_2),
\qquad
\mathscr S=\langle1,\mathscr L\rangle,
\qquad
J=\mathcal Z_0\mathscr L.
\tag{3}
\]

Thus \(\mathscr S\) is a unital associative subalgebra and \(J\) is a left ideal. Every element of \(\mathscr L\) kills the vacuum top, so \(J\subseteq\ker\varepsilon\). Neither semisimplicity of \(\mathscr S\) nor generation of \(\mathcal Z_0\) by \(\mathscr L\) is assumed.

The \(\mathcal Z_0\)-module \(B\) splits as

\[
B=\mathbb C1\oplus W,\qquad W=\ker\lambda,
\tag{4}
\]

and \(W\) is a sum of nonvacuum zero-weight tops. Only those tops occurring in \(H\) need be considered for the extension-specific criteria below.

## A split vacuum character forced by the socle

Assume \(\dim B>1\). Let \(s\in B\) be characterized by

\[
\beta(s,a)=\eta(a)\qquad(a\in B).
\tag{5}
\]

Then \(s\) spans the socle, \(s\in\mathfrak m\), \(s^2=0\), and \(\lambda(s)=1\).

The accepted detector theorem gives

\[
o(U_1\oplus U_2)\mathfrak m\subseteq\mathfrak m.
\tag{6}
\]

The same is true for the adjoints of these operators. Indeed, strong CFT type gives \(L_1U_1=0\), and the invariant-form adjoint identities are

\[
o(a)^\dagger=-o(a)\quad(a\in U_1),\qquad
o(f)^\dagger=o(f)+o(L_1f)\quad(f\in U_2).
\tag{7}
\]

The possible \(L_1^2f\) term is zero because \(L_1U_1=0\). Hence both an operator in \(\mathscr L\) and its adjoint preserve \(\mathfrak m\). They therefore preserve

\[
\mathfrak m^\perp=\mathbb Cs.
\tag{8}
\]

Every operator in (7) kills \(1\). Pairing its action on \(s\) with \(1\), and using \(\lambda(s)=1\), shows

\[
\mathscr Ls=0.
\tag{9}
\]

Consequently

\[
w=s-1\in W,\qquad
\mathscr Lw=0,\qquad
\eta(w)=-1,\qquad
\beta(w,w)=-1.
\tag{10}
\]

Moreover \(\eta\) intertwines the \(\mathscr S\)-action with the vacuum character: for \(\ell\in\mathscr L\), (6) and \(\ell1=0\) imply \(\eta(\ell a)=0\). Therefore

\[
\pi_W:W\longrightarrow W,\qquad
\pi_W(v)=-\eta(v)w
\tag{11}
\]

is an \(\mathscr S\)-linear idempotent with image \(\mathbb Cw\).

**Relative split-vacuum theorem.** If \(H_0\ne\mathbb C1\), then \(W|_{\mathscr S}\) contains the vacuum character as a direct summand. In particular, at least one nonvacuum zero-weight top \(T_i\) occurring in \(H\) has a split vacuum summand after restriction to \(\mathscr S\).

For the last assertion, decompose the inclusion and retraction of \(\mathbb Cw\) across the finitely many simple \(\mathcal Z_0\)-summands of \(W\). Their composite is nonzero, so at least one component has a nonzero composite. This supplies a split vacuum summand in that \(T_i\).

Equivalently, a sufficient condition for \(H_0=\mathbb C1\) is that, for every such nonvacuum \(T_i\), the evaluation pairing

\[
\operatorname{Hom}_{\mathscr S}(\mathbb C_\varepsilon,T_i)
\otimes
\operatorname{Hom}_{\mathscr S}(T_i,\mathbb C_\varepsilon)
\longrightarrow\mathbb C
\tag{12}
\]

be zero. This condition allows nonsplit invariant vectors. It is weaker than requiring that there be no common vector annihilated by the low zero modes.

## A left-ideal criterion

Put

\[
K_i=\{v\in T_i:\mathscr Lv=0\},
\qquad Q=\mathcal Z_0/J.
\tag{13}
\]

A map of left \(\mathcal Z_0\)-modules \(Q\to T_i\) is determined by the image of \(1+J\), and that image can be any element of \(K_i\). Semisimplicity therefore gives

\[
Q\cong\bigoplus_i T_i\otimes K_i^*.
\tag{14}
\]

The vacuum contributes exactly one copy. It follows that

\[
J=\ker\varepsilon
\quad\Longleftrightarrow\quad
Q\cong\mathbb C_\varepsilon
\quad\Longleftrightarrow\quad
K_i=0\text{ for every }i\ne0.
\tag{15}
\]

Any of these conditions implies \(H_0=\mathbb C1\), by (10). They require only a vacuum-separating left ideal in the zero-energy block of the base. They do not require all of \(\mathcal Z_0\), or the Zhu algebra of \(H\), to be generated in low weights.

The same statement may be restricted to the semisimple quotient of \(\mathcal Z_0\) supported on the zero-weight \(U\)-constituents of a particular extension. Thus the criterion can exclude a specified algebra object without excluding every zero-weight module of the base.

## A finite \(C_2\)-invariant criterion

Choose any semisimple Lie subalgebra \(\mathfrak g\subseteq U_1\). Let

\[
R_U=U/C_2(U),\qquad
I=(\,\overline{U_1},\overline{U_2}\,)\subset R_U,
\tag{16}
\]

where \(I\) is the commutative algebra ideal generated by the indicated images. The zero-mode action of \(\mathfrak g\) preserves \(I\).

**Theorem.** If

\[
\boxed{(R_U/I)^{\mathfrak g}=\mathbb C1,}
\tag{17}
\]

then \(J=\ker\varepsilon\). Consequently every eligible holomorphic completion over \(U\) has \(H_0=\mathbb C1\).

Give \(\mathcal Z_0\) and \(Q\) the conformal-weight filtration. The usual filtered Zhu construction supplies a surjection

\[
R_U\twoheadrightarrow\operatorname{gr}A(U)
\twoheadrightarrow\operatorname{gr}\mathcal Z_0;
\tag{18}
\]

see [Arakawa–Moreau, Lemma 5.11](https://www.imo.universite-paris-saclay.fr/~anne.moreau/CEMPI-arc_space-vertex_algebras.WEB_VERSION.pdf). Since the initial left ideal of \(J\) contains the commutative ideal generated by the low symbols, (18) induces a graded surjection

\[
R_U/I\twoheadrightarrow\operatorname{gr}Q.
\tag{19}
\]

This is \(\mathfrak g\)-equivariant. To see why the left action of \(x\in\mathfrak g\) preserves the filtration of \(Q\), write

\[
x\cdot(a+J)=[x,a]+J,
\tag{20}
\]

since \(ax\in J\). Zhu's commutator formula for a weight-one state gives \([x,a]=[x_0a]\), which preserves conformal weight. Thus (20) is the ordinary zero-mode \(\mathfrak g\)-action on the associated graded.

All spaces are finite-dimensional. Exactness of invariants for the semisimple Lie algebra gives

\[
\dim Q^{\mathfrak g}
=\dim(\operatorname{gr}Q)^{\mathfrak g}
\le\dim(R_U/I)^{\mathfrak g}.
\tag{21}
\]

On the other hand, (14) implies

\[
\dim Q^{\mathfrak g}
=\sum_i(\dim T_i^{\mathfrak g})(\dim K_i).
\tag{22}
\]

Here \(K_i\subseteq T_i^{\mathfrak g}\), and the vacuum contributes one. If any nonvacuum \(K_i\) were nonzero, the right side would be at least two. Equations (17) and (21) therefore force all such \(K_i\) to vanish, proving the theorem.

The same proof gives the quantitative obstruction

\[
\boxed{
1+\sum_{i\ne0}(\dim K_i)^2
\le\dim(R_U/I)^{\mathfrak g}.
}
\tag{23}
\]

In particular, a non-CFT completion forces \(\dim(R_U/I)^{\mathfrak g}\ge2\). Since the quotient has only the vacuum in degree zero and its degrees one and two vanish, it must contain a nonzero \(\mathfrak g\)-invariant class of degree at least three. Exactness of invariants permits a \(\mathfrak g\)-invariant state representative in \(U\).

Condition (17) concerns the invariant subspace of the entire finite quotient, including invariant products of higher generators. It does not merely ask whether a chosen generating list contains a singlet. It also does not require \(R_U/I=\mathbb C\): higher classes can survive in nontrivial \(\mathfrak g\)-representations without invariant vectors. For example, the finite graded algebra \(\mathbb C\oplus V\), with \(V^2=0\) and \(V^{\mathfrak g}=0\), illustrates this distinction. This last algebra is only a strictness illustration, not a claimed VOA realization.

## An explicit projector from a current Casimir

There is a direct actual-state criterion that allows arbitrary higher-weight generators of \(U\) and \(H\). Suppose a semisimple \(\mathfrak g\subseteq U_1\) has

\[
T_i^{\mathfrak g}=0
\tag{24}
\]

for every nonvacuum zero-weight top occurring in \(H\).

Choose positively normalized invariant forms on the simple factors of \(\mathfrak g\), and let \(C_{\mathfrak g}\) be the sum of their quadratic Casimirs. Finite-dimensional \(\mathfrak g\)-modules are completely reducible, and the Casimir has a strictly positive eigenvalue on every nontrivial irreducible constituent. Thus it acts by zero on \(\mathbb C1\) and invertibly on \(W\).

For dual bases \(x_a,x^a\), the state

\[
c_{\mathfrak g}=\sum_a (x_a)_{-1}x^a\in U_2
\tag{25}
\]

realizes this Casimir on every Zhu top. Indeed,

\[
[c_{\mathfrak g}]
=\sum_a[x_a]*[x^a],
\tag{26}
\]

because the sum of the current commutator corrections is zero. Let \(\Lambda\) be its finite set of nonzero eigenvalues on \(W\). Then

\[
\boxed{
P_U
=\prod_{\mu\in\Lambda}
\left(1-\frac{o(c_{\mathfrak g})}{\mu}\right)
\quad\text{on }B.
}
\tag{27}
\]

Here \(P_U(a)=\lambda(a)1\). The right side preserves \(\mathfrak m\), whereas \(P_U(s)=1\) under the non-CFT alternative. This is a contradiction.

The positivity used in this Casimir calculation is ordinary finite-dimensional semisimple Lie representation theory, not a positive Hermitian form on the VOA. Condition (24) is additional; nonnegative conformal weights alone have not established it.

## A Poisson-generation alternative

A different sufficient condition is that \(\operatorname{gr}\mathcal Z_0\) be generated as a Poisson algebra by the images of \(U_1\oplus U_2\). The associated graded of \(\mathscr S\), with its induced filtration, is a Poisson subalgebra: products lift to products and Poisson brackets lift to commutators in \(\mathscr S\). Hence this condition gives

\[
\operatorname{gr}\mathscr S=\operatorname{gr}\mathcal Z_0,
\qquad \mathscr S=\mathcal Z_0.
\tag{28}
\]

In particular the vacuum central idempotent belongs to \(\mathscr S\). A sufficient input for (28) is Poisson generation of \(R_U\) by its low images, but generation may hold only after the zero-energy specialization. Poisson generation permits higher leading classes obtained by brackets; it is not restricted to commutative generation by low classes.

This alternative is independent of the invariant argument (17), which needs neither whole-Zhu generation nor semisimplicity of the low subalgebra.

## What is not automatic

The common-kernel criterion is weaker than constructing the projector inside the low algebra. For a finite-dimensional low image acting on \(B=\mathbb C\oplus W\), the exact projector condition is

\[
P_U\in\mathscr S
\quad\Longleftrightarrow\quad
\mathbb C_\varepsilon
\text{ does not occur among the composition factors of }W|_{\mathscr S}.
\tag{29}
\]

For the converse, lift the primitive idempotent for \(\varepsilon\) from the semisimple quotient of \(\mathscr S\). Applying that idempotent is an exact functor; if the relevant composition factor is absent, it kills \(W\) and acts by one on \(\mathbb C1\).

The distinction from (15) occurs even with adjoint closure. In

\[
\mathcal A=\mathbb C\oplus\operatorname{Mat}_3(\mathbb C),
\quad
T=\operatorname{diag}(1,0,1),\quad
N=E_{12}+E_{23},
\tag{30}
\]

take low elements \((0,T),(0,N)\). Their common kernel on \(\mathbb C^3\) is zero, so the generated left ideal is the nonvacuum matrix block. But their unital algebra is upper triangular and has the vacuum character as the middle composition factor; it does not contain \((1,0)\). Both matrices are selfadjoint for the reversal-matrix bilinear form. This is a finite-algebra distinction, not a VOA counterexample.

Likewise, reduced associated-variety support alone loses the needed multiplicity. For any \(d>2\), the semisimple algebra \(\mathbb C\oplus\mathbb C\) can be filtered by \(F_r=\mathbb C1\) for \(r<d\) and \(F_d=\mathbb C\oplus\mathbb C\). Its associated graded is \(\mathbb C[t]/(t^2)\), with \(t\) in degree \(d\) and zero Poisson bracket. Its reduced support is one point, while two simple characters remain invisible in degrees one and two. Thus \(C_2\)-cofiniteness or point support does not itself prove (15), (17), or (28).

The new relative criteria isolate finite additional input on the original base. The general case remains open when a nonvacuum zero-weight top admits a split low vacuum character and the finite invariant quotient in (17) has further singlets.
