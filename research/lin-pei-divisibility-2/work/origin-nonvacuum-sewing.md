# Origin nonvacuum sewing

Status: actual nonvacuum currents now connect the torsion-vacuum linking to a finite proper-node defect. The smooth-origin annihilator and the normalized relative current cochain have coefficient one. Their extension through a stabilization bubble retains that same linking coefficient in a finite jet quotient. No holomorphic vanishing is established. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was read in full, starting from clean batch \(d4ddb47\). The [proper-origin class](global-norm-comparison.md) and [first-smoothing Ward chain](ward-linking-comparison.md) are accepted inputs. This note records the new comparison between the [origin current differential](origin-current-differential.md) and [relative origin chain](origin-relative-chain.md); it does not repeat the scalar norm-one or finite pushforward construction.

Use the actual lattices \(A\subseteq L=L^\#\subseteq U=A^\#\) over the coefficient DVR \(S\), and write \(\nu=u/d\notin S\), where \(u\) is a unit and \(d=t^s\). Put

\[
C_\nu=L\cap\nu^{-1}U,\quad
Q_\nu=U/C_\nu,\quad
I_\nu=A\cap\nu^{-1}U,
\]
\[
V_\nu=A/I_\nu\subseteq Q_\nu,\qquad
F_\nu=Q_\nu/V_\nu=U/(A+C_\nu).
\tag{1}
\]

These are actual \(A\)-modules, and
\(0\to V_\nu\to Q_\nu\to F_\nu\to0\) is exact. The ideal \(I_\nu\) annihilates \(V_\nu\). The torsion vacuum \(\varepsilon=\mathbf1+C_\nu\) has \((Q_\nu)_0=S/dS\); its pairing with \(v_\nu=\nu\mathbf1+A\in(\nu A+L)/A\) is

\[
a\varepsilon\longmapsto\nu a\bmod S.
\tag{2}
\]

The only selected-row premise is

\[
\boxed{\nu A_n\subseteq U_n.}
\tag{3}
\]

It gives \(A_n\subseteq C_{\nu,n}\cap I_\nu\), since \(A\subseteq L\). No midpoint condition \(\nu A_n\subseteq L_n\) is used.

## The relative cochain retains the endpoint

Let \(\mathfrak i_\nu\) be the actual global-current ideal with labels in \(I_\nu\). For its free current presentation \(d[J;w]=\rho(J)w\), the cochain

\[
\boxed{
\beta_\nu[J;\bar w]
=\operatorname{pr}_0(\rho(J)w)\in S/dS,
\qquad \bar w\in F_\nu
}
\tag{4}
\]

is independent of the lift \(w\in Q_\nu\): the difference belongs to \(V_\nu\), which the current ideal annihilates. Actual operator commutators show that (4) kills the degree-two Jacobi relation. The relative origin chain note supplies the presentation explicitly; no flatness of a torsion tensor product or equivalence with an unspecified complete derived complex is required.

The vacuum projection uses the specified Tate frame. Its actual Möbius coordinate changes preserve that projection. Under an arbitrary higher coordinate change, the dual vacuum must instead transform contragrediently.

For the canonical selected coevaluation, the projected periodized chain has

\[
\beta_\nu(\bar z_n)
=-Q^n d_n\pmod{Q^{n+1}},
\qquad
d\bar z_n=\overline{\widetilde S_n-Q^n\widetilde G_n^+}.
\tag{5}
\]

Thus the normalized fractional evaluation is \(-\nu d_n\), while the nonvacuum closure defect remains explicit. This does not replace the state module by its positive-weight quotient.

For a genuine relative cycle, the connecting map takes values in \(V_\nu\), because the current ideal acts trivially there. Its vacuum component is exactly (4). The proper-origin principal-part complex is coefficientwise split; tensoring that complex with this actual current presentation consequently transports its differentials without requiring the Ward quotient to be flat. In particular, a nonvacuum relation moves the proper-origin coefficient to its full endpoint expression, not only to a selected term.

The relative origin chain also gives the actual residue comparison with that endpoint. Regard the origin complex \(H^0(\mathcal O(dD))\to\operatorname{PP}(dD)\) in homological degrees one and zero. Its map to the full current presentation sends \(f\) to the vacuum current \([\mathbf1 f\,da/a;w]\), and a principal part \(p\) to \((\sum\operatorname{Res}p\,da/a)w\). The residue theorem proves the chain identity. Its \(H^1(\mathcal O_C)\) cokernel therefore maps to the degree-zero state \(w\), with coefficient one. A higher vacuum relation filling the degree-one constant current acts on the other cohomology class, not on this endpoint.

## What the smooth-origin annihilator achieves

On the smooth-origin open \(C^\circ=C^{\mathrm{sm}}\setminus D\), put the \(V_\nu\)-vacuum at every retained mark and a \(Q_\nu\)-state \(w\) at the new origin. For \(p\in A_n\), the actual adjoint annihilator is

\[
q_p=(-1)^n\sum_{k\geq0}
\bigl(L_1^{(k)}p\bigr)_{2n-k-1},
\qquad
q_pw=B(w,p)\varepsilon.
\tag{6}
\]

All current labels stay in \(I_\nu\). The origin current differential constructs integral global coefficients with the required annihilator jets at the new point and poles only at the old retained marks. Contributions at those marks vanish on the \(V_\nu\)-vacua. It obtains an actual chain

\[
d y_p(w)=B(w,p)\varepsilon_a.
\tag{7}
\]

Projection to \(F_\nu\) makes this a genuine relative cycle. Summing the canonical dual basis gives connecting value \(d_n\varepsilon\), hence the evaluation \(\nu d_n\bmod S\) under (2).

A single dual pair with \(B(w,p)=1\) already gives the entire torsion vacuum as a boundary in this enlarged pointed quotient. This explains why (7) cannot be treated as a coefficient-preserving vanishing theorem for the original physical linking. Replacing the old \(A\)-vacua by \(V_\nu\)-vacua has removed the nonzero \(I_\nu\)-state endpoint of the ordinary current.

Its collision target is naturally

\[
Q_\nu/(I_\nu\cdot Q_\nu),
\tag{8}
\]

where the span uses every actual mode. The endpoint in (7) lies in the deleted submodule; for a unit dual pair, (8) kills \(\varepsilon\) itself. The explicit Cauchy current in the origin current differential retains both endpoints before this quotient.

## The proper-node defect has the same evaluation

When the origin reaches an old node, stabilization inserts a new \(\mathbb P^1\) bubble with the origin and two nodes, but no old retained mark of \(D\). The pullback of \(\mathcal O(mD)\) has degree zero on this bubble for every \(m\). Its globally regular coefficient therefore restricts to a constant.

For a label \(a_k=L_1^{(k)}p\) of weight \(h=n-k\geq1\), use the bubble coordinate \(v=x-1\), with the origin at \(x=1\). The allowed local logarithmic coefficient belongs to \(S(1+v)^{h-1}\). The annihilator requires the jet \(v^{n+h-1}\). The resulting finite quotient is

\[
\boxed{
\mathcal K_{n,h}
=\frac{S[v]/(v^{n+h})}
       {S(1+v)^{h-1}}.
}
\tag{9}
\]

It is free of rank \(n+h-1\), and the class of \(v^{n+h-1}\) has unit highest coefficient. It survives reduction modulo the residue characteristic and modulo \(d\). Increasing the old pole allowance does not alter this bubble restriction.

This quotient has a new, explicit arithmetic evaluation. For \(w\in(Q_\nu)_n\), put

\[
\boxed{
[f]\otimes a_k\otimes w
\longmapsto
\operatorname{pr}_0
\operatorname{Res}_{v=0}
f(v)Y(a_k,v)w\,dv
}
\quad\text{in }(Q_\nu)_0.
\tag{10}
\]

Only the coefficient of \(v^{n+h-1}\) contributes to weight zero. Every polynomial in \(S(1+v)^{h-1}\) has degree at most \(h-1<n+h-1\), so its contribution is zero. Therefore (10) is well-defined on the actual finite jet quotient (9).

On the required jets, the signed sum of (10) is exactly (6):

\[
(-1)^n\sum_k
\operatorname{pr}_0(a_k)_{2n-k-1}w
=B(w,p)\varepsilon.
\tag{11}
\]

Terms with a weight-zero label contribute zero and may be omitted. For the canonical coevaluation of \(A_n\), equations (10)–(11) give

\[
\boxed{
\text{proper-node jet defect}
\longmapsto d_n\varepsilon
\longmapsto\nu d_n\bmod S.
}
\tag{12}
\]

The first map uses the original mode operations; the second is the existing torsion-vacuum pairing. Thus (12) compares the node defect with the normalized relative cochain, rather than assigning a desired number to a new obstruction.

The scalar proper-origin calculation located the residual class in \(H^1(\mathcal O_C)\). The present nonvacuum annihilator is effective on the smooth-origin open, but fails to extend at the node through (9), where (12) retains the same linking coefficient. No isomorphism between this local jet quotient and the complete derived sewing homology is asserted.

## Remaining differential

The normalized relative current cochain (4), the smooth-origin relative cycle (7), and its node defect (9)–(12) are now connected by actual fields under the original-row premise (3). The residual \(L/C_\nu\) part of \(Q_\nu\) is retained.

A next comparison must supply a nonvacuum bubble or derived sewing differential that kills the selected coevaluation class through (9) while preserving the original vacuum endpoint and pairing (2). Passing to (8) deletes that endpoint. Generic holomorphy, or the earlier scalar origin construction, supplies no such differential. No universal divisibility conclusion is obtained in this batch.
