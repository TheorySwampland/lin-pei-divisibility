# The conformal base and charged sewing

Research date: 2026-10-23. This continuation from `08d0b24` reread the [entry](../ENTRY.md) in full. It uses the accepted [all-genus vacuum vanishing](vacuum-sewing-charge.md), the [invariant-form line](vacuum-volume-line.md) and the [charged-probe calculation](charged-vacuum-probe.md). The main new result is a conditional strict-positivity theorem: unitarizable four-point monodromy on the zero-weight base modules excludes every nonvacuum zero-weight module. The additional monodromy hypothesis is not deduced from pseudounitarity. Exact projection and trace identities also locate the failure of an attempted proof by categorical separability. These are author derivations, without a separate review; the unrestricted holomorphic vacuum condition and Lin–Pei divisibility remain open.

## Standing hypothesis

Let \(U\) be the strongly rational CFT-type conformal base. Every simple ordinary \(U\)-module has nonnegative lowest weight, and its canonical modular tensor category \(\mathcal C\) is pseudounitary. Let \(H\) be a connected étale holomorphic extension, with normalized nondegenerate invariant form \(\beta_H\), at its original conformal vector:

\[
U\subset H,\qquad \beta_H(1,1)=1,\qquad
A=H\in\mathcal C,\qquad d_A=\dim_{\mathcal C}A>0.
\tag{1}
\]

Write \(B=H_0\), \(\lambda(a)=\beta_H(a,1)\), and \(\rho:B\to\mathbb C\) for the residue character of the local commutative Frobenius algebra \(B\). Under the non-CFT alternative, the earlier conformal-deformation argument proves that every connected scalar vacuum sewing series of genus at least two vanishes. It proves this at the original conformal vector as well as at the critical one. The original conformal inclusion in (1) is essential for the projection calculations below; the critical deformation does not preserve that inclusion.

## A conditional strict-positivity theorem

**Theorem.** In addition to the assumptions on \(U\), suppose that the analytic four-point monodromy representation is unitarizable whenever all four external simple modules have lowest weight zero. Then every nonvacuum simple \(U\)-module has strictly positive lowest weight. In particular, every nonnegative integral connected étale extension of \(U\) is of CFT type.

Unitarizable here means that the full finite-dimensional space of intertwining blocks has a positive-definite Hermitian form invariant under its pure four-point monodromy. A unitary braided tensor realization of \(\mathcal C\) supplies this property. Unitarity of the genus-one \(S\)-matrix alone is not the stated hypothesis.

### Constant ground-state block

Fix four ground states of weight zero and collect their four-point intertwining functions into a vector \(f(z)\), with marked positions \(0,z,1,\infty\). In every collision channel, the local exponents are intermediate conformal weights plus nonnegative integers. They are nonnegative by the assumption on all \(U\)-modules. At infinity the coordinate change contributes no external-weight power, since all four selected states have weight zero. The ordinary intertwining expansions therefore make \(f\) bounded at \(0,1,\infty\).

Choose an invariant positive Hermitian form for its monodromy. The function \(\|f(z)\|^2\) is single-valued, subharmonic and bounded at each puncture. It extends subharmonically to \(\mathbb P^1\), where it is constant. In a local flat frame,

\[
\partial\bar\partial\|f\|^2=\|\partial f\|^2,
\tag{2}
\]

so every component of \(f\) is constant. This does not assert that ground-state evaluation is faithful on the full intertwiner space.

### A coherent zero-weight functor

Define \(F(X)=X_0\) on \(\mathcal C\). For the universal intertwiner, set

\[
t_{X,Y}:F(X)\otimes F(Y)\longrightarrow F(X\boxtimes Y),
\qquad
t_{X,Y}(a,b)=P_0\mathcal Y_{X,Y}(a,1)b.
\tag{3}
\]

Naturality is immediate. To prove associativity, pair the two candidate composites with an arbitrary weight-zero vector in the contragredient of a simple target. The resulting four external states have weight zero. The two iterated collision limits of their constant four-point function agree. Positive intermediate weights disappear in the respective collision limits; the remaining terms are exactly the two composites in (3). Ground vectors of the target contragredient separate the target's weight-zero space, so this proves associativity. It requires no faithfulness statement for evaluation of complete intertwiner spaces.

