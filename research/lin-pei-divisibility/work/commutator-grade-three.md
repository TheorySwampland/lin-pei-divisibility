# The second active grade of a primary commutator

Status: the rank-two construction has a precise extension to grade three. Its two commutators split into one explicit rank-two block and a second block governed by the primary part of a weight-two product. Their charge-24 proportionality cannot persist across both active grades at charge 48. A different combined operator has integral characteristic polynomials on both grades, but the required cross multiplier vanishes at pole one. The additional trace is identified exactly; no universal divisibility conclusion is inferred. Independent review passed.

Read the [entry](../ENTRY.md), [status](status.md), and [pole-one construction](mixed-pole-one.md). Let \(V\) satisfy the fixed hypotheses, let \(c=24n\), and assume \(V_1=0\). Choose an ordinary primary \(u\in P_2\) with \(N=\langle u,u\rangle\ne0\); thus this route requires \(P_2\ne0\). Write

\[
U=o(u),\quad v_4=L[-2]^2\mathbf1,\quad v_6=L[-3]^2\mathbf1,
\quad Q_5=o(u[0]v_4),\quad Q_7=o(u[0]v_6).
\]

All pairings are the invariant complex bilinear form. Full VOA unitarity and an integral form are not assumed.

## The Virasoro decomposition at grade three

The reviewed [algebraic Virasoro decomposition](virasoro-arithmetic.md) gives the orthogonal decomposition

\[
V_3=\mathbb Ce\ \perp\ L(-1)P_2\ \perp\ P_3,
\qquad e=L(-3)\mathbf1.
\tag{1}
\]

The restrictions of the bilinear form are nondegenerate, and

\[
\langle e,e\rangle=2c,
\qquad \langle L(-1)v,L(-1)w\rangle=4\langle v,w\rangle
\quad(v,w\in P_2).
\tag{2}
\]

Let \(P\) project onto \(\mathbb Ce\), and let \(R\) project onto \(L(-1)P_2\). For \(A_m=L(-m)L(m)\), direct Virasoro commutation gives on \(V_3\)

\[
A_1=4(P+R),\quad A_2=0,\quad A_3=2cP,
\quad A_m=0\ (m\ge4).
\]

