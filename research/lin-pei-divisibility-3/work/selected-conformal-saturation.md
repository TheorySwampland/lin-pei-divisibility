# Saturation of the selected conformal source

Research date: 2026-10-28. The selected conformal source can be saturated explicitly for every \(n\) at both relevant primes. A bounded, mode-closed refinement gives an integral projection onto \(R\omega\), and the physical Gram cone splits with the exact conformal differential \(12n\). A second source, with currents retained, is closed under the actual symmetric half-product and has the same saturated unit.

This completes a source-side construction, not the desired division of its evaluator. The actual critical two-point form has conformal entry \(n^2D=12n\lambda\), where \(\lambda=nD/12\). The corrected finite operator source has entry \(12n\nu\). Their physical factors survive even when \(V_2=K\omega\), so the stress-only branch is included rather than excluded.

The new arithmetic model and finite sphere-period results are used in their exact scope. Integral \(C_2\)-cofiniteness remains conditional on primitive conformal nilpotence, and finite sphere torsion does not supply a monic relation for \(\lambda\). No proof of universal Lin–Pei divisibility is obtained here. These are author derivations awaiting independent review.

## Physical source and bounded refinement

Use an eligible number-field representative with the same entire character as the original complex target and its full-coordinate conformal seed \(S\). Let \(R\) be a DVR above two or three, \(K\) its fraction field, and

\[
c=24n,\qquad D=\dim V_n,\qquad
\rho_n(a)=a_1|_{V_n}.
\tag{1}
\]

The representative need not be isomorphic to the original VOA; the character-level target and selected rational scalars agree. All pairings and descendant formulas below use the original normalized physical form \(B\).

Put \(\mathcal V_\omega=S\cap\operatorname{Vir}(\omega)_K\), and make the actual refinement

\[
S^{\langle n\rangle}=\mathcal V_\omega+12nS.
\tag{2}
\]