The vacuum identities give the unit constraint \(F(U)=\mathbb C\), and skew symmetry gives the braided constraint on the constant ground-state coefficients. Thus \(F\) is a normal braided lax monoidal functor. It is not assumed to be strong monoidal. The point of the monodromy argument is precisely to justify this coherence, which fails to follow from an isolated weight-zero projection without it.

### The representing algebra

Choose representatives \(X_i\) for the simple objects and put

\[
K=\bigoplus_i F(X_i)^*\otimes X_i,
\qquad F(X)\cong\operatorname{Hom}_{\mathcal C}(K,X).
\tag{4}
\]

The lax multiplication gives a cocommutative coalgebra \((K,\Delta_K,\epsilon_K)\). Since \(F(U)=\mathbb C\), choose the unique normalized map \(\eta_K:U\to K\) with \(\epsilon_K\eta_K=1\). Dualizing gives

\[
R=K^*,\qquad \mu_R=\Delta_K^*,\qquad
\iota_R=\epsilon_K^*,\qquad \epsilon_R=\eta_K^*.
\tag{5}
\]

This is a connected commutative algebra with \(\epsilon_R\iota_R=1\). Its pairing \(\epsilon_R\mu_R\) is nondegenerate. Indeed, its dual tensor is \(\Delta_K\eta_K\). Evaluating this tensor with maps \(K\to X_i\) and \(K\to X_i^*\), followed by categorical evaluation, is exactly the pairing obtained by applying (3) to the contragredient ground-state evaluation. That physical ground-state pairing is nondegenerate. It proves nondegeneracy on every simple multiplicity pair in (4).

Every constituent of \(R\) has lowest weight zero, so its twist is one. The resulting connected commutative Frobenius algebra is symmetric. Its Frobenius coproduct satisfies

\[
\mu_R\Delta_R=d_R\operatorname{id}_R,
\qquad d_R=\dim_{\mathcal C}R>0.
\tag{6}
\]

For completeness, \(\mu_R\Delta_R\) is an \(R\)-module endomorphism, hence a scalar because \(\operatorname{End}_R(R)=\operatorname{Hom}_{\mathcal C}(U,R)=\mathbb C\). Closing its Frobenius diagram computes the categorical dimension; the normalization \(\epsilon_R\iota_R=1\) identifies that scalar with \(d_R\). Pseudounitarity makes \(d_R\) positive. Therefore \(R\) is separable.

### The decisive idempotent

The connected étale algebra \(R\), with trivial twist and nonnegative integral grading, reconstructs a simple nonnegative VOA \(W_R\) extending \(U\), by the same extension correspondence used in the [completion construction](adjoint-core-sewing.md). Its physical weight-zero multiplication is the image of \(\mu_R\) under the coherent lax functor (3).

The Frobenius pairing identifies \(K\) with \(R\). Under this identification,

\[
(W_R)_0=F(R)\cong\operatorname{End}_{\mathcal C}(R),
\qquad
f*g=\mu_R(f\otimes g)\Delta_R,
\qquad
1_{(W_R)_0}=\iota_R\epsilon_R.
\tag{7}
\]

Consequently

\[
e=\frac1{d_R}\operatorname{id}_R
\quad\text{satisfies}\quad e*e=e.
\tag{8}
\]

If \(R\ne U\), then \(e\) differs from both zero and the unit \(\iota_R\epsilon_R\). A simple nonnegative VOA has no nontrivial idempotent in its weight-zero algebra. Therefore \(R=U\). Equation (4) now forces \(F(X_i)=0\) for every nonvacuum simple object, proving strict positivity.

The contrapositive is a concrete new reduction:

\[
\boxed{\text{A non-CFT completion forces nonunitarizable four-point monodromy}
\text{ among zero-weight base modules.}}
\tag{9}
\]

No theorem identifying pseudounitarity with the extra monodromy hypothesis is used. In particular, the theorem does not yet settle the unrestricted case.

## Projection onto the conformal base

There is an exact nonzero projection of the vanished scalar amplitude, without any monodromy assumption. Let

\[
\iota:U\hookrightarrow H,\qquad
\epsilon:H\to U,\qquad \epsilon\iota=\operatorname{id}_U,
\qquad P_U=\iota\epsilon.
\tag{10}
\]

The unit occurs once in the connected algebra \(A\), so this is the unique \(U\)-unit projector. The form \(\beta_H\) pairs each \(U\)-isotypic component with its dual and restricts to the normalized form of \(U\). Hence \(P_U\) is self-adjoint for \(\beta_H\). It commutes with every common Virasoro operator, and therefore with the finite-grade coordinate changes used in ordinary or square-bracket sewing.

