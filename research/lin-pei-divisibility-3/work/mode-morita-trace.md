# Vacuum mode paths and the critical trace

The full creation and annihilation maps give a canonical complex Morita context between the vacuum and every nonzero energy grade. Allowing functional duals makes its matrix identities integral on any chosen finite lattice, without requiring a perfect invariant pairing. However, the actual operation that converts a vacuum mode path back into a weight-two VOA state does not preserve that integrality.

There is a uniform obstruction inside every target VOA with \(n\ge2\). The normalized Virasoro path through \(L_{-n}\mathbf1\) is a rank-one idempotent, but its associated weight-two state is exactly \(\omega/12\). Its critical zero mode is \(n/12\), and its normalized cubic is \(n^2/144\). Both are nonintegral whenever \(12\nmid n\). This does not contradict Lin–Pei: its complete critical identity corresponds to the sum of all paths and supplies the additional factors of \(D=\dim V_n\).

The derivation below uses actual VOA modes and all descendant corrections. It establishes a boundary for the proposed Morita argument, not a counterexample to the specified proposition.

## The actual vacuum path

Let \(V\) satisfy the target hypotheses, with \(c=24n\), and normalize its invariant symmetric form by \(B(\mathbf1,\mathbf1)=1\). Put \(H=V_n\). For \(u\in H\), define the creator

\[
\Gamma_u:V_0\longrightarrow H,\qquad
\Gamma_u(\mathbf1)=u_{-1}\mathbf1=u.
\]

Its invariant-form adjoint is an actual finite sum of annihilation modes:

\[
\begin{aligned}
\epsilon_u:H&\longrightarrow V_0,\\
\epsilon_u
&=(-1)^n\sum_{k\ge0}
\bigl(L_1^{[k]}u\bigr)_{2n-k-1}\big|_H,
\qquad L_1^{[k]}=\frac{L_1^k}{k!}.
\end{aligned}
\tag{1}
\]

Indeed, the invariant adjoint formula is

\[
(u_r)^\dagger=(-1)^n\sum_{k\ge0}
\bigl(L_1^{[k]}u\bigr)_{2n-r-k-2}.
\]

Taking \(r=-1\) and restricting the adjoint of the creation map to \(H\) gives

\[
\epsilon_u(x)=B(u,x)\mathbf1.
\tag{2}
\]

This includes descendants of \(u\). Replacing (1) by only \((-1)^nu_{2n-1}\) would require quasiprimary inputs.

For \(f\in H^*\), let \(u_f\) be the unique state satisfying \(B(u_f,x)=f(x)\). Then \(\epsilon_{u_f}\) is literally the evaluation functional \(f\), represented by the modes in (1).

## The mixed dual Morita context

Choose a basis \(u_i\) of \(H\), with ordinary functional dual \(f^i\), and write \(u^i=u_{f^i}\). The actual mode paths

\[
E_{ij}=\Gamma_{u_i}\epsilon_{u^j}
\]

satisfy

\[
\epsilon_{u^i}\Gamma_{u_j}=\delta_{ij}I_{V_0},
\qquad
E_{ij}E_{k\ell}=\delta_{jk}E_{i\ell},
\qquad
\sum_iE_{ii}=I_H.
\tag{3}
\]

In the opposite order their complete contraction is

\[
\sum_i\epsilon_{u^i}\Gamma_{u_i}=DI_{V_0}.
\tag{4}
\]

These are the Morita identities for the actual vacuum and the actual grade \(H\). No higher-Zhu quotient pairing is used.

If \(P=\bigoplus_iRu_i\) is any finite free lattice, then each restricted annihilator \(\epsilon_{u^i}:P\to R\mathbf1\) is integral, because it is the functional \(f^i\). Consequently (3) is an integral matrix identity in \(\operatorname{End}_R(P)\), even when the states \(u^i\) do not belong to the original seed. For \(X\in\operatorname{End}_R(P)\), the Morita trace is

