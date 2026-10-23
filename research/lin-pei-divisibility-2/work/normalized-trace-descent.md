# Normalized trace descent

Research date: 2026-10-23. The normalized genus-one trace gives a canonical solution of the adjoint Ward equation in a larger actual torsion module. Its descent to the previously selected torsion-vacuum module has an explicit integral obstruction. On the conformal-line branch, that obstruction is already nonzero in state weight two and sewing degree two, independently of the critical coefficient. Thus reducing the ordinary characteristic-zero conformal block cannot universally supply the missing torsion-vacuum correction. A correction intrinsic to the integral torsion module remains possible.

The [entry](../ENTRY.md) was read in full. The actual lattices and linking modules are those of [fractional leg descent](fractional-leg-descent.md), and the selected current relation is the one in [torsion-vacuum Ward comparison](torsion-vacuum-ward.md). The ordinary trace annihilation of this global Ward presentation is the accepted [periodized-current calculation](ward-linking-comparison.md#the-selected-linking-normalization-remains-separate). No independent recheck of those results is used here.

## An integral trace state in the dual lattice

Write

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad A_0=L_0=U_0=S\mathbf1,
\]

over the coefficient DVR \(S\), with fraction field \(F\). The lattice \(L\) is an actual \(A\)-module, while \(A\) is a vertex algebra. Put \(d_r=\dim_F V_r\), and use the unshifted character

\[
f(Q)=\sum_{r\geq0}d_rQ^r\in1+QS[[Q]].
\tag{1}
\]

For each conformal weight \(h\), define \(t_{r,h}\in V_h\) by

\[
B(a,t_{r,h})=\operatorname{Tr}_{V_r}o(a),
\qquad a\in V_h.
\tag{2}
\]

Generic nondegeneracy makes this definition unique. For \(a\in A_h\), its zero mode preserves the finite free lattice \(L_r\). Consequently the right side is integral, and

\[
t_{r,h}\in U_h.
\tag{3}
\]

This uses the actual module action, not closure of \(L\) under its own products. Let \(\widehat U=\prod_{h\geq0}U_h\) and set

\[
t(Q)=\sum_{r\geq0}Q^r(t_{r,h})_{h\geq0},
\qquad
\psi(Q)=f(Q)^{-1}t(Q)\in\widehat U[[Q]].
\tag{4}
\]

The inverse of \(f\) is integral. Creation and the grading give

\[
t_0=\mathbf1,
\qquad \operatorname{pr}_0t(Q)=f(Q)\mathbf1,
\qquad \psi(0)=\mathbf1,
\qquad \operatorname{pr}_0\psi(Q)=\mathbf1.
\tag{5}
\]

For a genuine global regular current \(J\), the ordinary trace Ward identity, interpreted coefficientwise, is

\[
B\bigl(\rho(J)x,t(Q)\bigr)=0.
\tag{6}
\]

Here \(x\) has finite conformal support; the expansions and the adjoint completion are the ones used in the torsion-vacuum note. The pairing is the one-point trace in the multiplicative-coordinate trivialization of that global presentation. Current operators are \(S[[Q]]\)-linear, so division by the scalar unit \(f\) preserves (6). Thus

\[
\rho(J)^\dagger\psi(Q)=0.
\tag{7}
\]

Equation (7) supplies an actual invariant vector in the completed generic module with an integral dual-lattice representative. It is stronger than merely specifying its vacuum value, but it does not place it in the required smaller integral module.

## The exact module descent obstruction

Fix \(\nu\in F\setminus S\). Since \(\nu^{-1}\in S\), all of the following are actual graded \(A\)-modules:

\[
\mathcal E_\nu=(\nu A+L)/A,
\qquad
\mathcal F_\nu=\nu U/A,
\qquad
\mathcal D_\nu=U/(A+\nu^{-1}L).
\tag{8}
\]

The coordinate distributions preserve them as well. Multiplication by \(\nu\) gives the exact sequence