For the inverse Gram tensor on any sewing grade,

\[
(P_U\otimes1)C_r^H=C_r^U,
\tag{11}
\]

with the right side embedded into \(H\otimes H\). Sphere correlators of \(H\) restricted to \(U\)-states are exactly those of \(U\). Self-sew a sphere at \(g\) pairs of punctures and insert \(P_U\) on one leg of every handle tensor. With identical local coordinates and the same removed central-charge prefactor, (11) proves the all-order identity

\[
\boxed{Z_{H;P_U,\ldots,P_U}^{(g)}=Z_U^{(g;\,\text{vacuum handle labels})}.}
\tag{12}
\]

The joint coefficient of degree zero in all Schottky sewing parameters on the right is one, since \(U_0=\mathbb C1\). Thus the projected series is nonzero in every genus, although the unprojected \(H\)-series vanishes for \(g\ge2\) under the non-CFT alternative.

For separating genus-two sewing there is another explicit form. Write \(H=\bigoplus_i m_iM_i\) as a \(U\)-module. For every \(a\in U\),

\[
Z_H(a,\tau)=\sum_i m_iZ_{M_i}(a,\tau).
\tag{13}
\]

Projecting only the separating neck gives

\[
Z_H^{P_U}
=\sum_{i,j}m_im_j Z^{U;\,\text{vacuum neck}}_{M_i,M_j},
\qquad
[\varepsilon^0]Z_H^{P_U}
=\chi_H(\tau_1)\chi_H(\tau_2)\ne0.
\tag{14}
\]

The coefficients \(m_im_j\) are positive integers when both modules occur. This does not make every later coefficient of the individual sewn block a positive number.

Equations (12)–(14) identify an actual nonzero base component. They also show the missing implication: scalar evaluation has a kernel which is not preserved by this channel projection. The projection changes the scalar observable; it is not an endomorphism of the single holomorphic \(H\)-block line.

## Why separability averaging does not preserve the scalar

Use the categorical Frobenius coproduct of \(A\), normalized by

\[
\mu\Delta_{\mathrm{cat}}=d_A\operatorname{id}_A,
\qquad
(\operatorname{id}_A\boxtimes\epsilon)\Delta_{\mathrm{cat}}
=\operatorname{id}_A.
\tag{15}
\]

For a categorical endomorphism \(T\) define

\[
\mathcal R(T)=d_A^{-1}\mu(\operatorname{id}_A\boxtimes T)
\Delta_{\mathrm{cat}}.
\tag{16}
\]

The counit and unit axioms give directly

\[
\mathcal R(P_U)
=d_A^{-1}\mu(\operatorname{id}\boxtimes\iota)
(\operatorname{id}\boxtimes\epsilon)\Delta_{\mathrm{cat}}
=d_A^{-1}\operatorname{id}_A.
\tag{17}
\]

This averaging does not preserve the physical sewing value. To see the discrepancy already in degree zero, let \(s\in B\) satisfy

\[
\beta_H(s,a)=\rho(a),\qquad a\in B.
\tag{18}
\]

Then \(\lambda(s)=1\), \(P_U(s)=1\), and \(\rho(s)=0\) when \(\dim B>1\). For the physical inverse tensor \(C_B\in B\otimes_{\mathbb C}B\), put

\[
\Phi(T)=(\rho\otimes\rho)((T\otimes1)C_B)=\rho(Ts).
\tag{19}
\]

Consequently

\[
\boxed{\Phi(P_U)=1,\qquad
\Phi(\mathcal R(P_U))=d_A^{-1}\rho(s)=0.}
\tag{20}
\]

Even for an ordinary CFT extension, the two values are \(1\) and \(1/d_A\). Thus scalar invariance under this averaging is false already for healthy extensions with \(d_A>1\). The categorical map \(\Delta_{\mathrm{cat}}:A\to A\boxtimes A\) is not the physical tensor \(C_B\), and \(d_A\) is not \(\dim B\). The comparison justified by constant four-point functions in (3)–(7) cannot be replaced by an unproved identification of these objects.

## A positive-weight probe from the base itself

The restricted marked block is also concretely nonzero. The semisimple Zhu algebra \(A(U)\) has a central idempotent selecting the vacuum module. On \(B\), its action is precisely \(P_U(a)=\lambda(a)1\). Choose a Zhu preimage \(v\in U\). Multiplication by the socle state \(s\) in (18) then gives