The [reviewed vacuum zero-mode formulas](virasoro-arithmetic.md#nonvanishing-in-every-required-weight) therefore give

\[
\begin{aligned}
o(v_4)&=(8+4c)P+8R+\lambda I,\\
o(v_6)&=(-8-36c)P-8R+\mu_0 I,
\end{aligned}
\tag{3}
\]

where the scalar terms do not affect commutators.

## The new primary product map

For \(v\in P_2\), define

\[
\boxed{\Phi_u(v)=u_0v-\frac12L(-1)(u_1v).}
\tag{4}
\]

This is the projection of \(u_0v\) onto \(P_3\). Indeed, \(L(1)u_0v=2u_1v\) and \(L(1)L(-1)(u_1v)=4u_1v\). The \(L(2)\) images vanish because \(V_1=0\). The two \(L(3)\) images are both \(4\langle u,v\rangle\mathbf1\), so they cancel in (4); larger positive modes vanish by weight. Skew symmetry gives \(u_0u=\frac12L(-1)(u_1u)\), hence

\[
\Phi_u(u)=0.
\tag{5}
\]

More generally, \(\Phi_u(v)=-\Phi_v(u)\), since the weight-two product \(u_1v\) is commutative when \(V_1=0\).

Let \(\Phi_u^*:P_3\to P_2\) denote its bilinear adjoint. The ordinary primary commutator gives

\[
Ue=3L(-1)u,
\quad
UL(-1)v=L(-1)(u_1v)+u_0v.
\tag{6}
\]

Thus the \(P_3\) component of the second expression is exactly \(\Phi_u(v)\).

## Two disjoint skew blocks

Put \(W=\operatorname{span}\{e,L(-1)u\}\), a nondegenerate two-dimensional space. Define a skew operator \(K\), supported on \(W\), by

\[
Ke=12cL(-1)u,
\qquad K L(-1)u=-24N e.
\tag{7}
\]

Define a second skew operator \(M\) by

\[
M L(-1)v=8\Phi_u(v),\qquad
Mw=-2L(-1)\Phi_u^*(w)
\quad(v\in P_2,w\in P_3),
\quad Me=0.
\tag{8}
\]

Equation (5) implies that \(M\) annihilates \(W\) and preserves \(W^\perp\). Hence

\[
KM=MK=0.
\]

**Theorem.** On the entire actual grade \(V_3\),

\[
\boxed{Q_5=K+M,\qquad Q_7=-9K-M.}
\tag{9}
\]

**Proof.** Both operators are commutators with \(U\). Equation (3) makes the difference of eigenvalues on \(\mathbb Ce\) and \(L(-1)P_2\) equal to \(4c\) for \(Q_5\) and \(-36c\) for \(Q_7\). Equations (2) and (6) give (7) and its factor \(-9\). The eigenvalue differences between \(L(-1)P_2\) and \(P_3\) are \(8\) and \(-8\); the bilinear adjoint and the factor four in (2) give (8). There is no \(\mathbb Ce\)-to-\(P_3\) block because \(Ue=3L(-1)u\). Blocks within a single eigenspace make no contribution. ∎

In contrast, the established grade-two identities are

\[
Q_7|_{V_2}=-4Q_5|_{V_2},\qquad
t_5:=\operatorname{Tr}_{V_2}Q_5^2=-16cN.
\]

Equation (9) shows that the factor \(-4\) cannot persist on \(V_3\): already the nonzero action on \(e\) has factor \(-9\). This obstruction holds for every allowed \(u\), regardless of whether \(M\) vanishes.

Writing \(\nu=\operatorname{Tr}_{V_3}M^2\), the exact traces are

\[
\begin{aligned}
\operatorname{Tr}_{V_3}K^2&=-576cN=36t_5,\\
\operatorname{Tr}_{V_3}Q_5^2&=36t_5+\nu,\\
\operatorname{Tr}_{V_3}Q_7^2&=2916t_5+\nu,\\
\operatorname{Tr}_{V_3}Q_5Q_7&=-324t_5-\nu.
\end{aligned}
\tag{10}
\]

## An exact expression for the additional trace

Let \(w=u_1u\in V_2\). The primary adjoint formula gives \(u_0^*=u_2\). Since \(u_2V_2=0\), the ordinary mode commutator and skew symmetry give

\[
[u_2,u_0]=(u_1u)_1,
\qquad
\langle u_0v,u_0z\rangle
=\langle v,o(w)z\rangle
\quad(v,z\in P_2).
\]

Subtracting the projection \(\frac12L(-1)Uv\) in (4), with the factor four in (2), therefore yields

\[
\langle\Phi_u(v),\Phi_u(z)\rangle
=\langle v,(o(w)-U^2)z\rangle.
\tag{11}
\]

The \(\mathbb C\omega\) diagonal coefficients of \(o(w)\) and \(U^2\) are both \(8N/c\), because \(U\omega=2u\) and \(w_1\omega=2w\). Thus their contributions cancel when taking the trace on \(P_2\). Equations (8) and (11) give the exact general formula

\[
\boxed{\nu=32\left(\operatorname{Tr}_{V_2}U^2-
\operatorname{Tr}_{V_2}o(u_1u)\right).}
\tag{12}
\]

At charge 48 with \(V_1=0\), every weight-two primary one-point trace vanishes: it is a weight-two modular form with no pole, because its vacuum action is zero and the grade-one space is zero. Write \(d=\dim V_2\). The decomposition

\[
u_1u=\frac{4N}{c}\omega+w_0,\qquad w_0\in P_2
\]

then gives \(\operatorname{Tr}_{V_2}o(u_1u)=8Nd/c\). Consequently

\[
\boxed{\nu=32\operatorname{Tr}_{V_2}U^2-
\frac{256d}{c}N\qquad(c=48,V_1=0).}
\tag{13}
\]

The extra term is a precise Griess-algebra quadratic trace. Neither the rank-two argument nor the dimension of \(P_3\) fixes it. The formula does not assume that it varies independently among actual VOAs; it identifies the additional datum that a normalization proof must control.

## A combined arithmetic operator and a multiplier obstruction

There is still a useful finite arithmetic combination:

\[
\boxed{Q_5+Q_7=-3Q_5\text{ on }V_2,
\qquad Q_5+Q_7=-8K\text{ on }V_3.}
\tag{14}
\]

Scale \(u\) so \(N=1/(8c)\). Then \(Q_5^2=-I\) on its grade-two rank-two block, while \(K^2=-36I\) on \(W\). Thus the combined operator in (14) has characteristic polynomials

\[
X^{\dim V_2-2}(X^2+9),\qquad
X^{\dim V_3-2}(X^2+2304)
\tag{15}
\]

on the two grades. No arithmetic hypothesis on \(M\) is required.

At pole bound one, however, a modular multiplier coupling bracket weights five and seven would lie in \(M_{-10}^!\cap q^{-1}\mathbb C[[q]]\). Multiplication by \(\Delta\) would put it in \(M_2=0\). Therefore

\[
\boxed{C_{57}=0\quad\text{at pole bound one}.}
\tag{16}
\]

So the arithmetic of the combined square in (14) cannot simply be inserted as a common pole-one matrix entry. A correction using other states or a different finite decomposition remains possible; (16) excludes only this direct cross-term construction.

In the minimal charge-24 proof, grade three was outside the contributing range. At charge 48 and pole one, both grades two and three contribute. Dropping (13), retaining the old factor \(-4\) on both grades, or using a forbidden off-diagonal multiplier would remove precisely the extra condition that now has to be solved.

## An actual nonzero second block

The second block need not vanish. In \((V^\natural)^{\otimes2}\), choose orthonormal Heisenberg generators \(x,y\) in the first factor's even rank-two Heisenberg subspace and take

\[
u=x(-1)^2\mathbf1-y(-1)^2\mathbf1,
\qquad v=x(-1)y(-1)\mathbf1.
\]

These are weight-two primaries. Wick contraction gives

\[
u_1v=0,\qquad
\Phi_u(v)=2\bigl(x(-2)y(-1)-x(-1)y(-2)\bigr)\mathbf1\ne0.
\tag{17}
\]

Its invariant squared norm is 16, by the Heisenberg oscillator form. This is an actual charge-48 VOA example. It demonstrates a nonzero map \(M\); no formal modular character or hypothetical primary space is substituted for an actual VOA.

## Scope and verification

The proof describes the next active grade exactly and constructs a finite arithmetic combination. It does not establish the pole-one anomaly normalization at charge 48, nor claim that the new Griess moment violates the needed arithmetic. If \(P_2=0\), as in a hypothetical primary gap at least three, this entire weight-two-primary construction is unavailable; the vacuum Virasoro states remain a separate route.

The companion `commutator_grade_three_check.py` verifies the block commutators, traces, characteristic polynomials, and the Heisenberg norm by exact arithmetic. The VOA identities above, rather than the finite matrix check alone, establish the formulas on the actual full grade.

## Review

An independent focused review re-derived the grade-three Virasoro blocks, the primary product projection and its adjoint identity, every trace coefficient, the charge-48 specialization, and the two finite characteristic polynomials. It also checked the missing cross multiplier and the actual Heisenberg example, and ran the exact script successfully. Its request to state the orthonormal Heisenberg normalization explicitly has been incorporated.
