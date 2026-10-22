# Relative sewing insertion

Status: an actual local plumbing Ward model has an integral logarithmic derivative that changes degree zero and retains the critical trace. A varying smoothing parameter also supplies integral invariant lifts of the primitive threefold and fourfold boundary kernels. Their vertical residue retains the full norm obstruction. Comparison with the original global VOA sewing family and holomorphic cancellation remain open. Written 2026-10-22.

## Scope

The [entry](../ENTRY.md) was read in full, and the clean preceding batch \(d8172f7\) is retained. All constructions use the full nonunitary target class and the supplied coordinate hull \(M\) over a characteristic-zero DVR \(R\). Write \(N=M^\vee\). No perfect VOA lattice, integral higher-genus Fourier theorem, or vanishing of higher derived chiral homology is assumed.

The new [self-dual module interpolation](self-dual-module-interpolation.md) permits a useful alternative after a faithfully flat ramified extension: a self-dual graded \(M\)-module \(L\) with the same graded ranks. It may be used as the cut module below. It is not asserted to be a vertex algebra or to be generated integrally by its vacuum. The construction of the interpolation is not repeated here.

## Typed plumbing relation

Let \(U\) be \(M\), or the self-dual module \(L\) after the stated extension. Every \(U_h\) is finite free. Let \(U^\vee\) be its canonical graded dual, and let \(a_m\), for \(a\in M\), have energy shift

\[
s=\operatorname{wt}(a)-m-1,\qquad s_+=\max(s,0),\qquad s_-=\max(-s,0).
\tag{1}
\]

Write \(a_m^t\) for its transpose on \(U^\vee\). The ordinary sewing tensor is

\[
C_U(q)=\sum_{h\geq0}q^h\operatorname{coev}(U_h).
\tag{2}
\]

It is defined in the coefficientwise finite \(q\)-adic completion. Canonical duality gives

\[
(a_m\otimes1)C_U(q)
=q^{-s}(1\otimes a_m^t)C_U(q),
\qquad
(D_q-L_0\otimes1)C_U(q)=0,
\quad D_q=q\partial_q.
\tag{3}
\]

The normalized first identity has no negative powers of \(q\). It is the coevaluation orientation of the gluing relation at \(zw=q\).

The [nodal current calculation](nodal-current-transport.md) derives (3) from actual regular currents on the local plumbing chart, including the divided positive Möbius corrections. It agrees with the node expansion in Damiolini–Gibney–Tarasca, §8.2, equation (45), and Remark 8.3.1. It constructs the integral local current extension explicitly; it does not infer integral proper-curve factorization.

The graded dual of this relation, followed by swapping the two factors, gives the evaluation-oriented Ward relation

\[
r_s(a,u,\phi)
=q^{s_-}a_m u\otimes\phi
-q^{s_+}u\otimes a_m^t\phi.
\tag{4}
\]

Thus the power of \(q\) in (4) is opposite to the unnormalized coevaluation formula (3), for a precise duality reason. We use (4) below. All Ward assertions refer to the actual residue-operator image; no abstract Lie structure on an unsaturated integral current quotient is needed.

Let \(\mathcal W_q(U)\) be the \(q\)-adically completed evaluation module modulo the closed span of (4). Only finite grade tensors are used to select the critical coefficient.

## An insertion that preserves the deformed Ward relation

Define the semilinear degree-zero operator

\[
\boxed{\nabla_q=D_q+L_0\otimes1.}
\tag{5}
\]

It obeys the Leibniz rule for \(D_q\). If \(u\in U_b\), then both terms of (4) have the same total \(q\)-and-state degree \(b+s_+\). Therefore

\[
\nabla_q r_s(a,u,\phi)
=(b+s_+)r_s(a,u,\phi).
\tag{6}
\]

For a coefficient \(f(q)\), the right side becomes
\((D_qf+(b+s_+)f)r_s\). This proves preservation of the Ward submodule integrally, without division by an energy or a prime. Equivalently, the presentation complex becomes a complex with logarithmic connection by assigning \(D_q+b+s_+\) to its relation generator. Thus (5) is an actual chain-compatible correction that changes degree zero.

There is an integral evaluation map

\[
\tau_q:\mathcal W_q(U)\longrightarrow R[[q]],
\qquad
u\otimes\phi\longmapsto q^h\phi(u)
\quad(u\in U_h,\ \phi\in U_h^\vee),
\tag{7}
\]