\[
\operatorname{Tr}_B(o(v)M_s)
=\operatorname{Tr}_B(P_UM_s)=1.
\tag{21}
\]

The weight-zero component of \(v\) is \(1\), since positive-weight zero modes kill the vacuum. Subtracting \(1\) preserves (21), because \(\operatorname{Tr}_B M_s=0\). Hence some homogeneous positive-weight state of \(U\) detects the radical. Its weight is at least two: weight-one zero modes are derivations of \(B\) and preserve the radical filtration, so their products with \(M_s\) have zero trace.

More explicitly, the degree-zero separating coefficient of the marked genus-two block with external state \(v\) is

\[
[\varepsilon^0]G(v)
=\chi_H(\tau_2)\,F_H(v,z;s,0;\tau_1).
\tag{22}
\]

The zero-mode, lowest-\(q_1\) coefficient of the two-point trace on the right is (21). Thus the full block remains nonzero even after restricting its external state to the CFT-type base. The already proved equation \(G(1)=0\) does not imply that restriction is zero.

## A scalar evaluation kernel already exists for a CFT base

One cannot replace the missing comparison by injectivity of all CFT-base scalar vacuum evaluations. Suppose \(U\) has a simple module \(M\not\cong M'\). Retain an external state \(w\in U\) on the first torus and sew the difference of its two-point blocks for \(M\) and \(M'\) to the vacuum-module trace on the second torus. Denote the result by \(G_M(w)\).

The contragredient field identity in [Huang, §1, equation (1.26) and Theorem 1.2](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/0904-3.pdf) gives

\[
Z_{M'}(a)=Z_M\!\left(e^{L_1}(-1)^{L_0}a\right).
\tag{23}
\]

In Zhu's square-bracket coordinate, \(e^{L_1}(-1)^{L_0}=(-1)^{L[0]}\): the coordinate change \(x=e^z-1\) sends \(z\mapsto-z\) to \(x\mapsto-x/(1+x)\). Thus for bracket-homogeneous \(a\) of weight \(r\),

\[
Z_{M'}(a)=(-1)^rZ_M(a).
\tag{24}
\]

Self-contragredience of \(U\) makes \(Z_U(a^*)=0\) for odd \(r\). Every scalar separating coefficient of \(G_M(1)\) is therefore zero: for even \(r\), the first factor in the sewn contraction vanishes by (24); for odd \(r\), the second factor vanishes. Hence

\[
G_M(1)=0.
\tag{25}
\]

Nevertheless the marked block is nonzero. Since the neck has \(U_0=\mathbb C1\),

\[
[\varepsilon^0]G_M(w)
=(Z_M(w)-Z_{M'}(w))\chi_U.
\tag{26}
\]

A primitive central Zhu idempotent separating the distinct simple tops gives a state \(w\) for which the first factor is nonzero. This uses the full one-point traces, not a claim that scalar characters of distinct modules are independent.

The kernel vector here is antisymmetric under \(M\leftrightarrow M'\). It is not the selfdual positive-multiplicity vector of the extension. The example therefore does not exclude an extension-specific noncancellation theorem; it excludes an unrestricted injectivity theorem for scalar vacuum evaluation even with a CFT-type base.

## Remaining bridge

The strongest new positive result is (9): the zero-weight obstruction would require nonunitarizable genus-zero monodromy, despite positive categorical dimensions. The base projection is fully controlled by (12), but the calculation (20) rules out transferring its nonzero scalar value through categorical separability averaging. A base state of weight at least two detects the actual marked block by (21), while (25) shows why general scalar-evaluation injectivity is unavailable.

No negative-weight ordinary module of \(H\) has been constructed from these data. To finish the unrestricted vacuum argument, one must either obtain the extra monodromy unitarizability from the actual base, prove a more specific noncancellation property of its Lagrangian extension vector, or supply the separate current-spectrum bridge. None of those additional assertions is assumed in this note.

## Continuation

The [zero-weight monodromy continuation](zero-weight-monodromy-route.md) proves CFT type when the fusion sector generated by the extension's zero-weight constituents is weakly group-theoretical, extending the earlier nilpotent criterion without requiring an extension tower. It also replaces monodromy unitarizability by generic ground-state generation or ordinary semistability of the relevant four-point coinvariant bundles. The unrestricted case still requires one of these additional properties; pseudounitarity and general regular-singular geometry do not supply them in the arguments established so far.
