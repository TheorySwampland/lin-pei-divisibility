# Uniform pairing conductor

Research date: 2026-10-25. The [entry](../ENTRY.md) and current next step were read in full for batch 36. Over a supplied good conformal base, the entire discriminant of an actual self-contragredient extension is controlled by one finite block of weights. Its annihilator is exactly the annihilator visible in that block. Consequently every critical pairing operator has an actual state representative with one conductor valid in every grade.

This is conditional on the good base and compatible module structure from the [cofinite coordinate-module theorem](cofinite-coordinate-module.md). It does not construct that base. The bound is uniform for the individual critical transition; a simultaneous operator on all grades through a growing horizon has a separate cumulative bound. Neither assertion proves the selected trace divisibility.

## The actual dual over a good base

Let \(R\) be a characteristic-zero DVR with fraction field \(K\), uniformizer \(\pi\), and residue field \(k\). Let \(U\) be a fully coordinate-stable conformal vertex algebra over \(R\), with finite free graded pieces, \(U_0=R\mathbf1\), and finite full \(C_2(U)\).

Let \(V_K\) be an actual nonnegatively integer-graded self-contragredient conformal extension, and let \(H\subset V_K\) be a compatible graded \(U\)-module lattice. Assume that \(H\) is also a mode-closed, fully coordinate-stable integral vertex algebra with \(H_0=R\mathbf1\), and that its normalized invariant form \(B\) satisfies

\[
B(H,H)\subseteq R,\qquad B(\mathbf1,\mathbf1)=1,
\qquad B|_{(V_K)_h}\text{ nondegenerate for every }h.
\tag{1}
\]

The cofinite extension construction supplies such an \(H\) under its recorded hypotheses; no additional integral perfection is assumed here.

Define the actual form-dual lattice

\[
H^\#_h=\{x\in(V_K)_h:B(x,H_h)\subseteq R\},
\qquad H^\#=\bigoplus_hH^\#_h,
\qquad \mathscr D=H^\#/H.
\tag{2}
\]