with value zero on unbalanced tensors. The two terms of (4) have equal evaluations, and

\[
\tau_q\nabla_q=D_q\tau_q.
\tag{8}
\]

For \(U=M\), the creation relation implies that the balanced quotient is exactly \(R[[q]]\), with

\[
[\operatorname{coev}(M_h)]
=q^h d_h[\mathbf1\otimes\varepsilon].
\tag{9}
\]

This last quotient identification is not imposed for an arbitrary cut module \(L\): its vacuum generates \(M\), which may be a proper submodule. Equations (4)–(8) and the integral trace remain valid for \(L\).

The preceding static obstruction is corrected explicitly. For \(a\in M_h\) and \(\phi(a)=1\), the deformed relation is

\[
a\otimes\phi-q^h\mathbf1\otimes\varepsilon.
\tag{10}
\]

Its image under (5) is \(h\) times itself. The \(D_q\)-derivative of the vacuum term supplies exactly the term missing from the static operator \(L_0P_h\).

There is also a forward global sewing map for a specified compatible regular-current model. Tensoring external states with \(C_U(q)\) sends their smoothing Ward relations to the comparison-family Ward relations: the extra two branch residues annihilate \(C_U(q)\) by (3). The [explicit proof](nodal-current-transport.md#forward-sewing-for-global-regular-currents) states the necessary compatibility of global restrictions with the local node lattice. This gives a map over the coefficient DVR, without asserting injectivity, surjectivity, or flatness. Extending (5) to a connection on a proper global family additionally requires a global Euler lift and its external coordinate corrections. The local connection is not being identified with that unconstructed global Gauss–Manin connection.

## Critical extraction

For the critical shift \(n=c/24\), use Laurent coefficients with poles of order at most \(n\). The operator \(\nabla_q+n\) still preserves the shifted Ward submodule. Applied to a constant grade-\(h\) coevaluation,

\[
(\nabla_q+n)
\bigl(q^{-n}\operatorname{coev}(U_h)\bigr)
=h q^{-n}\operatorname{coev}(U_h).
\tag{11}
\]

Consequently the well-defined \(R\)-linear insertion

\[
\mathcal I_n
=\operatorname{CT}_q\circ\tau_q
\circ(\nabla_q+n)\circ q^{-n}
\tag{12}
\]

satisfies

\[
\mathcal I_n(\operatorname{coev}(U_h))
=
\begin{cases}
n d_n,&h=n,\\
0,&h\ne n.
\end{cases}
\tag{13}
\]

In scalar trace notation this is

\[
\operatorname{CT}_q
(D_q+n)\left(q^{-n}\operatorname{Tr}_Uq^{L_0}\right)
=n d_n.
\tag{14}
\]

Equation (12), rather than the scalar identity alone, supplies the corrected Ward insertion. The coefficient extraction is \(R\)-linear, not \(R[[q]]\)-linear.

Under a linear parameter change \(q\mapsto u(\lambda)q\), with \(u\) a unit in the shape coordinate, \(D_q\) is preserved and constant Laurent coefficients are unchanged. Thus critical extraction introduces no lower-grade mixing for the cyclic plumbing changes below. No assertion is made here for a nonlinear change \(q\mapsto q\,u(q,\lambda)\).

## Smoothing compensation of the boundary kernel

Write \(\tau=d\log q\). The [smoothing kernel calculation](smoothing-kernel-descent.md) gives actual plumbing actions for which the horizontal kernel defect is compensated by \(\tau\).

At three, retain \(g\lambda=1/(1-\lambda)\) and \(\beta_3=\lambda\,d\lambda/(\lambda^2-\lambda+1)\). An ordinary moving-node plumbing parameter, followed by an integral unit change on the open shape curve, has

\[
gq=(\lambda-1)q,\qquad
g\tau=\tau+\frac{d\lambda}{\lambda-1}.
\tag{15}
\]

Since \(g\beta_3-\beta_3=-d\lambda/(\lambda-1)\), the total logarithmic form

\[
\boxed{\Omega_3=\beta_3+\tau}
\tag{16}
\]

is integral and invariant. Its principal part along the fixed divisor is still \(\beta_3\).

At two, retain \(g\lambda=-1/\lambda\). There is an explicit order-four plumbing germ with \(xy=q\):

\[
gx=\frac{x}{\lambda(\lambda+x)},\qquad
gy=\lambda^2(\lambda+x)y,\qquad
gq=\lambda q.
\tag{17}
\]

These are integral formal coordinate maps where \(\lambda\) is a unit. They satisfy \(g^2x=x\), \(g^2y=-y\), and \(g^2q=-q\). Hence \(g^4=1\). In particular, the central order-two action on the smoothing parameter is part of this lift.

Now \(g\tau=\tau+d\lambda/\lambda\), whereas \(g\beta_4-\beta_4=d\lambda/\lambda\). Therefore

\[
\boxed{\Omega_4=\beta_4-\tau}
\tag{18}
\]

is an integral invariant lift of the primitive collision principal part. The standard plumbing lift with the second branch fixed has a different action, factoring through order two; it cannot be substituted for (17).

These constructions remove the previous obstruction to an invariant total logarithmic representative. They do so by retaining a vertical smoothing differential, rather than by producing an invariant horizontal form on the shape line alone. The fourfold germ has not been identified with a lift of the original global four-state sewing family.

## Exact residual norm

Let \(L_3,L_4\) be the finite global logarithmic modules from the preceding boundary construction, and enlarge them by \(R\tau\) with the actions above. Write

\[
\eta_3=\frac{d\lambda}{\lambda}
+\frac{d\lambda}{\lambda-1}-3\beta_3,
\qquad
\eta_4=\frac{d\lambda}{\lambda}+2\beta_4.
\]

The exact invariant and norm modules are

\[
\begin{aligned}
(L_3\oplus R\tau)^{C_3}
&=R\alpha_3\oplus R\eta_3\oplus R\Omega_3,\\
N_3(L_3\oplus R\tau)
&=3R\alpha_3\oplus R\eta_3\oplus3R\Omega_3,
\end{aligned}
\tag{19}
\]

and

\[
\begin{aligned}
(L_4\oplus R\tau)^{C_4}
&=R\eta_4\oplus R\Omega_4,\\
N_4(L_4\oplus R\tau)
&=2R\eta_4\oplus4R\Omega_4.
\end{aligned}
\tag{20}
\]

Thus \([\Omega_3]\) has exact order three and \([\Omega_4]\) exact order four in these finite Tate modules.

The reason is also visible without choosing an invariant basis. The smoothing residue is equivariant and satisfies

\[
\operatorname{Res}_{q=0}(\Omega_3)=1,\qquad
\operatorname{Res}_{q=0}(\Omega_4)=-1.
\tag{21}
\]

It sends every cyclic norm to a multiple of the group order. Therefore \(m\Omega_i\) can be a norm only when \(i\mid m\); formulas (19)–(20) give the converse for these particular classes.

Applying the corrected insertion (12) gives the finite class \(n d_n[\Omega_i]\), with horizontal principal part \(n d_n[\beta_i]\). Its norm condition remains exactly the target primary divisibility. The explicit smoothing compensation supplies invariance, but its vertical residue retains the arithmetic information.

Equivariant restriction to a shape section does not remove this issue while keeping the same primitive value. At three, the explicit section \(q=t(\lambda^2-\lambda+1)/(\lambda(\lambda-1))\), with invariant \(t\), changes the fixed-divisor residue from one to three. At four, no nonzero shape section is equivariant for (17), since \(g^2\) fixes \(\lambda\) but sends \(q\) to \(-q\). These statements and the exact pullback calculation are recorded in [the smoothing note](smoothing-kernel-descent.md#pullback-to-a-shape-section).

## Remaining global comparison

The logarithmic derivative (5) repairs a concrete Ward defect at the level of actual local plumbing currents, and (12) retains the critical trace. The total forms (16) and (18) provide integral invariant boundary lifts with explicit geometric smoothing actions. This is a positive construction beyond the static vacuum quotient.

A full proof still requires identifying this local insertion and plumbing lift with a global cyclic VOA sewing class, then giving an additional relative or holomorphic cancellation of the vertical residue (21). Rank-one vacuum blocks do not supply that cancellation. Passing to a relative quotient that simply kills \(\tau\) would also discard the displayed obstruction unless its VOA-derived boundary interpretation is established. The required global comparison and norm cancellation remain unproved.