\[
\boxed{
0\longrightarrow\mathcal E_\nu
\longrightarrow\mathcal F_\nu
\longrightarrow\mathcal D_\nu
\longrightarrow0.
}
\tag{9}
\]

These modules are finite torsion in every conformal grade, although no uniform exponent over all grades is asserted. Formula (4) defines the invariant vector

\[
s_\nu(Q)=\nu\psi(Q)+A\in\widehat{\mathcal F_\nu}[[Q]],
\qquad s_\nu(0)=v_\nu=\nu\mathbf1+A.
\tag{10}
\]

Its exact obstruction to landing in \(\mathcal E_\nu\) is

\[
\boxed{
\xi_\nu(Q)=\psi(Q)\bmod(A+\nu^{-1}L)
\in\widehat{\mathcal D_\nu}[[Q]].
}
\tag{11}
\]

In particular, \(\xi_\nu(0)=0\). Vanishing of the relevant finite coefficients of (11) is necessary and sufficient for descent of those coefficients of this specific canonical vector. No choice of representative modulo \(A\) changes that test.

There is a second condition if the desired correction must lie in \(H=L/A\), as in the invariants connecting sequence of the torsion-vacuum note. The formal correction is

\[
h_{\rm can}(Q)=\nu(\mathbf1-\psi(Q))+A
\in\widehat{\mathcal F_\nu}[[Q]].
\tag{12}
\]

It has zero vacuum component and zero constant sewing coefficient, and \(v_\nu-h_{\rm can}=s_\nu\) is invariant. However,

\[
\boxed{
h_{\rm can}\in\widehat H[[Q]]
\iff
\psi(Q)-\mathbf1\in\nu^{-1}\widehat L[[Q]].
}
\tag{13}
\]

This is stronger than (11) vanishing. Merely landing in \(\mathcal E_\nu\) need not preserve the specified image of \(v_\nu\) in \(\mathcal E_\nu/H\). Thus neither condition is omitted when comparing with that earlier connecting problem.

## The unavoidable weight-two obstruction

Assume the structural branch

\[
V_2=F\omega,
\qquad c=24n,
\qquad \nu=n/12,
\tag{14}
\]

and work either above three with \(3\nmid n\), or above two with odd \(n\). The accepted conformal-line saturation applies to the genuine vertex order \(A\):

\[
A_2=S\omega,
\qquad U_2=(12n)^{-1}S\omega,
\qquad B(\omega,\omega)=12n.
\tag{15}
\]

Write \(L_2=bS\omega\). Self-duality gives \(2v(b)=-v(12n)\); the already permitted ramification ensures this is integral. In the two cases under consideration \(v(n)=0\), so

\[
v(\nu^{-1}b)=\tfrac12v(12)>0.
\]

Consequently

\[
\boxed{
(A+\nu^{-1}L)_2=A_2,
\qquad
\mathcal D_{\nu,2}=(12n)^{-1}S\omega/S\omega.
}
\tag{16}
\]

Since \(o(\omega)=L_0\), (2) gives the complete weight-two series, with \(D=Q\partial_Q\):

\[
\boxed{
\operatorname{pr}_2\psi(Q)
=\frac{D f(Q)}{12n f(Q)}\omega,
\qquad
\operatorname{pr}_2\xi_\nu(Q)
=\frac{D\log f(Q)}{12n}\omega\bmod S\omega.
}
\tag{17}
\]

For any finite sewing cutoff \(N\), vanishing of (17) through \(Q^N\) is equivalent to \(r d_r\in12nS\) for every \(1\leq r\leq N\): multiplication by the unit \(f\) converts the condition on \(D\log f\) into the same condition on \(Df\). Thus this particular descent imposes lower-grade arithmetic in addition to the selected critical condition.

The branch \(V_2=F\omega\) has \(V_1=0\), by the accepted translation and \(L_1\) argument. Hence \(d_1=0\), \(d_2=1\), and