It remains mode closed, full in every grade, and stable under the divided Möbius operators and the full integral coordinate action. The proof is the same product expansion and coordinate-subcomodule argument as for [the established evenization](discriminant-quadratic.md#an-even-grade-two-seed-can-be-arranged). It contains the original vacuum and \(\omega\). No finite strong-generation or \(C_2\)-cofiniteness property is inferred for this intersection refinement.

Conformal-line saturation gives its exact grade-two lattice

\[
M=S^{\langle n\rangle}_2=R\omega+12nS_2.
\tag{3}
\]

For \(a=r\omega+12ns\), one has

\[
\frac{B(\omega,a)}{12n}=r+B(\omega,s)\in R.
\]

Moreover \(B(M,M)\subset12nR\). Thus

\[
b_0=\frac{B|_M}{12n}
\tag{4}
\]

is an integral form with \(b_0(\omega,\omega)=1\). It supplies the canonical integral projector

\[
\boxed{
p_\omega(a)=\frac{B(\omega,a)}{12n}\omega,\qquad
M=R\omega\perp M_0,\quad M_0=M\cap\omega^\perp.
}
\tag{5}
\]

This works for every \(n\), including primes dividing \(n\). The complement retains all primary and derivative-current directions. Neither the whole physical form nor the whole complement is assumed perfect.

## An actual integral direct summand of the Gram cone

Let \(G_M:M\to M^\vee\) be the physical Gram map. In the splitting (5),

\[
G_M=
\begin{pmatrix}
12n&0\\
0&G_0
\end{pmatrix},
\]

so the actual two-term Gram complex decomposes integrally as

\[
\boxed{
[M\xrightarrow{G_M}M^\vee]
=
[R\omega\xrightarrow{\,12n\,}R\omega^*]
\ \oplus\
[M_0\xrightarrow{G_0}M_0^\vee].
}
\tag{6}
\]

This statement follows after the specified source refinement; it does not identify its entire discriminant with that of an earlier seed. It preserves the original physical pairing and the distinguished conformal vector. The complete coevaluation remains the same canonical tensor over \(K\), with its actual dual legs; none is replaced by a perfect physical coevaluation.

The corresponding elliptic residue complex retains the same conformal Gram factor in each of the two discriminant cohomological degrees of [integral-elliptic-duality.md](integral-elliptic-duality.md#the-physical-pairing-as-a-three-term-complex). The integral geometric residue normalization does not replace \(12n\) in (6) by one.

Keep the complete trace-state adjoint

\[
\Phi_n(X)=(-1)^n\sum_{i,j,k\ge0}(-1)^j
\bigl(L_1^{[k]}Xu_i\bigr)_{2n-j-k-3}L_1^{[j]}u^i,
\qquad K_n=\Phi_n\rho_n.
\tag{7}
\]

The actual two-insertion evaluator gives the integral form

\[
T_n(a,b)=\operatorname{Tr}_{V_n}\rho_n(a)\rho_n(b)
=B(K_na,b),
\tag{8}
\]

including all descendant and current terms. The complete holomorphic trace state is
\(\tau_n=(D/12)\omega\), and \(K_n\omega=\lambda\omega\), with \(\lambda=nD/12\).

Self-adjointness makes the selected source decomposition block diagonal for this form as well:

\[
\boxed{
T_n=
\begin{pmatrix}
n^2D&0\\
0&T_{n,0}
\end{pmatrix},
\qquad
K_n=
\begin{pmatrix}
\lambda&0\\
0&K_{n,0}
\end{pmatrix}
\quad\text{over }K.
}
\tag{9}
\]

The first matrix is integral; the second is not thereby integral. The selected integral entry is exactly \(12n\lambda\). All arbitrary-depth conductors in the other Gram directions have been separated from this explicit rank-one comparison, without asserting their disappearance.

## A finite half-product order with the same unit

There is also a saturated source carrying an actual algebra operation. Write

\[
T=L_{-1},\qquad J=2I-TL_1,
\qquad
L_n=R\omega+6nJ(S_2)\subset S_2\cap\ker L_1,
\]

and define

\[
m(a,b)=\frac14(a_1b+b_1a).
\tag{10}
\]

The child [source-order theorem](conformal-source-trace-ideal.md#the-actual-source-algebra) proves the identity

\[
J((Jx)_1(Jy))
=
2J\!\left(
2x_1y-x_1(TL_1y)-(TL_1x)_1y
\right).
\tag{11}
\]

Its derivative-current term is retained before \(J\) kills it. Since
\(J(u_1v)=u_1v+v_1u\) for quasiprimary \(u,v\), equation (11) gives

\[
\boxed{m(L_n,L_n)\subset L_n,\qquad m(\omega,a)=a.}
\tag{12}
\]

For example, writing \(a=r\omega+6nu\), \(b=t\omega+6nv\), the last term of their product is
\(9n^2(u_1v+v_1u)\in18n^2J(S_2)\subset6nJ(S_2)\).
This proves the all-\(n\) version directly from the actual modes.

The finite algebra \(L_n\) is commutative and unital; no associativity or Jordan identity is assumed. The invariant form \(B/(12n)\) is integral on it and has unit norm on \(\omega\). Therefore the projection and splitting (5) hold on \(L_n\) as well. Its primary complement is \(L_n\cap\mathcal P_2\); the current sector was removed by the specified integral restriction of \(I-\tfrac12TL_1\) to \(R\omega+12nS_2\), rather than by ignoring derivative-current contributions.

This algebra cannot acquire a fractional conformal unit inside a finite half-product overorder. If it contained \(q\omega\), multiplication by that element would be \(qI\); a finite full lattice stable under it forces \(q\in R\). Thus the selected source line is already saturated even with this algebraic closure requirement.

## Exact selected evaluator ideals

Put

\[
\Sigma_n=\sum_{r=1}^n\sigma_1(r)\dim V_{n-r},
\qquad \beta=D-24\Sigma_n,
\]

\[
H_n=2K_n+\frac{\beta}{12}I,\qquad
H_n\omega=\nu\omega,\qquad
\nu=\frac{(2n+1)D}{12}-2\Sigma_n.
\tag{13}
\]

The actual corrected integral super-operator \(\Omega_n(a,b)\) from [trace-form-characteristic.md](trace-form-characteristic.md#a-finite-integral-operator-valued-realization) has

\[
\operatorname{str}\Omega_n(a,b)=B(H_na,b).
\tag{14}
\]

It contains both zero-mode insertions, the symmetric half-product, and the lower-grade contacts. It is available on \(L_n\subset R\omega+6J(S_2)\). At odd \(n\) over two, \(\nu\in R\) is equivalent to \(\lambda\in R\). At other primes and valuations the original block (9) is retained; that dyadic equivalence is not enlarged.

Let \(\epsilon(a)=B(\omega,a)/(12n)\). Since \(\epsilon(L_n)=R\), the exact source ideals are

\[
\boxed{
\operatorname{Tr}_{V_n}\rho_n(L_n)=nD\,R,
\qquad
T_n(\omega,L_n)=n^2D\,R=12n\lambda R,
}
\tag{15}
\]

\[
\boxed{
\operatorname{str}\Omega_n(\omega,L_n)=12n\nu R,
\qquad
p_\omega H_n(L_n)=\nu R\omega.
}
\tag{16}
\]

These are ideals of specified actual maps. Source saturation makes their coordinates primitive, but does not identify the two ideals in (16).

In particular, using the integral form \(B/(12n)\) to dualize the unchanged evaluator gives \(12nK_n\) or \(12nH_n\), respectively. Its conformal coefficient is integral. Retaining \(K_n\) or \(H_n\) would instead require dividing the evaluator by \(12n\). The same factor cannot be removed simultaneously from the physical map and retained in its state normalization.

A finite half-product order containing the selected output \(\nu\omega\) would provide a monic relation for \(\nu\). But its generated conformal algebra is \(R[\nu]\omega\); finite generation is exactly the additional integrality statement. The constructed finite source order contains \(\omega\), not an already integral \(\nu\omega\).

## The stress-only branch is explicit

When \(V_1=\mathcal P_2=0\),

\[
V_2=K\omega,\qquad
M=L_n=R\omega,\qquad
m(r\omega,t\omega)=rt\omega.
\tag{17}
\]

The rescaled form \(B/(12n)\) is already perfect, and there is no primary or current direction left to saturate. Nevertheless the actual physical comparison is

\[
[R\omega\xrightarrow{\,12n\,}R\omega^*],
\qquad
T_n(\omega,\omega)=n^2D,\qquad
\operatorname{str}\Omega_n(\omega,\omega)=12n\nu.
\tag{18}
\]

All these values are obtained from the genuine critical module. The regular representation of the half-product unit algebra sees eigenvalue one; the critical zero-mode action of \(\omega\) sees eigenvalue \(n\). Neither is an operator with eigenvalue \(\lambda\) or \(\nu\).

This branch therefore isolates an evaluator problem even after the strongest possible rank-one source saturation. A universal proof cannot require a nonzero primary correction or a norm-unit vector in a missing primary space. Full holomorphic relations at higher weight must enter if they are to prove the selected arithmetic.

## What the arithmetic model presently adds

The new [cofinite model construction](cofinite-integral-model.md#construction-with-all-nonconformal-classes-nilpotent) supplies a full-coordinate seed whose quotient by

\[
C_2^{\mathrm{full}}(S)
=\operatorname{span}_R\{u_{-r}v:r\ge2\}
\]

is finite over \(R[\omega]\), with every nonconformal strong-generator class nilpotent. One nonzero scalar annihilates its sufficiently high grades, and the remaining tail is eventually periodic in the two weight parities.

It does not yet prove that this quotient is finite over \(R\). The [exact criterion](cofinite-integral-model.md#exact-criterion-for-cofiniteness) still requires primitive nilpotence of the unscaled conformal class modulo the maximal ideal. Nor is module coherence of \(S^\#\) supplied by that partial finiteness result. These hypotheses are not silently added to (6) or (16).

The two conformal operations must also remain distinct. The \(C_2\) parameter uses the normal product \(\omega_{-1}\), which raises weight by two. The finite source order uses the half-product \(m\), with \(m(\omega,\omega)=\omega\). Nilpotence of the first and saturation of the second unit are not interchangeable relations.

The bounded refinement (2) is used for the selected source construction. Its possible loss of an arithmetic cofiniteness property is not overlooked: the finite-period comparison below is applied to the original finite-strong-generator seed. The refined states are actual integral states in that seed; no new finite-generation theorem for an intersection hull is invoked.

## The finite sphere carrier and its remaining stress cell

The [finite sphere-period theorem](holomorphic-cycle-period.md#reducing-the-inserted-state-to-strong-generators) gives an actual finite torsion carrier generated by
\(Q(g_i,j;\varphi)\), with \(g_i\) a strong generator, \(0\le j<\operatorname{wt}(g_i)\), and the original low-grade functional dual. Its full collision and endpoint residues are retained. It is a finite relation source; it is not already an integral endomorphism carrying the selected conformal eigenvalue.

The refined [sphere-period calculation](finite-sphere-period-saturation.md#strict-physical-grading-is-an-additional-source-quotient) identifies the additional quotient for physically graded extensions:

\[
H_{\mathrm{phys}}=H/Rq_\omega,\qquad
q_\omega=[Q(\omega,1;\varphi_0)].
\tag{19}
\]

This is not supplied by taking ordinary invariants under the grading torus: the stress cycle has total weight zero. It imposes compatibility of the infinitesimal torus action with the module \(L_0\). A geometric realization must provide the corresponding degree-two cell and extend the selected evaluator across it.

The distinction is concrete. In the universal Virasoro source at two, \(q_\omega\) has exact order two, detected by an actual torsion vacuum extension with \(L_0\) shifted by a square-zero parameter. The full state Hasse relations alone do not give an integrated divided Möbius action on that middle module. An argument that supplies such an action without an additional comparison would remove the stress cell by assumption.

There is an actual Griess relation as well. In the current-free, weight-two-strongly-generated situation, the complete residue calculation kills the rows \(Q(a_1b,1;\varphi_0)\), making the sphere carrier a quotient of \(S_2/(S_2\cdot S_2)\). The half-product unit satisfies \(\omega_1a=2a\), so this still leaves a possible two-torsion channel. Half-product closure does not divide that residue relation by two.

These finite data can constrain a selected period, but no constructed map presently identifies their physical-grading relation with a primitive normalization of (15) or (16). The Gram summand (6), the original Ward terms, and the logarithmic vacuum contact must remain in that comparison.

## Remaining monic relation

The source-side result is now explicit for all parameter branches: an integral direct conformal summand of the physical Gram cone, and a finite actual half-product order with the same saturated unit. The exact selected values remain \(12n\lambda\) and \(12n\nu\).

The arithmetic conformal tail and the finite sphere stress cell identify further actual relations on which a holomorphic comparison could act. Neither presently gives a finite integral order containing the selected fractional output, a monic integral equation for that output, or a compatible secondary trace evaluation removing the physical factor. The marked divisibility assertion therefore remains open after this source saturation.