\[
\operatorname{Tr}_H(X)
=\sum_i\epsilon_{u^i}X\Gamma_{u_i}\in R.
\tag{5}
\]

This only proves integrality when the complete intervening operator preserves \(P\). It does not make all modes of the states \(u^i\) integral. The stronger context restricted to creators and adjoint annihilators from one original coordinate-stable seed has the exact obstruction described in [the modular mode-transition note](modular-mode-transition.md): its identity denominator is the critical inverse-Gram conductor.

## Converting a mode path to a state

There is a canonical linear map

\[
\Phi_n:\operatorname{End}_{\mathbb C}(H)\longrightarrow V_2,
\qquad
B(\Phi_n(X),a)=\operatorname{Tr}_H(Xa_1)
\quad(a\in V_2).
\tag{6}
\]

Nondegeneracy of \(B|_{V_2}\) defines it uniquely. For a rank-one path \(X=\Gamma_u\epsilon_v\), one has

\[
\operatorname{Tr}_H(Xa_1)=B(a_1u,v).
\]

Skew symmetry and invariant adjointness give the complete state formula

\[
\boxed{
\Phi_n(\Gamma_u\epsilon_v)
=(-1)^n
\sum_{j,k\ge0}(-1)^j
\bigl(L_1^{[k]}u\bigr)_{2n-j-k-3}
L_1^{[j]}v.
}
\tag{7}
\]

To verify (7), start with
\[
a_1u=\sum_{j\ge0}(-1)^jT^{[j]}u_{j+1}a,
\]
move \(T^{[j]}\) across the pairing as \(L_1^{[j]}\), and then use the adjoint formula on \(u_{j+1}\). Every output in (7) has weight two. Thus (7) is a genuine finite VOA expression, not a choice of a matrix-algebra Frobenius form.

Summing (7) over (3) recovers the inherited [complete critical trace state](../../lin-pei-divisibility/work/full-grade-trace-casimir.md):

\[
\Phi_n(I_H)=\tau_n=\frac D{12}\omega.
\tag{8}
\]

The important question is whether applying (7), and then taking its critical zero mode, preserves a suitable arithmetic structure. The next calculation shows that it does not preserve integrality on all the canonical rank-one paths.

## A canonical rank-one path with a denominator

Assume \(n\ge2\). The nonzero vacuum descendant

\[
v_n=L_{-n}\mathbf1\in H
\]

has norm

\[
b_n=B(v_n,v_n)
=B(\mathbf1,L_nL_{-n}\mathbf1)
=\frac{c\,n(n^2-1)}{12}
=2n^2(n^2-1).
\tag{9}
\]

Define the actual normalized mode path

\[
e_n=
\frac1{b_n}
\left(L_{-n}\big|_{V_0}\right)
\left(L_n\big|_{H}\right).
\tag{10}
\]

Since \(L_nL_{-n}|_{V_0}=b_nI\), this is the \(B\)-orthogonal projector onto \(\mathbb Cv_n\). In particular,

\[
e_n^2=e_n,\qquad\operatorname{Tr}_H(e_n)=1.
\tag{11}
\]

It is canonical from the conformal structure, fixed by every VOA automorphism, and integral as an abstract endomorphism because it satisfies the monic polynomial \(X^2-X\). Choosing a basis beginning with \(v_n\) and continuing in \(\ker L_n|_H\) puts (10) in an integral matrix order. No assertion that this basis gives a mode-closed VOA seed is needed.

The associated state can be determined exactly:

\[
\boxed{\Phi_n(e_n)=\frac{\omega}{12}.}
\tag{12}
\]

Here is a proof covering all of \(V_2\). Strong CFT type and the nondegenerate invariant form give

\[
V_2=\mathbb C\omega\ \perp\ TV_1\ \perp\
\mathcal P_2,\qquad
\mathcal P_2=\{a\in V_2:L_1a=L_2a=0\}.
\tag{13}
\]

For \(a=\omega\), the trace in (6) is
\(\operatorname{Tr}(e_nL_0)=n\). For \(a=Tu\), \(u\in V_1\), one has \(a_1=-u_0\). The current zero mode commutes with all Virasoro modes and kills the vacuum, so \(a_1v_n=0\).