The invariant form identifies \(H^\#\) with the actual graded contragredient dual of \(H\), not merely a generically isomorphic replacement. The divided adjoint and coordinate covariance identities make it a compatible \(U\)-module lattice. In fact the modes of all states in \(H\) preserve \(H^\#\). Thus \(\mathscr D\) is an actual graded coordinate-compatible \(U\)-module, and

\[
\mathscr D_0=0.
\tag{3}
\]

Let \(b_U\) be the finite absolute generation bound from the coordinate-module theorem. In particular both \(H\) and \(H^\#\) are generated from their degrees at most \(b_U\) by ordinary \(U\)-modes and Hasse translations. This bound concerns the actual absolute conformal grading.

## Exact determination from a finite weight block

For each \(h\), put

\[
\delta_h=\min\{d\ge0:\pi^dH^\#_h\subseteq H_h\},
\qquad
\delta=\max_{0\le h\le b_U}\delta_h.
\tag{4}
\]

Set \(\delta_h=0\) when \(H_h=0\). Every number in the finite maximum exists because the two lattices have the same finite-dimensional generic fiber. Equivalently, \(\delta_h\) is the largest Smith exponent of the actual grade-\(h\) Gram matrix.

**Theorem.** The exact global discriminant annihilator is

\[
\boxed{
\operatorname{Ann}_R\mathscr D
=\operatorname{Ann}_R\mathscr D_{\le b_U}
=\pi^\delta R.
}
\tag{5}
\]

Indeed, the inclusion \(\pi^\delta H^\#_{\le b_U}\subseteq H_{\le b_U}\) holds by definition. Apply the same integral ordinary modes and Hasse translations to its two sides. Since \(H^\#_{\le b_U}\) generates \(H^\#\), while \(H\) is stable under these operations,

\[
\pi^\delta H^\#\subseteq H.
\tag{6}
\]

Conversely, an annihilator of \(\mathscr D\) must annihilate its finite block through \(b_U\). Every ideal of a DVR is principal, and the exact annihilator of that block is the ideal in (5). This proves equality, not merely existence of some uniform exponent.

In particular,

\[
\boxed{\delta_h\le\delta\quad\text{for every }h.}
\tag{7}
\]

The Gram determinants themselves need not have bounded valuation: the number of elementary divisors grows with the grade. Equation (7) bounds each elementary divisor. For example,

\[
v_\pi(\det B|_{H_h})
\le\delta\,\operatorname{rank}_R H_h.
\tag{8}
\]

The theorem also makes perfection a finite test:

\[
\boxed{
H=H^\#
\quad\Longleftrightarrow\quad
H_h=H^\#_h\text{ for every }0\le h\le b_U.
}
\tag{9}
\]

The bound \(b_U\) is existential unless the base's absolute bottom spectrum has been determined. The result does not turn generic nondegeneracy, or perfection in an arbitrary smaller range, into (9).

## Finite generation of the whole discriminant

The quotient map \(H^\#\to\mathscr D\) shows that the finite block \(\mathscr D_{\le b_U}\) generates the entire discriminant under modes and Hasse translations. Every coordinate-stable subquotient remains an actual torsion module with finite graded pieces.

For \(0\le j<\delta\), form the residual layer

\[
\mathscr D_j=\pi^j\mathscr D/\pi^{j+1}\mathscr D.
\tag{10}
\]

It belongs to the residual coordinate-compatible category used in the module theorem. Each layer has finite length there, with

\[
\operatorname{length}(\mathscr D_j)
\le\sum_{h\le b_U}\dim_k(\mathscr D_j)_h.
\tag{11}
\]

The \(\pi\)-filtration and additivity of length give

\[
\boxed{
\operatorname{length}(\mathscr D)
\le
\sum_{j=0}^{\delta-1}\sum_{h\le b_U}
\dim_k(\mathscr D_j)_h
=\operatorname{length}_R(\mathscr D_{\le b_U}).
}
\tag{12}
\]

Here length on the left is length in the graded coordinate-compatible module category. This does not claim that \(\mathscr D\) is a finite \(R\)-module: its support can extend to infinitely many grades, and a simple residual module can itself have infinitely many nonzero grades.

Thus the higher discriminant layers have a finite generating block and a finite composition-length bound. They have not been shown to vanish, split, or be semisimple.

## One conductor for every critical state

Fix a grade \(N>0\), put \(P=H_N\), and let \(P^\#=H^\#_N\). The actual pairing ideal is

\[
\mathcal T_N
=P\otimes_R B(P,-)
=\operatorname{Hom}_R(P^\#,P)
\subseteq\operatorname{End}_R(P).
\tag{13}
\]

Equation (6) gives

\[
\boxed{
\pi^\delta\operatorname{End}_R(P)
\subseteq\pi^{\delta_N}\operatorname{End}_R(P)
\subseteq\mathcal T_N.
}
\tag{14}
\]

The [critical transition state](critical-transition-state.md) realizes this inclusion by actual fields. For \(u,v\in P\), its finite state is

\[
S_N(u,v)=
\operatorname{Res}_z
\frac{(1+z)^{2N}}{z^{2N+1}}
Y(u,z)(-1)^Ne^{L_1}v.
\tag{15}
\]

It lies in \(H_{\le4N}\), acts by \(uB(v,-)\) on \(P\), and has zero action on every lower grade. It is also a literal sum of two level-\((N-1)\) generalized circles.

Choose a basis \(u_i\) of \(P\) and its actual \(B\)-dual basis \(u^j\in P^\#\). Then

\[
\boxed{
\pi^\delta S_N(u_i,u^j)
=S_N(u_i,\pi^\delta u^j)\in H_{\le4N}
}
\tag{16}
\]

acts as \(\pi^\delta E_{ij}\) on grade \(N\) and zero below it. One fixed exponent works for every \(N\). The stronger grade-specific exponent \(\delta_N\) also works. These denominators concern the actual state representatives, not the matrix units as abstract lattice endomorphisms.

Let \(A_N^{\mathrm{pres}}\) be the enlarged higher-Zhu presentation, \(K_N\) its transition kernel, \(B_N\) its actual physical state order through grade \(N\), and \(I_N=\ker(B_N\to B_{N-1})\). The [full-field transition theorem](critical-quotient-relation.md) gives

\[
\operatorname{im}(K_N\to I_N)=\mathcal T_N.
\tag{17}
\]

It follows uniformly in \(N\) that

\[
\boxed{
\pi^\delta(I_N/\mathcal T_N)=0.
}
\tag{18}
\]

For the strongly rational holomorphic generic fiber, that quotient is also the actual torsion-transition cokernel

\[
I_N/\mathcal T_N
\cong\operatorname{coker}(\tau_N\to\tau_{N-1}),
\qquad
\tau_N=\operatorname{tors}_R A_N^{\mathrm{pres}}.
\tag{19}
\]

Consequently (18) gives one annihilator for all such cokernels. It does not bound the torsion groups \(\tau_N\) themselves, their kernels under transition, or any divisible torsion part merely from their successive cokernels.

The physical orders and the state formulas are valid at both primes. No associativity of an unsaturated residue-two native presentation is used.

## A simultaneous horizon has a cumulative bound

There is an important distinction between (16) and an operator prescribed on every grade through a larger horizon. The state \(S_h(u,v)\) is controlled on grades at most \(h\); its actions in grades above \(h\) need not vanish or be divisible by \(\pi^{\delta_h}\).

Put

\[
\mathcal E_N=\bigoplus_{h=0}^N\operatorname{End}_R(H_h),
\qquad c_N=\sum_{h=1}^N\delta_h.
\tag{20}
\]

There is nevertheless the finite cumulative bound

\[
\boxed{
\pi^{c_N}\mathcal E_N\subseteq B_N\subseteq\mathcal E_N,
\qquad c_N\le N\delta.
}
\tag{21}
\]

Here \(B_N\to B_{N-1}\) is surjective because both are images of the same integral state space under truncation. Also \(B_0=R\) by the primitive normalized vacuum.

To prove (21), assume it at \(N-1\) and choose any tuple \(X\in\mathcal E_N\). Lift \(\pi^{c_{N-1}}X|_{\le N-1}\) to an integral state action \(Y\in B_N\). Multiplication by \(\pi^{\delta_N}\) gives the desired old part \(\pi^{c_N}X|_{\le N-1}\). The difference on grade \(N\) between this action and \(\pi^{c_N}X_N\) is divisible by \(\pi^{\delta_N}\); it belongs to \(\mathcal T_N\) by (14), and (15) supplies an actual correction with zero old action. This proves the induction.

Thus a bounded Gram conductor gives at most linear growth of this sufficient horizon conductor. The argument does not prove the stronger uniform inclusion \(\pi^\delta\mathcal E_N\subseteq B_N\), nor an inclusion of an entire completed product of matrix orders with that single conductor.

If \(\delta=0\), there is no loss: \(B_N=\mathcal E_N\) for every \(N\), and every critical presentation image is the full matrix block. Even then, the trace of the actual critical identity is \(\dim V_N\), with no automatic factor twelve.

## Consequence and remaining arithmetic input

The new finite datum is the exact maximum (4), taken only through the good base's absolute generation bound. It controls the actual form-dual lattice in every grade, the whole discriminant module, the state representatives (16), and all critical torsion-transition cokernels (18). Applying the [permutation state lift](charged-higher-zhu-operator.md) at an auxiliary prime \(m\) invertible in \(R\) adds no coordinate cost under the present full coordinate stability, so the same \(\delta\) controls those individual lifted matrix states as well.

These statements do not construct the good base, make the integral form perfect, or show that the particular charged operator has integral coefficients in the matrix-unit basis with the selected normalization. They also do not identify the original presentation kernel with its reduction or erase the actual discriminant action. A vanishing of the selected divided trace remains additional. The full Lin–Pei objective is unresolved.
