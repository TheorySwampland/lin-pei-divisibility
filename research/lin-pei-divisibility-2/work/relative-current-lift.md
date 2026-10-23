# A relative criterion for lifting a torus derivation

Research date: 2026-10-23. The entry was read in full for this continuation. This note proves the relative separability step and reduces the current-lifting problem to one finite linear system on the original conformal base. It also shows that only a restricted class of conformal coefficient derivations is relevant. The required linear-system solvability is not proved. These are author derivations, without a separately commissioned review.

## Setup

Use the completion and deformation in [the vacuum-regularity note](holomorphic-vacuum-regularity.md#the-socle-current-and-its-missing-limit). The original inclusion

\[
U\subset H
\]

is conformal for \(\omega\), where \(U\) is strongly rational of CFT type and \(H\) is a finite connected étale algebra object \(A\) in \(\operatorname{Rep}(U)\). The completion is simple, rational, self-contragredient, \(C_2\)-cofinite, holomorphic, and nonnegatively integrally graded. Its original invariant functional \(\lambda\) on \(B=H_0\) is normalized by \(\lambda(1)=1\). Under the non-CFT alternative, choose a socle generator \(b\) with \(\lambda(b)=1\), and a current \(u\in H_1\) satisfying

\[
L_1u=1-b,\qquad D=u_0,\qquad Db=-b,
\qquad D\omega=\frac12T^2b.
\tag{1}
\]

The critical conformal vector is

\[
\omega_* =\omega+\frac12T^2b,
\qquad D\omega_*=0,\qquad L_1^*u=1.
\tag{2}
\]

Let \(E\) be a rational semisimple derivation conformal for \(\omega_*\), obtained from the torus construction in [the torus-lifting note](current-torus-lift.md), with

\[
Eb=mb,\qquad m\ne0.
\tag{3}
\]

For a cocharacter generator, \(m\) is an integer. A rational multiple also suffices. Choosing \(E\) in the Lie algebra of the Zariski closure of \(\exp(\mathbb CD)\) gives \([E,D]=0\), since this closure is commutative.

All zero modes below refer to the unchanged vertex-algebra multiplication. Both conformal vectors have the same \(L_0\), so the subspace \(H_1\) is also unchanged.

## The relative separability lemma

**Lemma.** Every grading-preserving vertex-algebra derivation \(\delta:H\to H\) that annihilates \(U\) is zero.

**Proof.** The derivation identity gives

\[
[\delta,Y(a,z)]=Y(\delta a,z)=0
\qquad(a\in U),
\]

so \(\delta\) is a morphism of \(U\)-modules. The VOA derivation identity, applied to the extension intertwining operator, is precisely

\[
\delta\mu
=\mu(\delta\otimes\mathrm{id}_A)
+\mu(\mathrm{id}_A\otimes\delta),
\tag{4}
\]

where \(\mu:A\otimes A\to A\) is the multiplication in \(\operatorname{Rep}(U)\). Equality of these morphisms follows from equality of the corresponding intertwining operators.

Let \(\sigma:A\to A\otimes A\) be an \(A\)-bimodule splitting of \(\mu\), and set

\[
e=\sigma\eta:\mathbf1\longrightarrow A\otimes A,
\qquad \mu e=\eta.
\]

The bimodule property is the centrality relation

\[
(a\otimes1)e=e(1\otimes a).
\tag{5}
\]

Here and below, element notation is shorthand for the corresponding morphism identity; no fiber functor or literal element expansion of \(A\) is assumed. Set

\[
c=\mu(\mathrm{id}_A\otimes\delta)e
\in\operatorname{Hom}_{\operatorname{Rep}(U)}(\mathbf1,A).
\]

Applying \(\mu(\mathrm{id}_A\otimes\delta)\) to (5), using (4) on the second factor on the right, gives

\[
ac=ca+\delta(a).
\]

Connectedness says \(\operatorname{Hom}(\mathbf1,A)=\mathbb C\eta\). Thus \(c\) is a scalar multiple of the unit, and \(\delta(a)=ac-ca=0\). This proves the lemma. In fact, connectedness and separability suffice; commutativity was not used in this last argument. \(\square\)

The same argument shows that \(\operatorname{Aut}_U(H)\) is finite. It is an algebraic group inside the units of the finite-dimensional algebra \(\operatorname{End}_U(H)\), and its Lie algebra is zero by the lemma. In characteristic zero this gives a zero-dimensional algebraic group.

## An exact finite linear criterion

Choose a finite homogeneous generating subspace \(S\subset U\), including \(\omega\), and a homogeneous basis \(s_1,\ldots,s_r\) of \(S\). Such an \(S\) exists by finite generation of \(U\). Define the finite-dimensional linear map

\[
\Phi_S:H_1\longrightarrow\bigoplus_{j=1}^rH_{\operatorname{wt}(s_j)},
\qquad
h\longmapsto(h_0s_j)_{j=1}^r.
\tag{6}
\]

For every grading-preserving vertex-algebra derivation \(E\) of \(H\), the following are equivalent:

1. \(E=h_0\) on all of \(H\) for some \(h\in H_1\).
2. The finite linear system

    \[
    \Phi_S(h)=(Es_j)_{j=1}^r
    \tag{7}
    \]

    has a solution.

Indeed, a solution makes \(E-h_0\) vanish on the generating space \(S\). Both maps are vertex-algebra derivations, so their difference vanishes on \(U\). The relative separability lemma then makes the difference vanish on \(H\). The converse is immediate.

In particular, no separate checks on arbitrarily high modes are needed after solving (7). This is an exact criterion for a fixed \(H\) and \(E\), rather than an assertion that the linear map (6) is surjective.

If \(E\) is the rational semisimple critical derivation in (3), a solution inherits these properties because its zero mode equals \(E\). Critical conformality and skew symmetry give

\[
0=h_0\omega_*=-\frac12T^2L_1^*h.
\]

Since \(\ker(T^2|_B)=\mathbb C1\), write \(L_1^*h=a1\). The critical invariant functional, normalized by \(\lambda_*(b)=1\), then gives

\[
m=\lambda_*(h_0b)
=-\lambda_*((L_1^*h)b)=-a.
\tag{8}
\]

Thus the lifted current has nonzero scalar anomaly \(L_1^*h=-m1\). Rescaling by \(-1/m\) produces anomaly \(1\) while preserving rational semisimplicity. The remaining scalar-level normalization and spectral-flow argument are recorded separately in [the background-current note](background-current-spectral-flow.md).

## Reduction to the original conformal structure

The derivation needing a coefficient theorem can be made conformal for the original base explicitly. Set

\[
F=E+mD.
\tag{9}
\]

Equations (1)–(3) give

\[
E\omega=-\frac m2T^2b,
\qquad F\omega=0,
\qquad Fb=0.
\tag{10}
\]

Consequently \(F\) is an original conformal derivation of \(H\), and its restriction \(F|_U:U\to H\) is a conformal coefficient derivation: it preserves the grading and annihilates \(\omega\). With the above choice of \(E\), it also satisfies

\[
[F,D]=0.
\tag{11}
\]

The lifting criterion can therefore be written with the smaller current domain

\[
P_0=\ker(L_1:H_1\to H_0),
\]

as

\[
\text{find }h\in P_0\text{ such that }
h_0s_j=Fs_j\quad(1\le j\le r).
\tag{12}
\]

If (12) holds, the relative lemma gives \(F=h_0\) on \(H\), and hence

\[
E=(h-mu)_0.
\tag{13}
\]

Conversely, if \(E=v_0\) for some \(v\in H_1\), then \(F=(v+mu)_0\). This current automatically belongs to \(P_0\). To see this, original conformality gives \(T^2L_1(v+mu)=0\), so \(L_1(v+mu)\) is scalar. The invariant functional vanishes on \(L_1H_1\), while \(\lambda(1)=1\); that scalar is therefore zero. Thus (12) is equivalent to the desired lift, not merely sufficient.

Every original conformal derivation fixes \(b\), independently of (10). Indeed, its exponential preserves the original invariant form because that form is unique and its vacuum norm is normalized to \(1\). Its infinitesimal action is therefore skew-adjoint. It preserves the one-dimensional socle, and applying the invariant functional shows that its eigenvalue on \(b\) is zero.

## The restricted coefficient hypothesis

Define

\[
\operatorname{Der}_{\mathrm{conf}}(U,H)
=\{f:U\to H:
f\text{ is a grading-preserving vertex derivation and }f(\omega)=0\},
\]

and

\[
Z_{\mathrm{conf}}(U,H)
=\{h_0|_U:h\in P_0\}.
\]

For the present argument it is enough that the single class

\[
[F|_U]\in
\operatorname{Der}_{\mathrm{conf}}(U,H)/Z_{\mathrm{conf}}(U,H)
\tag{14}
\]

vanish. A reusable sufficient hypothesis is that all restrictions to \(U\) of original conformal derivations of \(H\) commuting with \(D\) belong to \(Z_{\mathrm{conf}}(U,H)\). This involves only one coefficient module \(H\), only conformal derivations, and only derivations extending to the specified completion and centralizing the already constructed current. It is weaker than a general theorem for arbitrary coefficient modules and arbitrary grading-preserving derivations.

The finite \(U\)-branching of \(H\) further localizes the coefficient requirement. Projection to each irreducible \(U\)-summand takes a coefficient derivation to a coefficient derivation, and zero-mode derivations decompose in the same way. If \(N\) is the largest weight of a vector in \(S\), a summand with lowest weight greater than \(N\) receives zero from \(F|_S\); its entire coefficient derivation is then zero by generation. Only the branching summands visible at the finite generating weights can contribute to (14).

[Qi, *First cohomologies of affine, Virasoro and lattice vertex operator algebras*](https://arxiv.org/html/2108.06566), establishes zero-mode innerness for those three classes of base VOA with the indicated module coefficients. It supplies no theorem for an arbitrary strongly rational base that would automatically kill (14). The relative criterion here is an algebraic reduction, not a resolution of that missing coefficient statement.

## The remaining limitation

Separability applies once subtraction of a current makes the derivation annihilate \(U\). Before that point, a torus action on \(H\) can move the embedded copy of \(U\), and its infinitesimal restriction is not a morphism in the fixed category \(\operatorname{Rep}(U)\). Rigidity of the connected étale algebra object by itself therefore does not show that (7), or equivalently (12), is solvable.

The result isolates a finite, relative sufficient condition for the torus lift. It does not establish that condition for all completions in the research problem. Its proof does not use a criterion formulated directly through the action of \(b_1\) on \(H_2\).