If \(a\in\mathcal P_2\), primary covariance gives

\[
a_1v_n=na_{1-n}\mathbf1,
\qquad
L_na_{1-n}\mathbf1=2na_1\mathbf1=0.
\]

Hence \(B(v_n,a_1v_n)=0\), so the trace in (6) is zero on \(\mathcal P_2\) as well. The resulting functional is therefore \(nB(\omega,-)/B(\omega,\omega)\). Since \(B(\omega,\omega)=12n\), equation (12) follows.

Its critical action is

\[
\boxed{
o(\Phi_n(e_n))|_H=\frac n{12}I_H.
}
\tag{14}
\]

If \(12\nmid n\), this rational scalar is not an algebraic integer, and it cannot preserve any full finite lattice at a prime dividing its denominator. Thus an actual normalized vacuum mode path, already an idempotent, need not remain integral under the actual state operation (7).

## The complete cubic and the selected cancellation

Write \(\rho_n=\Phi_n(e_n)=\omega/12\). Equations (8) and (12) give

\[
\tau_n=D\rho_n.
\tag{15}
\]

The normalized cubic of the single canonical path is

\[
\frac n2 B\bigl(\rho_n,(\rho_n)_1\rho_n\bigr)
=\frac{n^2}{144},
\tag{16}
\]

using \(\omega_1\omega=2\omega\) and \(B(\omega,\omega)=12n\). It is integral exactly when \(12\mid n\). This is an actual state contraction in every target VOA with \(n\ge2\), even when that VOA satisfies Lin–Pei.

In contrast, the complete identity in (3) gives

\[
\frac n2 B\bigl(\tau_n,(\tau_n)_1\tau_n\bigr)
=D^3\frac{n^2}{144}
=\operatorname{Tr}_H\bigl(o(\tau_n)^2\bigr).
\tag{17}
\]

The elementary valuation calculation in [the critical trace analysis](nonunitary-route.md#exact-scalar-criterion-from-the-trace-of-the-square) proves that (17) is integral precisely when \(12\mid nD\). Thus the desired integrality concerns cancellation in the complete state extraction. A condition demanding integrality for every normalized vacuum path would already fail on (10).

There is also an exact operator relation. Define
\[
\mathcal G_n(X)=o(\Phi_n(X))|_H.
\]
Symmetry of the invariant form implies
\[
\operatorname{Tr}_H\bigl(X\mathcal G_n(Y)\bigr)
=B(\Phi_n(X),\Phi_n(Y))
=\operatorname{Tr}_H\bigl(Y\mathcal G_n(X)\bigr).
\tag{18}
\]
Taking \(Y=I_H\) and using (8) yields
\[
\operatorname{Tr}_H(\mathcal G_n(X))
=\frac{nD}{12}\operatorname{Tr}_H(X).
\tag{19}
\]
In particular, \(X=e_n\) realizes the original target scalar as the ordinary trace of the actual operator (14). This does not establish its integrality: equation (14) shows exactly why the mixed-dual trace formula (5) cannot be invoked without an additional arithmetic input.

## Consequence for the mode-transition route

Creation, annihilation, adjunction, primitive idempotents, and Morita trace identities are all available with their actual VOA normalization. They produce two different situations:

* Restricting to one original integral seed keeps all physical mode words integral, but the identity through the vacuum has the inverse-Gram obstruction recorded in [the companion note](modular-mode-transition.md).
* Allowing ordinary functional duals gives the exact integral matrix identities (3), while the physical state extraction (7) can introduce the denominator displayed in (12)–(16).

Neither situation supplies a proof of the integrality of (17). A possible advance would be an additional identity for the complete extraction \(\Phi_n(I_H)\), or a scalar trace comparison that uses all paths and controls their collective denominator. It must retain the state operation (7), rather than replacing it by an abstract matrix trace. No such collective cancellation has been proved here.