\[
f(Q)=1+Q^2+O(Q^3),
\qquad
\boxed{
[Q^2]\operatorname{pr}_2\xi_\nu
=\frac{1}{6n}\omega+S\omega.
}
\tag{18}
\]

Its exact annihilator is \(6nS\): a scalar \(a\) kills this class precisely when \(a/(6n)\in S\). Thus the annihilator is \(3S\) above three when \(3\nmid n\), and \(2S\) above two when \(n\) is odd. These equalities include ramified DVRs; they concern the principal ideals generated by the indicated rational integers.

The three-primary branch is already nonempty in the specified target class. The inherited [one-dimensional weight-two construction](../../lin-pei-divisibility/work/one-dimensional-weight-two-voa.md#result) has \(n=2^{10414}\), \(V_1=0\), and \(V_2=F\omega\). Its construction and divisibility are not recalculated here. For that target, (18) lies inside the selected finite range \(Q^{\leq n}\), state weight \(\leq4n\), and is nonzero for every permitted model above three.

Therefore the premise that the normalized characteristic-zero trace always descends to \(\mathcal E_\nu\), even only in the selected finite range, is false. The dyadic statement is conditional on the indicated odd-\(n\) conformal-line branch; no new example of that branch is asserted.

Scalar renormalization preserving the torsion vacuum cannot repair this obstruction. Indeed, consider any scalar multiple \(a(Q)t(Q)\) whose vacuum component equals \(\nu\) modulo \(S[[Q]]\). Write

\[
a(Q)f(Q)=\nu+g(Q),\qquad g(Q)\in S[[Q]].
\tag{18a}
\]

Its image in \(\mathcal D_\nu\) is represented by \((1+g/\nu)\psi\). The state-weight-two, sewing-degree-two coefficient is

\[
\frac{1+g(0)/\nu}{6n}\omega+S\omega.
\tag{18b}
\]

Because \(\nu^{-1}\) lies in the maximal ideal, \(1+g(0)/\nu\) is a unit. Thus (18b) has the same exact annihilator \(6nS\) as (18). Adding an \(A\)-valued representative also cannot change its class. This excludes every scalar modification of the ordinary trace with the prescribed torsion vacuum, without asserting a uniqueness theorem for integral or torsion conformal blocks.

## The canonical correction retains the selected trace

Let \(\widetilde S_n\) be the actual dual-valued transition state formed from critical coevaluation. Its zero mode is zero on every old grade and is the identity on \(V_n\). Consequently

\[
B(\widetilde S_n,\psi(Q))
=d_nQ^n+O(Q^{n+1}).
\tag{19}
\]

Multiplying the trace by \(f^{-1}=1+O(Q)\) does not change its first nonzero coefficient. Since \(\widetilde S_n\) has positive weight, (12) therefore gives the exact generic identity

\[
\boxed{
B(\widetilde S_n,[Q^n]h_{\rm can})=-\nu d_n,
\qquad [Q^0]h_{\rm can}=0.
}
\tag{20}
\]

In (20), use the displayed generic representative \(\nu(\mathbf1-\psi)\); an arbitrary class in \(\mathcal F_\nu\) is not automatically the linking dual of the selected row module. If (13) holds, reduction modulo \(S\) gives exactly the finite nonvacuum equation in the torsion-vacuum note, with its second term zero. Thus even successful descent of this canonical correction would reproduce the selected linking value rather than annihilate it.

The positive construction is the actual normalized invariant (10), its exact module obstruction (11), and the explicit nonvacuum correction (12). The low coefficient (18) identifies why this canonical characteristic-zero solution cannot supply a universal integral descent. It does not rule out invariant solutions existing only in the torsion module, or a different relative sewing differential acting on the selected class. Those require additional arithmetic use of strong rationality and holomorphy. The universal Lin–Pei proposition remains unresolved.
